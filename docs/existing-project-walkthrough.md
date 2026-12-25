# From an existing project to release readiness with Codex

Follow a free-shipping request through an existing e-commerce application. You’ll install the framework once, turn an ambiguous request into testable rules, implement the change, and decide whether the evidence supports a release.

**How to use this guide:** Run shell commands in the application root. Paste the numbered prompts into Codex in order, checking each result before moving on. The [master prompt](#master-prompt) is an alternative for subsequent requirements. Replace the sample paths, IDs, business decisions and approvals with your own.

| Part | What you’ll do |
| --- | --- |
| [1. Integrate the framework](#part-1-integrate-the-framework) | Steps 1–6. Inspect, install, reconcile and discover the project |
| [2. Receive and plan a requirement](#part-2-receive-and-plan-a-requirement) | Steps 7–12. Track SHOP-102, clarify the rules and approve a plan |
| [3. Develop and test](#part-3-develop-and-test) | Steps 13–15. Characterize behavior, practice TDD and run QA |
| [4. Review security and code](#part-4-review-security-and-code) | Steps 16–17. Review the final candidate independently and resolve findings |
| [5. Document and assess readiness](#part-5-document-and-assess-readiness) | Steps 18–20. Update the handoff and interpret the release gate |
| [6. Master prompt](#master-prompt) | Run the lifecycle with one reusable prompt |
| [7. Other work types](#part-7-other-work-types) | Bug fixes, database changes, security remediation and refactoring |
| [8. Resume a session](#part-8-resume-a-session) | Continue from the current evidence |
| [9. Daily commands](#part-9-daily-commands) | Look up commands and related guides |

## Part 1. Integrate the framework

### Step 1. Understand the example project

ShopEasy is a fictional existing application. The example assumes this stack.

| Layer | Technology |
| --- | --- |
| Frontend | React, TypeScript, Material UI |
| Backend | Node.js, NestJS |
| Database and ORM | PostgreSQL, Drizzle |
| Validation | Zod |
| Authentication | JWT with HTTP-only cookies |
| API | REST |

Keep the framework checkout and the target repository in separate directories. For example, both can sit under the same parent.

```text
learning/
├── Codex-AI-SDLC-Framework/
│   ├── AGENTS.md
│   ├── .agents/
│   ├── .codex/
│   ├── workflows/
│   └── scripts/
└── ShopEasy/
    ├── frontend/
    ├── backend/
    ├── database/
    ├── package.json
    ├── README.md
    ├── .gitignore
    └── .git/
```

The [installer](../scripts/install-framework) copies the [distribution inventory](../scripts/framework-files.txt). Use a clean framework checkout so project-specific notes and settings do not travel between teams.

### Step 2. Inspect the existing project

Replace the example path with the root of your own application.

```sh
cd /home/hariharan/Hariharan/learning/ShopEasy
git status --short --branch
git diff --stat
git diff --cached --stat
python3 --version
git --version
codex --version
```

The framework tools require Python 3.11 or newer and Git. Inspect existing instructions, skill names, ignored paths and project settings. Preserve any uncommitted changes. If the worktree is clean and this is the correct base, create a dedicated integration branch.

```sh
git switch -c chore/integrate-ai-sdlc
```

### Step 3. Install the framework

Set the path to the original framework in the same terminal. Check that `pwd` still points to the application before using `"$PWD"` as the destination.

```sh
FRAMEWORK="/home/hariharan/Hariharan/learning/Codex-Codex-AI-SDLC-Framework"
pwd
"$FRAMEWORK/scripts/install-framework" "$PWD"
```

This previews the copy. An existing application may already have `README.md`, `.gitignore`, `.env.example`, `AGENTS.md` or `.codex/config.toml`. Preview again with those files preserved.

```sh
"$FRAMEWORK/scripts/install-framework" "$PWD" --keep-local
```

Review the `KEEP` and `PLAN` lines. Other conflicting paths still stop installation. Compare them individually before retrying. When the preview matches your intended changes, apply it.

```sh
"$FRAMEWORK/scripts/install-framework" "$PWD" --keep-local --apply
git status --short --branch
```

The project should now include these framework components alongside the application.

```text
ShopEasy/
├── frontend/
├── backend/
├── database/
├── AGENTS.md
├── .agents/skills/             # 19 reusable skills
├── .codex/
│   ├── config.toml
│   └── agents/                 # 10 custom agents
├── agents/
├── config/profiles/react-nest-postgres.md
├── workflows/
├── templates/
├── knowledge/
├── scripts/
├── docs/
├── examples/
└── tests/
```

**Retained files need reconciliation.** The installer leaves existing content intact. Step 4 brings the applicable framework guidance into those files.

### Step 4. Open the integrated project in Codex

Review the project configuration before trusting it. Open the application root in Codex desktop or the VS Code extension and start a fresh chat. For the CLI, run this from the same root.

```sh
codex
```

In the CLI, use `/status` to check the effective session permissions. Update the framework path in the first prompt if your checkout is elsewhere.

#### Prompt 1 — Verify framework integration

```text
I have integrated my AI SDLC Framework into this existing
application.

Perform a read-only integration audit.

1. Inspect the repository structure.
2. Identify all applicable AGENTS.md instructions.
3. Identify available project skills.
4. Identify configured Codex subagents.
5. Inspect the framework configuration.
6. Identify existing project conventions.
7. Identify conflicting or duplicate instructions.
8. Identify missing configuration and Git ignore rules.
9. Verify whether the framework is correctly integrated.

The original framework is located at:

/home/hariharan/Hariharan/learning/Codex-Codex-AI-SDLC-Framework

Compare the original framework with this repository where
access permits.

Do not modify application code.
Do not overwrite existing configuration.
Do not expose credentials.

Provide an integration audit with recommended corrections.
```

Compare the audit with the installer’s list of retained files. Check for overrides that might shadow root instructions, duplicate role names and differences in security policy.

#### Prompt 2 — Complete project integration

```text
Apply the safe integration corrections identified in the audit.

Merge the applicable AI SDLC instructions into the existing
AGENTS.md while preserving project-specific instructions.

Reconcile Git ignore rules and environment variable examples.
Preserve stricter security and sandbox settings.

Do not overwrite existing application documentation.
Do not modify business logic.
Do not install external MCP integrations.
Do not modify global Codex settings.

Run the framework validation scripts and report the results.

Show me every file changed and any unresolved conflicts.
```

If a configuration directory is protected, review the proposed edits through your team’s approved process. Start a fresh Codex chat after changing project instructions or configuration.

### Step 5. Teach Codex about the existing application

The framework supplies engineering procedures. The project’s source, tests and configuration establish its actual architecture and business rules.

#### Prompt 3 — Initial architecture discovery

```text
Use $architecture-discovery and $context-management.

Perform a comprehensive discovery of this existing application.

Investigate:

- Repository and module structure
- Application entry points
- Frontend component architecture
- Routing and state management
- Backend controllers, services and repositories
- Database schema and relationships
- Drizzle ORM usage
- REST API contracts
- Authentication and authorization
- Existing business rules
- External integrations
- Background jobs
- Error handling and logging
- Testing infrastructure
- Build and deployment configuration

Verify whether the following stack profile applies:

config/profiles/react-nest-postgres.md

Document verified findings in:

knowledge/project-context/overview.md
knowledge/architecture/summary.md
knowledge/architecture/database.md
knowledge/architecture/api.md
knowledge/architecture/authentication.md
knowledge/engineering/project-conventions.md

Include actual file paths, important symbols and verified
development, build and test commands.

Identify unknowns explicitly.

Replace framework-specific example context with actual
project knowledge where applicable.

Do not modify application source code.
Do not introduce new architecture or dependencies.
```

Check that the resulting project knowledge cites real modules, identifies missing evidence and distinguishes application commands from framework checks.

```text
knowledge/
├── project-context/
│   └── overview.md
├── architecture/
│   ├── summary.md
│   ├── database.md
│   ├── api.md
│   └── authentication.md
├── engineering/
│   └── project-conventions.md
├── decisions/
└── lessons-learned/
```

Future sessions can start with the overview and load the relevant details as needed.

### Step 6. Validate the integration

Run the framework checks from the application root.

```sh
scripts/validate-framework
scripts/validate-documentation
scripts/check-secrets
scripts/check-git
scripts/check-codex
python3 -m unittest discover -s tests -p 'test_sdlc*.py' -v
```

Look for successful structure, link, secret and Git checks, plus Codex discovery of the root guidance, 19 skills and 10 agents. File and link counts can vary by distribution. The framework suite includes a PostgreSQL exercise that can be skipped if local server prerequisites are missing.

The CLI probe uses a disposable Codex home. Check your own session separately. When a validator flags a retained project setting, compare the requirement with the local policy and keep stricter controls. See [troubleshooting](troubleshooting.md).

Run the application’s own documented checks too. Review all changed and untracked files, then use your team’s normal pull request process to adopt the integration. **Repeat the following parts for each requirement.**

## Part 2. Receive and plan a requirement

The [new-feature workflow](../workflows/new-feature.md) defines the stage order. The diagram shows the human decisions and feedback loops around those stages.

```mermaid
flowchart TD
    A[Receive requirement] --> B[Requirement intake]
    B --> C[Business analysis]
    C --> D{Information complete?}
    D -->|No| E[Ask clarification questions]
    E --> C
    D -->|Yes| F[Acceptance criteria]
    F --> G[Architecture discovery]
    G --> H[Gap analysis]
    H --> I[Technical design]
    I --> J[Implementation plan]
    J --> K{Approved scope?}
    K -->|No| J
    K -->|Yes| L[Write failing tests]
    L --> M[Implement feature]
    M --> N[Run tests]
    N --> O{Tests passed?}
    O -->|No| M
    O -->|Yes| P[Security review]
    P --> Q[Independent code review]
    Q --> R{Issues resolved?}
    R -->|No| M
    R -->|Yes| S[Update documentation]
    S --> T[Release readiness]
    T --> U{Ready?}
    U -->|No| V[Hold and resolve blockers]
    U -->|Yes| W[Separate deployment authorization]
```

### The ShopEasy request

Imagine a business analyst sends this message.

> We need to introduce free shipping for customers who purchase products worth ₹1,000 or more. Currently, we charge ₹50 for standard delivery. The checkout page should automatically update the delivery charges whenever the customer changes their cart.

We’ll track this as **SHOP-102**, a new feature for free standard shipping. The business decisions below belong to this exercise. For a real change, use the authorized product owner’s answers.

### Step 7. Start a new requirement

After adoption, start from the appropriate clean development base containing the framework. Create a feature branch and inspect the route.

```sh
git switch -c feature/SHOP-102-free-shipping
scripts/sdlc route new-feature
```

Initialize the tracker once. If the ID already exists, [resume it](#part-8-resume-a-session) or choose a new ID for a different request.

```sh
scripts/sdlc start SHOP-102 new-feature \
  --source "Product owner request for free standard shipping"
scripts/sdlc status SHOP-102
```

The next step should begin with `Next: intake business-analyst requirement-intake`. Two files now exist in the application.

```text
knowledge/project-context/tasks/SHOP-102/
├── record.json
└── handoff.md
```

`record.json` holds the structured evidence. `handoff.md` is a generated summary with the next stage, owner and blockers. Each successful `advance` command refreshes the handoff. Keep the coordinator as the single writer for this record.

### Step 8. Analyze the incoming requirement

The Business Analyst uses `$requirement-intake`, `$requirement-analysis` and `$clarification-engine` to distinguish confirmed behavior from decisions that still need an owner.

#### Prompt 4 — Analyze the incoming requirement

```text
We are starting requirement SHOP-102.

Follow AGENTS.md and workflows/new-feature.md.

The tracker has already been initialized.

Use $requirement-intake, $requirement-analysis and
$clarification-engine.

Act as the Business Analyst.

Here is the original business requirement:

"We need to introduce free shipping for customers who purchase
products worth ₹1,000 or more. Currently, we charge ₹50 for
standard delivery. The checkout page should automatically
update the delivery charges whenever the customer changes
their cart."

Perform the following:

1. Classify the requirement.
2. Extract the business objective.
3. Identify stakeholders.
4. Identify functional requirements.
5. Identify non-functional requirements.
6. Extract existing and proposed business rules.
7. Identify dependencies.
8. Identify edge cases.
9. Identify ambiguities and contradictions.
10. Perform preliminary impact analysis.

Use the existing project knowledge and inspect relevant code
where necessary.

Record verified intake and analysis evidence using:

scripts/sdlc advance SHOP-102 intake
scripts/sdlc advance SHOP-102 analysis

Supply the evidence through standard input as required by
the tracker.

Keep clarification pending until essential business decisions
have been resolved.

Ask me focused clarification questions.

Do not implement anything yet.
```

Look for questions that change the price or verification strategy.

| ID | Clarification question |
| --- | --- |
| Q1 | Is the threshold calculated before or after coupons? |
| Q2 | Does exactly ₹1,000 qualify? |
| Q3 | Are taxes included in eligibility? |
| Q4 | Does the benefit apply to express delivery? |
| Q5 | What happens when a customer removes an item? |
| Q6 | Does the benefit apply to guests? |
| Q7 | Should shipping be recalculated during final order submission? |
| Q8 | Are there product or geographical exclusions? |

For example, the timing of a coupon changes which customers receive free shipping.

| Cart value | Coupon | After discount | Eligible before coupon | Eligible after coupon |
| ---: | ---: | ---: | --- | --- |
| ₹1,200 | ₹100 | ₹1,100 | Yes | Yes |
| ₹1,050 | ₹100 | ₹950 | Yes | No |
| ₹1,000 | ₹50 | ₹950 | Yes | No |

### Step 9. Confirm business rules and acceptance criteria

For this exercise, assume the product owner confirmed the following answers. Do not represent example approvals or answers as real evidence.

#### Prompt 5 — Confirm business rules

```text
Here are the confirmed business decisions for SHOP-102.

1. Free shipping eligibility is calculated after applying
   valid coupons and discounts.

2. Exactly ₹1,000 qualifies for free shipping.

3. Taxes and delivery charges are excluded from the
   eligibility calculation.

4. Standard delivery costs ₹50 below the threshold.

5. Express delivery remains unchanged at ₹150.

6. Both guest and registered customers are eligible.

7. Recalculate shipping whenever cart items, quantities,
   coupons or delivery methods change.

8. Recalculate and validate shipping on the backend during
   final order placement.

9. Existing coupon validation rules remain unchanged.

10. There are no additional product or geographical exclusions
    within the existing supported delivery area.

Use $acceptance-criteria.

Record the resolved clarification stage and generate
measurable acceptance criteria with stable AC IDs.

Use Given, When and Then wherever appropriate.

Include positive, negative, boundary and regression scenarios.

Advance the clarification and acceptance stages using the
SDLC tracker.

Do not begin implementation.
```

Use the resulting IDs consistently in design, file mappings and test evidence. The following set illustrates the rest of this guide.

| ID | Scenario | Expected result |
| --- | --- | --- |
| AC-1 | Discounted subtotal ₹1,000 | Free standard shipping |
| AC-2 | Discounted subtotal ₹999.99 | ₹50 standard shipping |
| AC-3 | Discounted subtotal ₹1,500 | Free standard shipping |
| AC-4 | ₹1,050 subtotal with ₹100 coupon | ₹50 standard shipping |
| AC-5 | Express delivery selected | ₹150 unchanged |
| AC-6 | Item removed below threshold | Shipping recalculated |
| AC-7 | Guest checkout | Same eligibility rules |
| AC-8 | Client submits incorrect shipping fee | Server recalculates authoritative total |
| AC-9 | Invalid coupon | Existing validation preserved |
| AC-10 | Tax increases total beyond ₹1,000 | Eligibility based on pre-tax discounted subtotal |

**Optional manual example.** This is how Codex can supply structured evidence through standard input. Run it only if `acceptance` is still the next pending stage and these are the confirmed criteria. Skip it if Prompt 5 already completed the stage.

```sh
scripts/sdlc advance SHOP-102 acceptance <<'JSON'
{
  "AC-1": "Standard shipping is free at exactly ₹1,000 after discounts.",
  "AC-2": "Standard shipping costs ₹50 at ₹999.99 after discounts.",
  "AC-3": "Standard shipping is free above ₹1,000 after discounts.",
  "AC-4": "A ₹1,050 basket discounted by ₹100 incurs ₹50 shipping.",
  "AC-5": "Express delivery remains ₹150.",
  "AC-6": "Cart changes trigger shipping recalculation.",
  "AC-7": "Guest and registered customers have identical eligibility.",
  "AC-8": "The backend recalculates shipping during order placement.",
  "AC-9": "Existing invalid coupon rejection is preserved.",
  "AC-10": "Tax and delivery charges are excluded from eligibility."
}
JSON
```

### Step 10. Discover the existing architecture

The Solution Architect investigates where the price comes from, which components rely on it and where the new rule belongs.

#### Prompt 6 — Investigate the application

```text
Continue requirement SHOP-102.

Use $architecture-discovery and $gap-analysis.

Act as the Solution Architect.

Read the current requirement record and acceptance criteria.

Investigate the existing checkout implementation end to end.

Trace:

1. Cart state management.
2. Checkout page components.
3. Shipping calculation logic.
4. Coupon and discount calculation.
5. Tax calculation.
6. Checkout API requests.
7. Backend controllers and services.
8. Order creation.
9. Database persistence.
10. Payment amount calculation.
11. Existing unit and integration tests.

Identify the current source of truth for order totals.

For each acceptance criterion, identify:

- Existing behavior
- Required behavior
- Gap
- Affected files
- Regression risks
- Relevant existing tests

Provide actual file paths and symbols.

Determine whether database changes are necessary.
Avoid unnecessary architectural changes.

Advance the architecture and gap stages of SHOP-102 using
the tracker.

Do not modify application code.
```

An illustrative call path might look like this. Verify it against actual files and symbols.

```text
CheckoutPage.tsx
       │
       ▼
useCheckout.ts
       │
       ▼
POST /api/checkout/quote
       │
       ▼
CheckoutController
       │
       ▼
CheckoutService
       ├── CouponService
       ├── ShippingService
       └── TaxService
       │
       ▼
OrderService
       │
       ▼
PostgreSQL
```

| Component | Example existing behavior | Potential change |
| --- | --- | --- |
| Shipping service | Fixed ₹50 fee | Conditional calculation |
| Checkout service | Calculates order total | Pass discounted subtotal |
| Checkout UI | Displays shipping charge | Display updated quote |
| Cart state | Tracks item changes | Refresh quote when necessary |
| Order service | Creates order | Revalidate final shipping |
| Database | Stores shipping amount | Confirm whether current schema suffices |
| Payment service | Uses final total | Verify consistency |
| Tests | Fixed fee assertions | Add eligibility boundaries |

### Step 11. Design the solution and plan implementation

Use the Solution Architect and Orchestrator procedures. In a CLI that supports Plan Mode, enter `/plan` before sending the next prompt. Keep the planning phase read-only. Step 12 records the reviewed plan.

#### Prompt 7 — Design the solution

```text
Continue SHOP-102 using the completed architecture and
gap analysis.

Use $technical-design and $implementation-planning.

Prepare a technical design and detailed implementation plan.

Cover:

1. Proposed shipping calculation algorithm.
2. Monetary precision and existing currency representation.
3. Backend responsibilities.
4. Frontend responsibilities.
5. API contract changes.
6. Database impact.
7. Coupon and tax calculation order.
8. Server-side order total validation.
9. Security implications.
10. Performance implications.
11. Unit, integration, component and E2E tests.
12. Regression risks.
13. Rollback strategy.

Map every implementation task to acceptance criteria.

Identify the actual files that need modification.

Use the existing application architecture and dependencies.

Avoid duplicate shipping calculations across frontend and
backend.

Provide a sequenced implementation plan with clear ownership
and verification commands.

Do not implement or edit files in Plan Mode.
```

For an application using integer paise and validated delivery methods, the core rule could look like this pseudocode.

```typescript
if (deliveryMethod === 'EXPRESS') {
  return existingExpressDeliveryFee;
}

const discountedSubtotal = subtotal - validDiscount;
return discountedSubtotal >= 100_000 ? 0 : 5_000;
```

₹50 equals 5,000 paise, ₹150 equals 15,000 paise and ₹1,000 equals 100,000 paise. Use the project’s existing representation and rounding policy.

| Task | Owner | Deliverable |
| --- | --- | --- |
| T1 | QA Engineer | Characterization tests |
| T2 | QA Engineer | Failing eligibility tests |
| T3 | Backend Engineer | Shipping rule |
| T4 | Backend Engineer | Order total validation |
| T5 | Frontend Engineer | Reactive checkout quote |
| T6 | QA Engineer | Integration and regression tests |
| T7 | Security Engineer | Pricing integrity review |
| T8 | Code Reviewer | Independent review |
| T9 | Orchestrator | Documentation and readiness |

### Step 12. Approve the plan and start development

Review the scope and rollback plan. Return to implementation mode. Send the approval prompt only when you have authority to approve that exact scope. If you want to run every TDD prompt separately, ask Codex to pause after recording approval.

#### Prompt 8 — Authorize implementation

```text
I approve the implementation plan for SHOP-102.

The approved scope includes:

- Standard shipping eligibility calculation
- Checkout quote recalculation
- Backend order total validation
- Required frontend changes
- Automated tests
- Relevant documentation

Preserve existing express shipping, coupon validation,
authentication and payment behavior.

You are authorized to make reversible local source code,
test and documentation changes within this scope.

You are not authorized to:

- Modify production systems
- Execute production migrations
- Introduce unrelated dependencies
- Commit or push changes
- Deploy the application
- Modify global Codex configuration

First persist the reviewed technical design and implementation
plan in the SHOP-102 tracker.

Then record this implementation approval with its exact scope
and authority.

Advance the design, plan and approval stages in order.

Begin with characterization tests and test-driven development.
```

The tracker expects an approval object like this.

```json
{
  "decision": "approved",
  "authority": "User approval in SHOP-102 implementation session",
  "scope": "Local checkout shipping changes, tests and documentation"
}
```

The tracker checks that approval is recorded before accepting implementation evidence. Your organization verifies who can grant that approval.

## Part 3. Develop and test

### Step 13. Write characterization tests

The QA Engineer captures existing behavior before changing production code. If Codex has already started this work under Prompt 8, review the baseline and continue from the first unfinished phase.

#### Prompt 9 — Protect existing behavior

```text
Continue SHOP-102.

Use $characterization-testing.

Before modifying existing production code, identify and
capture the current behavior of:

- Standard shipping calculation
- Express shipping calculation
- Valid coupon handling
- Invalid coupon handling
- Tax calculation
- Order total calculation
- Guest checkout
- Registered customer checkout

Use the existing test framework.

Run the baseline tests and report the results.

Separate behavior that must remain unchanged from behavior
that SHOP-102 intentionally changes.

Record baseline failures independently.

Do not silently modify existing assertions to make them pass.

Do not implement the new shipping rule until the relevant
baseline has been established.
```

| Existing behavior | Expected after change |
| --- | --- |
| Express shipping costs ₹150 | Preserved |
| Invalid coupons are rejected | Preserved |
| Tax calculation follows existing rules | Preserved |
| Standard shipping below ₹1,000 costs ₹50 | Preserved |
| Standard shipping at ₹1,000 costs ₹50 | Intentionally changed to ₹0 |

### Step 14. Follow test-driven development

Work through RED, GREEN and REFACTOR with `$testing-and-tdd`. Save the baseline and expected failures in the test report. The tracker’s `tests` stage should describe the current candidate.

#### Prompt 10 — RED · Generate failing tests

```text
Continue SHOP-102 using $testing-and-tdd.

Enter the RED phase.

Create meaningful failing tests for the new shipping
eligibility rules.

Cover:

- Exactly ₹1,000
- One paisa below ₹1,000
- One paisa above ₹1,000
- Coupon reducing an eligible cart below the threshold
- Express shipping above the threshold
- Removing an item from an eligible cart
- Backend recalculation during order submission
- Tax exclusion from the eligibility calculation

Map each test to its acceptance criterion.

Use existing test conventions and fixtures.

Run the tests.

Confirm that failures occur because the requested behavior
is missing, rather than because of compilation, fixture or
environment problems.

Do not implement the feature during this phase.

Report the failing assertions and their causes.
```

Here is an illustrative TypeScript test. Adapt the signature and runner to the actual application.

```typescript
describe('Standard shipping eligibility', () => {
  it('AC-1: provides free shipping at ₹1,000', () => {
    expect(calculateShipping(100_000, 'STANDARD')).toBe(0);
  });

  it('AC-2: charges ₹50 below ₹1,000', () => {
    expect(calculateShipping(99_999, 'STANDARD')).toBe(5_000);
  });

  it('AC-5: preserves express delivery', () => {
    expect(calculateShipping(150_000, 'EXPRESS')).toBe(15_000);
  });
});
```

#### Prompt 11 — GREEN · Implement the feature

```text
Continue SHOP-102.

Enter the GREEN phase.

Use the applicable skills:

$backend-development
$frontend-development
$testing-and-tdd

Implement the approved technical design using the smallest
maintainable changes necessary.

Backend:

- Calculate eligibility using the discounted subtotal.
- Preserve existing monetary precision.
- Preserve express delivery behavior.
- Recalculate authoritative shipping during order placement.
- Preserve existing validation and error handling.

Frontend:

- Display shipping charges from the authoritative quote.
- Refresh the quote when relevant cart state changes.
- Handle loading, errors and stale responses.
- Preserve accessibility and responsive design.

Follow the existing project conventions.

Run focused tests after each meaningful change.

Do not weaken assertions.
Do not modify unrelated functionality.
Do not introduce unnecessary dependencies.

Report changed files and map them to acceptance criteria.
```

#### Prompt 12 — REFACTOR · Improve implementation quality

```text
Continue SHOP-102.

Enter the REFACTOR phase.

Review the implementation for:

- Duplicated business logic
- Unnecessary abstractions
- Hardcoded monetary values
- Naming and readability
- Separation of responsibilities
- Unexpected side effects
- Repeated API requests
- Stale frontend state
- Compatibility with existing consumers

Make only justified improvements.

Run the focused tests after refactoring.

Prepare implementation evidence for every acceptance
criterion, including actual changed file paths.

Advance SHOP-102's implementation stage with the verified
implementation evidence.
```

#### Observed results from the disposable rehearsal

A simplified Node.js checkout fixture was tested using `node --test`. The two RED failures were the exact-threshold and above-threshold free shipping cases.

| Phase | Observed result |
| --- | --- |
| Baseline | 3 passed |
| RED | 4 passed, 2 failed |
| GREEN | 6 passed, 0 failed |

These results cover the isolated pricing fixture only. The ShopEasy application, browser, database and payment integration need their own evidence.

### Step 15. Run complete QA verification

#### Prompt 13 — Execute the test strategy

```text
Perform complete QA verification for SHOP-102.

Use $testing-and-tdd.

Read the acceptance criteria and inspect the final
implementation.

Create an acceptance-criteria-to-test-case matrix.

Execute all applicable existing project checks:

1. Type checking
2. Linting
3. Unit tests
4. Integration tests
5. REST API tests
6. Frontend component tests
7. Checkout E2E tests
8. Regression tests
9. Build verification
10. Accessibility checks

Verify that the checkout quote, persisted order amount
and payment amount remain consistent.

Test discounts, quantity changes, express shipping,
guest checkout, invalid inputs and rounding boundaries.

Use isolated test environments and synthetic data.

For every check, clearly record:

- Test ID
- Acceptance criterion ID
- Exact command
- Expected result
- Observed result
- Status

Use only these status values:

passed
failed
blocked
not-run

Do not claim that unexecuted tests passed.

Create a test report using the framework template.

Advance the tests stage with actual execution evidence.

If a test fails, investigate the cause and fix it within the
approved scope before presenting the final candidate results.
```

Use the [test report template](../templates/test-report-template.md) to capture observed outcomes. This example matrix lists scenarios to run, without assuming results.

| Test ID | AC | Test scenario |
| --- | --- | --- |
| UT-01 | AC-1 | Exactly ₹1,000 |
| UT-02 | AC-2 | ₹999.99 subtotal |
| UT-03 | AC-4 | Coupon threshold crossing |
| UT-04 | AC-5 | Express delivery |
| API-01 | AC-8 | Server recalculates shipping |
| UI-01 | AC-6 | Quantity changes |
| E2E-01 | AC-7 | Guest checkout |
| UT-05 | AC-3 | Above threshold |
| API-02 | AC-9 | Invalid coupon |
| UT-06 | AC-10 | Tax excluded from the threshold |

Each accepted criterion needs a test entry. Use `blocked` with the missing prerequisite when a browser, database or payment sandbox prevents execution. Use `not-run` for an omitted check. The [tracker field guide](usage-guide.md) describes the JSON format.

## Part 4. Review security and code

### Step 16. Perform a security review

The Security Engineer checks how the application protects pricing integrity. Start with the [security standard](../config/security-standards.md).

#### Prompt 14 — Review pricing integrity

```text
Perform a security review of SHOP-102.

Use $security-review.

Where supported, delegate the review to the configured
security-engineer subagent with a read-only scope.

Review the implementation against:

- config/security-standards.md
- OWASP Top 10
- OWASP API Security Top 10

Focus on:

1. Server-side authority over shipping charges.
2. Validation of monetary values.
3. Coupon validation and discount integrity.
4. Authorization over carts and orders.
5. Object ownership and tenant isolation.
6. Consistency between quote, order and payment totals.
7. Race conditions during checkout.
8. Sensitive information in logs.
9. Error handling and information disclosure.
10. Newly introduced dependencies.

Use code inspection and authorized local test fixtures only.

For each finding include:

- Severity
- Affected component
- Evidence
- Reproduction conditions
- Business impact
- Recommended remediation
- Verification status

Record the scope and limitations even if no findings are
identified.

Use the security report template.

Advance the security stage with verified evidence.

Do not claim that the entire application is secure.
```

For example, a client might submit this order data.

```json
{
  "cartId": "CART-102",
  "deliveryMethod": "STANDARD",
  "shippingFee": 0
}
```

The backend must verify the cart, ownership, applicable discounts and delivery rules before determining the payable amount. Check that the persisted order and payment amount agree with that calculation.

### Step 17. Obtain an independent code review

Use the [configured code reviewer](../.codex/agents/code-reviewer.toml). Give the reviewer the exact candidate and evidence. See the [role guide](agents-guide.md) for permission boundaries and alternatives if delegation is unavailable.

#### Prompt 15 — Request independent review

```text
Perform an independent code review of SHOP-102.

Delegate the review to the configured code-reviewer subagent.

The reviewer must remain read-only and must not have authored
the implementation under review.

Provide the reviewer with:

- Original requirement
- Confirmed business rules
- Acceptance criteria
- Approved technical design
- Final changed files and Git diff
- Test execution evidence
- Security report

Ask the reviewer to inspect the implementation independently.

Review:

1. Functional correctness
2. Acceptance criteria coverage
3. Existing behavior preservation
4. Monetary precision
5. Backend and frontend consistency
6. Authorization and validation
7. Error handling
8. Maintainability
9. Performance
10. Test quality and missing scenarios

Require findings with file paths, line references, impact
and recommended corrections.

Return one of these verdicts:

pass
changes-requested
blocked

If an independent reviewer is unavailable, explicitly report
the review as blocked.

Record the actual reviewer, independence, verdict and
evidence in the SHOP-102 tracker.
```

These illustrative findings show the level of detail to investigate. Record only findings supported by the actual candidate.

| Severity | Possible finding | Recommended action |
| --- | --- | --- |
| High | Order submission uses an outdated quote | Recalculate before persistence |
| Medium | Multiple cart updates produce stale responses | Handle outdated quote responses |
| Low | Threshold duplicated across services | Use the existing shared pricing policy |

#### Prompt 16 — Resolve review findings

```text
Review the findings from the independent code review.

For each finding:

1. Verify whether it is valid.
2. Explain the underlying cause.
3. Apply a focused correction when justified.
4. Add or update regression tests.
5. Rerun affected tests.
6. Reassess security implications.

Preserve the original review evidence in the review report.

Refresh the implementation, testing and security evidence
in the task record.

Request an independent re-review of the updated candidate.

Do not mark findings resolved without verification.

Regenerate the SHOP-102 handoff.
```

`advance` accepts only the next pending stage. To correct completed evidence, update `record.json`, recheck downstream stages and run `scripts/sdlc report SHOP-102`. Keep previous outcomes in the supporting reports. A candidate without an independent passing review stays on hold.

## Part 5. Document and assess readiness

### Step 18. Update project documentation

#### Prompt 17 — Generate engineering documentation

```text
Complete the documentation stage for SHOP-102.

Use $documentation and $context-management.

Review the final verified implementation and update the
applicable project documentation.

Prepare or update:

1. Requirement summary
2. Business rules
3. Technical design
4. Implementation report
5. API documentation
6. Database documentation, if affected
7. Test execution report
8. Security review report
9. Independent code review report
10. Changelog
11. Architecture decisions, if applicable
12. Project knowledge and handoff

Use the existing framework templates.

Store requirement-specific supporting reports under:

knowledge/project-context/tasks/SHOP-102/

Maintain traceability from each acceptance criterion through
implementation and tests.

Do not document proposed behavior as implemented behavior.
Do not include credentials or private customer information.

Advance the documentation stage.

Run:

scripts/sdlc report SHOP-102
scripts/validate-documentation

Summarize the updated documentation.
```

The tracker generates `record.json` and `handoff.md`. Codex prepares the other applicable reports when requested. Inspect the supporting reports separately, since the local link validator covers the distribution and task handoffs.

```text
knowledge/project-context/tasks/SHOP-102/
├── record.json
├── handoff.md
├── requirement.md
├── technical-design.md
├── implementation-report.md
├── test-report.md
├── security-report.md
└── code-review.md
```

### Step 19. Assess release readiness

The Orchestrator checks the exact candidate against the evidence using `$release-readiness` and the [release report template](../templates/release-report-template.md).

#### Prompt 18 — Final release readiness assessment

```text
Perform the final release readiness assessment for SHOP-102.

Use $release-readiness.

Review the exact current candidate and independently verify:

- Every acceptance criterion is implemented.
- Every acceptance criterion maps to changed files.
- Every acceptance criterion has passing test evidence.
- Required application checks have passed.
- Regression testing is complete.
- Security findings are resolved and verified.
- An independent code reviewer has approved the candidate.
- Documentation is current.
- Git changes are limited to the approved scope.
- No credentials are exposed.
- Rollback and monitoring procedures are documented.

Run:

git status --short --branch
git diff --stat
git diff --check
git diff --cached --check
scripts/check-git
scripts/check-secrets
scripts/validate-framework
scripts/validate-documentation

Identify untracked files and inspect their relevance.

Create a release readiness report containing:

- Candidate identity
- Requirement ID
- Acceptance criteria coverage
- Test summary
- Security summary
- Review verdict
- Changed files
- Known limitations
- Deployment considerations
- Rollback procedure
- Monitoring owner
- Final decision

Use ready only when all required evidence is verified.

Otherwise use hold and identify the exact blockers.

Record the release stage.

Run:

scripts/sdlc report SHOP-102
scripts/sdlc check SHOP-102 --ready

Report the actual exit result.

Do not commit, push, merge or deploy anything.
```

### Step 20. Interpret the final release report

This table illustrates a successful ShopEasy candidate. It is an example of the evidence to look for. No ShopEasy application was released during the rehearsal.

| Quality gate | Illustrative result |
| --- | --- |
| Requirements confirmed | Complete |
| Acceptance criteria | 10/10 |
| Implementation | Complete |
| Unit tests | Passed |
| Integration tests | Passed |
| E2E tests | Passed |
| Regression tests | Passed |
| Security review | Verified |
| Independent code review | Pass |
| Documentation | Updated |
| Secret scanning | Passed |
| Rollback plan | Documented |
| **Release readiness** | **READY** |

Run the strict readiness check.

```sh
scripts/sdlc check SHOP-102 --ready
```

When all recorded gates are satisfied, the tracker prints the following message.

```text
Ready according to recorded evidence. No deployment authorized.
```

In the disposable checkout rehearsal, all six pricing tests passed. Independent review was missing, so the actual result was a hold.

```text
Hold: Independent passing review required
Hold: Owner decision is hold
```

| Exit code | Meaning |
| --- | --- |
| `0` | Recorded readiness requirements satisfied |
| Nonzero | Pending stage, blocker, invalid evidence, stale handoff or another check error |

Read the diagnostic before taking action. The tracker checks recorded evidence. It cannot authenticate approvals or prove that a command was executed. **Release readiness and deployment authorization are separate decisions.** Follow your organization’s pull request, approval, CI/CD and deployment process.

## Master prompt

**Part 6. Run the lifecycle from one prompt.** After integrating the framework, use this as an alternative to sending every development prompt. Replace the requirement, authority and permission boundaries with those for the actual work. The explicit delegation permission below applies only if you choose to grant it.

```text
You are operating within my AI SDLC Framework.

Act as the engineering orchestrator for this requirement.

Read and follow:

- AGENTS.md
- Applicable nested AGENTS.md instructions
- config/workflow-standards.md
- Relevant engineering standards
- knowledge/project-context/overview.md
- Applicable architecture documentation
- Relevant stack profile

REQUIREMENT ID:
SHOP-102

REQUIREMENT SOURCE:
Product owner request

REQUIREMENT:

Introduce free standard shipping for customers whose
discounted merchandise subtotal is ₹1,000 or more.

Standard shipping below ₹1,000 costs ₹50.
Express delivery remains ₹150.

Exclude taxes and shipping from eligibility calculations.

Recalculate shipping when cart contents or discounts change.
Validate authoritative shipping charges on the backend
during final order placement.

EXECUTION INSTRUCTIONS:

1. Inspect Git status and preserve existing work.

2. Classify the requirement and select the appropriate
   workflow.

3. Initialize the SDLC tracker if the requirement does not
   already exist. Otherwise resume the existing record.

4. Perform requirement intake and business analysis.

5. Identify missing information and contradictions.
   Ask only essential business questions.

6. Generate measurable acceptance criteria.

7. Discover the existing architecture and business logic.

8. Perform gap and impact analysis.

9. Prepare a technical design and implementation plan.

10. Establish the approved implementation scope before edits.

11. Create characterization tests for existing functionality.

12. Follow RED → GREEN → REFACTOR.

13. Implement the approved requirements using existing
    project conventions.

14. Execute appropriate unit, integration, API, component,
    E2E and regression tests.

15. Perform security review.

16. Delegate an independent review to the configured
    code-reviewer subagent when available.

17. Resolve verified findings and retest affected behavior.

18. Update documentation, project knowledge and traceability.

19. Generate the release readiness report.

20. Run the final readiness check.

Use the framework's configured specialized subagents where
appropriate. I authorize delegation for this scoped task.

Run independent investigations in parallel when beneficial.

Assign one writer per file.
Coordinate shared contracts before implementation.

Use relevant project skills at each stage.

TRACKING REQUIREMENTS:

Use scripts/sdlc to maintain the work item.

Advance completed stages in workflow order with verified
evidence.

Keep record.json and handoff.md current.

Maintain the following traceability:

Requirement
→ Acceptance criteria
→ Technical design
→ Implementation
→ Changed files
→ Test cases
→ Security findings
→ Independent review
→ Release decision

QUALITY REQUIREMENTS:

Never fabricate test results or approval evidence.

Distinguish passed, failed, blocked and not-run tests.

Do not weaken existing tests.
Do not introduce unnecessary dependencies.
Do not replace existing architecture without justification.

PERMISSION BOUNDARIES:

Do not access production systems.
Do not expose credentials.
Do not perform destructive operations.
Do not modify global Codex settings.
Do not commit, push, merge or deploy automatically.

Continue autonomously through authorized reversible work.

Pause only for unresolved essential business decisions,
missing implementation authorization or genuine permission
boundaries.

FINAL OUTPUT:

Provide a consolidated engineering report containing:

- Requirement summary
- Business decisions
- Acceptance criteria
- Architecture findings
- Technical design
- Implementation summary
- Changed files
- Test execution evidence
- Security findings
- Independent review result
- Documentation updates
- Remaining blockers
- Release readiness decision
- Recommended next actions

Begin with investigation.
```

## Part 7. Other work types

Choose the matching [workflow](../config/workflow-standards.md), give each independent requirement its own ID and adapt the scope to the real repository.

### Bug fix

```text
Use my AI SDLC Framework to investigate BUG-201.

Customers cannot create a booking beginning at 12 PM when
another booking ends at exactly 12 PM.

Follow workflows/bug-fix.md.

Use $architecture-discovery, $gap-analysis,
$characterization-testing and $testing-and-tdd.

Reproduce the issue, identify the root cause, preserve
existing booking behavior, write a failing regression test,
implement the smallest correct fix and verify adjacent and
overlapping booking scenarios.

Maintain the tracker, perform independent review and assess
release readiness.

Do not commit, push or deploy.
```

See the [booking availability demonstration](../examples/bug-fix/README.md).

### Database change

```text
Use my AI SDLC Framework for DATA-304.

We need to store delivery instructions against customer
orders and expose an authenticated REST API for managing them.

Follow workflows/database-change.md.

Use $database-engineering, $backend-development and
$testing-and-tdd.

Investigate the existing PostgreSQL schema, Drizzle ORM
conventions, ownership rules and API architecture.

Design the change, assess migration safety, generate the
migration and validate it against an isolated database.

Verify authorization, constraints, data integrity,
compatibility and recovery.

Do not execute any production migration.

Maintain the tracker through release readiness.
```

See the [database and API demonstration](../examples/database-change/README.md).

### Security remediation

```text
Use my AI SDLC Framework for SEC-405.

A security report indicates that order details may be
accessible to customers who do not own those orders.

Follow workflows/security-remediation.md.

Use $security-review, $backend-development and
$testing-and-tdd.

Review the authorization implementation defensively.

Use synthetic local users and isolated fixtures to verify
object ownership restrictions.

Preserve legitimate access and add regression tests covering
authorized and denied access.

Document findings, remediation evidence, residual risks and
release readiness.

Do not probe live systems or access real customer data.
```

See the [order access demonstration](../examples/security-review/README.md).

### Refactoring

```text
Use my AI SDLC Framework for REF-101.

The checkout service contains duplicated pricing logic and
has become difficult to maintain.

Follow workflows/refactoring.md.

Discover the existing architecture.
Create characterization tests.
Identify duplication and responsibility boundaries.

Propose incremental improvements that preserve all observable
business behavior and public contracts.

Implement small changes and rerun regression tests after
each increment.

Maintain traceability and perform independent code review.

Do not introduce unrelated features or dependencies.
```

See the [refactoring workflow](../workflows/refactoring.md).

## Part 8. Resume a session

If you finished analysis yesterday and want to implement the feature today, open the same application and branch in a fresh Codex session. Check the current stage.

```sh
scripts/sdlc status SHOP-102
```

### Resume prompt

```text
Resume requirement SHOP-102 using $context-management.

Read:

AGENTS.md
knowledge/project-context/overview.md
knowledge/project-context/tasks/SHOP-102/record.json
knowledge/project-context/tasks/SHOP-102/handoff.md

Inspect current Git status and relevant changes.

Verify previously recorded evidence against the current
repository state.

Identify:

- Completed stages
- Current pending stage
- Approved business decisions
- Implementation status
- Outstanding tests
- Open findings
- Remaining blockers

Continue from the next valid workflow stage.

Do not repeat completed work unnecessarily.
Do not assume that previous results are still valid without
checking relevant changes.

Keep the task record and handoff updated.
```

## Part 9. Daily commands

Run commands from the application root. Choose the route for the task at hand. Use `start` only for a new ID.

| Purpose | Command |
| --- | --- |
| Inspect repository | `git status --short --branch` |
| Verify framework | `scripts/validate-framework` |
| Verify Codex discovery | `scripts/check-codex` |
| Validate documentation | `scripts/validate-documentation` |
| Check secrets | `scripts/check-secrets` |
| Check Git hygiene | `scripts/check-git` |
| View new feature workflow | `scripts/sdlc route new-feature` |
| View bug fix workflow | `scripts/sdlc route bug-fix` |
| View database workflow | `scripts/sdlc route database-change` |
| Start requirement | `scripts/sdlc start SHOP-102 new-feature --source "Product brief"` |
| Check progress | `scripts/sdlc status SHOP-102` |
| Regenerate handoff | `scripts/sdlc report SHOP-102` |
| Validate requirement record | `scripts/sdlc check SHOP-102` |
| Verify release readiness | `scripts/sdlc check SHOP-102 --ready` |

### Framework reference documents

| What you need | Where to look |
| --- | --- |
| Installation | [Installation guide](installation.md) |
| Daily usage and tracker fields | [Usage guide](usage-guide.md) |
| Available skills | [Skills catalog](skills-guide.md) |
| Specialized agents | [Agents guide](agents-guide.md) |
| New feature workflow | [New feature](../workflows/new-feature.md) |
| React and NestJS conventions | [Stack profile](../config/profiles/react-nest-postgres.md) |
| MCP integrations | [MCP guide](mcp-guide.md) |
| Example tracking record | [Checkout record](../examples/feature-development/record.json) |
| Example generated report | [Checkout handoff](../examples/feature-development/README.md) |

The linked checkout fixture uses SHOP-101 and two pricing criteria. SHOP-102 in this guide extends the scenario to the application lifecycle. Never copy the fixture’s evidence into an actual release record.

For your first real requirement, use the individual prompts to inspect each stage. Once the team is comfortable with the workflow, switch to the [master prompt](#master-prompt). Install once per repository, verify architecture before implementation, use a unique ID for each work item, require test and independent review evidence, and obtain separate authorization for deployment.
