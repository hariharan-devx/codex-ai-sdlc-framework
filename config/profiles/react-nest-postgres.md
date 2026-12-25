# React and NestJS service profile

Apply only to matching modules. Infer package manager and scripts from the lockfile, workspace manifest and CI. Check installed versions before selecting APIs.

- React with strict TypeScript and Material UI uses theme spacing, breakpoints and accessible form controls. Tie helper text to fields, manage dialog focus and surface async failures. Keep network state in the existing query layer.
- Node.js and NestJS expose REST APIs through controllers, guards, injectable services and repositories. Parse unknown input using Zod at the boundary, reject unexpected privileged fields and map validation issues to safe 400 responses. Document the success DTO, 401, 403 or non-disclosing 404, and conflict semantics.
- JWT with HTTP-only cookies requires Secure, limited path and lifetime, appropriate SameSite and CSRF protection for unsafe methods. Validate issuer, audience, expiry and allowed algorithms using maintained libraries. Rotate refresh sessions and support revocation. Never return tokens to frontend code.
- PostgreSQL with Drizzle ORM uses explicit constraints and reviewed generated SQL. Review nullable changes and lock duration. Use transaction-scoped repositories for multi-write operations. Prove unique conflicts and rollback using a disposable PostgreSQL instance.
- Verify a keyboard-only form flow, request validation, denied access for a different tenant, repeated submissions, database round-trip and the browser cookie policy. Record actual project commands in the context file.
