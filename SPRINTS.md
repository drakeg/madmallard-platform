# Sprints

## Completed milestones
- PR #27: Remove retired analytics service and database integration.
- PR #28: Add read-only runtime audit and update deployment documentation.
- PR #29: Add LAN-readiness checker and setup guide.
- PR #30: Add HTTP smoke-check script and CI unit tests.

## Sprint 1 — Deployment reliability (in progress)
Goal: make existing services verifiably usable before adding apps.
- [x] HTTP smoke-check foundation (PR #30).
- [ ] Diagnose observed HTTP timeouts/disconnects on local deployment; document root causes.
- [ ] Add reliable per-service health probes, avoiding false healthy reports.
- [ ] Verify at least one full login and service workflow for each app.
Acceptance: Compose validates, CI passes, local smoke tests pass, data persists after safe recreate, and failure cases are documented.

## Sprint 2 — Operator usability (planned)
- [ ] Provide one documented, LAN-accessible entrypoint and application inventory.
- [ ] Add safe backup/restore drill and deployment preflight.
Acceptance: a new operator can configure, launch, monitor and recover the suite using documented steps.

## Sprint 3 — SMB pilot (planned)
- [ ] Define supported app bundle, onboarding checklist, security baseline and support boundaries.
- [ ] Pilot with a consenting SMB and collect measured setup effort and willingness-to-pay feedback.
Acceptance: repeatable pilot deployment and evidence-backed value proposition.

## Sprint 2A — Commercial white-label foundation (in progress)
- [x] Record component eligibility and add fail-closed readiness checker with regression tests.
- [ ] Verify licensing and branding evidence per deployed version; evaluate automation replacement.
- [ ] Implement database-backed owner bootstrap, role delegation and branded portal.
- [ ] Verify customer branding across application surfaces and isolated deployments.
Acceptance: commercial readiness checker passes with reviewed evidence, end-to-end branding and security tests pass. Sprint 1 runtime verification remains open.

- [x] Add standalone authenticated portal prototype with database-backed name and color, admin and regression tests.
- [ ] Integrate portal into Compose, add secure browser owner setup and delegated roles, verify runtime.

- [x] Add optional portal Compose overlay, WSGI server, persistent volume and container smoke-test CI.
- [ ] Verify CI and live deployment; implement browser owner bootstrap and delegated roles.
