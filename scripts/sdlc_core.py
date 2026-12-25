"""Local evidence tracker. Never executes evidence or accesses external systems."""
from pathlib import Path
import json
import os
import re
import tempfile

from guards import matches

ROOT = Path(__file__).resolve().parents[1]
TASKS = ROOT / "knowledge/project-context/tasks"
ROUTES = {"performance-improvement": "enhancement", "infrastructure-change": "integration"}
WORKFLOWS = "new-feature bug-fix enhancement refactoring integration database-change security-remediation release".split()
CATEGORIES = WORKFLOWS + list(ROUTES)
COMMON = "intake analysis clarification acceptance architecture design plan approval implementation tests security review documentation release".split()
EXTRA = {"bug-fix": "reproduction root-cause baseline", "security-remediation": "validation risk baseline retest",
         "database-change": "baseline safety migration", "refactoring": "baseline", "enhancement": "baseline gap",
         "new-feature": "gap", "integration": "contract gap", "release": "candidate recovery"}
STATUSES = ("passed", "failed", "blocked", "not-run")
OBJECTS = {"approval", "acceptance", "implementation", "security", "review", "release"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def task_id(value):
    require(isinstance(value, str) and re.fullmatch(r"[A-Z][A-Z0-9]{0,23}-[0-9]{1,12}", value),
            "Use an ID like REQ-123")
    return value


def workflow(category):
    require(category in CATEGORIES, "Unknown category")
    name = ROUTES.get(category, category)
    text = (ROOT / f"workflows/{name}.md").read_text(encoding="utf-8")
    rows = {}
    for line in text.splitlines():
        if line.startswith("| ") and not line.startswith(("| Stage ", "| ---")):
            cells = [c.strip() for c in line.strip("|").split("|")]
            require(len(cells) == 4 and all(cells) and cells[0] not in rows, f"Bad workflow row in {name}")
            rows[cells[0]] = cells[1:]
    expected = set(COMMON + EXTRA[name].split())
    order = list(rows)
    for step in EXTRA[name].split():
        require(step in rows, f"Missing {step} in {name}")
        lower, upper = {
            "migration": ("implementation", "tests"), "retest": ("implementation", "tests"),
            "recovery": ("tests", "security"), "safety": ("design", "plan"),
            "validation": ("acceptance", "architecture"), "risk": ("validation", "architecture"),
            "reproduction": ("acceptance", "architecture"), "candidate": ("acceptance", "architecture"),
            "root-cause": ("architecture", "baseline"),
        }.get(step, ("architecture", "design"))
        require(lower in rows and upper in rows and order.index(lower) < order.index(step) < order.index(upper),
                f"Misplaced {step} in {name}")
    require(set(rows) == expected and [s for s in rows if s in COMMON] == COMMON,
            f"Missing, unknown or reordered stages in {name}")
    return rows


def blank(ident, category, source):
    stages = dict.fromkeys(workflow(category), "")
    stages.update({key: {} for key in OBJECTS}, tests=[])
    return dict(id=task_id(ident), category=category, source=source, stages=stages)


def present(value):
    return isinstance(value, str) and value.strip().lower() not in {"", "todo", "tbd", "unknown", "pending", "..."}


def fields(data, keys, stage):
    keys = keys.split()
    require(isinstance(data, dict) and all(present(data.get(k)) for k in keys),
            f"{stage} needs text fields {' '.join(keys)}")


def check_stage(key, value, stages):
    ac = stages["acceptance"]
    if key == "acceptance":
        require(isinstance(ac, dict) and all(re.fullmatch(r"AC-[1-9][0-9]*", k) and present(v)
                                            for k, v in ac.items()), "Expected AC-1 style keys and criterion text")
    elif key == "approval":
        fields(value, "decision authority scope", key)
        require(value["decision"] == "approved", "Approval pending. Leave approval empty until authorized.")
    elif key == "implementation":
        require(isinstance(value, dict) and set(value) == set(ac), "Implementation must map every AC exactly")
        for change in value.values():
            fields(change, "summary", key)
            paths = change.get("files")
            require(isinstance(paths, list) and paths and all(present(p) and not Path(p).is_absolute()
                    and ".." not in Path(p).parts and p != "." for p in paths), "List repository-relative files per AC")
    elif key == "tests":
        require(isinstance(value, list), "Expected an array of tests")
        ids, covered = set(), set()
        for test in value:
            fields(test, "id ac status command evidence", key)
            require(test["status"] in STATUSES and test["id"] not in ids and test["ac"] in ac,
                    "Unknown test status, duplicate test ID or unrecognized AC")
            ids.add(test["id"])
            covered.add(test["ac"])
        require(covered == set(ac), "Every AC needs a test, including blocked or not-run cases")
    elif key == "security":
        fields(value, "scope limitations", key)
        findings = value.get("findings")
        require(isinstance(findings, list), "Expected findings array")
        ids = set()
        for item in findings:
            fields(item, "id severity component evidence conditions impact remediation status", key)
            require(item["severity"] in ("critical", "high", "medium", "low")
                    and item["status"] in ("open", "verified", "blocked") and item["id"] not in ids,
                    "Invalid finding severity, status or duplicate ID")
            ids.add(item["id"])
    elif key == "review":
        fields(value, "reviewer verdict evidence", key)
        require(value["verdict"] in ("pass", "changes-requested", "blocked")
                and type(value.get("independent")) is bool, "Specify review verdict and independent boolean")
    elif key == "release":
        fields(value, "decision candidate reason owner recovery", key)
        require(value["decision"] in ("ready", "hold"), "Use ready or hold")
    else:
        require(present(value), f"{key} requires evidence text")


def assess(record):
    require(not any(matches(json.dumps(record, indent=2).encode())), "Possible credential in record. Redact before use.")
    fields(record, "id category source", "Record")
    task_id(record["id"])
    rows = workflow(record["category"])
    stages = record.get("stages")
    require(isinstance(stages, dict) and set(stages) == set(rows), "Stage keys must match the workflow")
    pending, blockers = [], []
    for key in rows:
        value = stages[key]
        if value in ("", {}, []):
            expected = dict if key in OBJECTS else list if key == "tests" else str
            require(isinstance(value, expected), f"Invalid blank value for {key}")
            pending.append(key)
            continue
        if pending:
            raise ValueError(f"{key} supplied before {pending[0]}")
        check_stage(key, value, stages)
        if key == "tests":
            blockers.extend(f'{t["id"]} {t["status"]}' for t in value if t["status"] != "passed")
        if key == "security":
            blockers.extend(f'{f["id"]} unresolved' for f in value["findings"] if f["status"] != "verified")
        if key == "review" and (value["verdict"] != "pass" or not value["independent"]):
            blockers.append("Independent passing review required")
        if key == "release":
            if value["decision"] == "hold":
                blockers.append("Owner decision is hold")
            else:
                require(not blockers, "Ready conflicts with recorded blockers. Use hold.")
    return rows, pending, blockers


def render(record):
    rows, pending, blockers = assess(record)
    stages = record["stages"]
    state = "pending" if pending else "hold" if blockers else "ready"
    out = [f'# {record["id"]} · {record["category"]} · {state}', "", f'Source — {record["source"]}', "",
           "## Handoff", ""]
    if pending:
        role, skill, instruction = rows[pending[0]]
        out.append(f'Next — {pending[0]} · {role} · ${skill}. {instruction}')
    else:
        out.append("Owner — " + stages["release"]["owner"] + ". " + stages["release"]["reason"])
    out.extend(["", *["- " + b for b in blockers], "", "## Traceability", ""])
    tests = stages["tests"]
    out.append(" · ".join(f"{status} {sum(t['status'] == status for t in tests)}" for status in STATUSES))
    for ac, rule in stages["acceptance"].items():
        change = stages["implementation"].get(ac, {})
        out.extend(["", f"### {ac} — {rule}", "", change.get("summary", "Implementation pending"),
                    *["- " + path for path in change.get("files", [])],
                    *[f'- {t["id"]} ({t["status"]}) — {t["command"]} — {t["evidence"]}' for t in tests if t["ac"] == ac]])
    for key in rows:
        if key in pending or key in {"acceptance", "implementation", "tests"}:
            continue
        data = stages[key]
        out.extend(["", f"## {key.title()}", ""])
        if isinstance(data, str):
            out.append(data)
        else:
            for k, v in data.items():
                if k != "findings":
                    out.append(f"- {k} — {v}")
                elif not v:
                    out.append("- No findings recorded in scope")
                else:
                    for finding in v:
                        out.extend(["", *[f"- {a} — {b}" for a, b in finding.items()]])
    return "\n".join(out) + "\n"


def replace_text(target, body):
    require(not target.is_symlink(), "Refusing symlink output")
    with tempfile.NamedTemporaryFile(mode="w", dir=target.parent, encoding="utf-8", delete=False) as f:
        f.write(body)
    try:
        os.replace(f.name, target)
    finally:
        Path(f.name).unlink(missing_ok=True)


def save_report(directory, record):
    replace_text(directory / "handoff.md", render(record))


def parse_json(text):
    def unique(pairs):
        data = dict(pairs)
        require(len(data) == len(pairs), "Duplicate JSON key")
        return data
    return json.loads(text, object_pairs_hook=unique)


def load(path):
    return parse_json(path.read_text(encoding="utf-8"))
