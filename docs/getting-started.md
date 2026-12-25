# First ten minutes

From the repository root run these read-only checks. The test suite writes only disposable fixtures.

```sh
scripts/validate-framework
scripts/validate-documentation
scripts/check-secrets
scripts/check-git
python3 -m unittest discover -s tests -p 'test_sdlc*.py' -v
scripts/check-codex
scripts/sdlc route new-feature
```

Review the [checkout walkthrough](../examples/feature-development/README.md) alongside its [record](../examples/feature-development/record.json). Run `codex` in the trusted root. Check `/status` and enter `/plan` in a CLI that supports it. Try this first prompt.

> Use $requirement-intake on the local checkout exercise. Identify the rule at exactly ₹1,000, map the affected files and propose two boundary tests. Stay read-only. Report what you verified and what the fixture cannot prove.

To execute a planned change, return to the client's implementation mode and specify the approved scope. Use the [tracker guide](usage-guide.md) for real requests. Follow [installation](installation.md) to adopt the framework elsewhere.
