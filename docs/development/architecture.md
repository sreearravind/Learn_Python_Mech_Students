# Foundation architecture

## Baseline and branch policy

The baseline recheck on 9 December 2026 confirmed default branch `copilot/build-starter-repository` at `15279f93a6a78372cbdb7b84bb4f27ea08ff8315`; `main` remains at `bc65a6dfe14bf887550ba28ae89f0a8409a40d01`. Work is on `development/pbl-foundation`, descended from the starter. Do not reset, delete or force-push these branches. Target the existing default branch for the Phase 2 draft PR. A later reviewed migration can establish main as the stable default while preserving history.

## Sources and ownership

| Path | Purpose |
|---|---|
| curriculum/ | Canonical level/project metadata and learning design |
| docs/student/ | Onboarding, troubleshooting, units, responsible AI and submission guidance |
| docs/faculty/ | Teaching, review, pilot feedback and assessment |
| docs/development/ | Architecture, readiness, validation, dependencies and licensing decisions |
| templates/ | Authoring and submission contracts, not finished lessons |
| src/, data/, notebooks/, tests/test_eng_utils.py | Original tested starter, preserved in this phase |
| tools/ | Standard-library content validation |
| requirements/ | Scientific, developer and notebook dependency groups |
| .github/workflows/ | Validation only in Phase 2 |

Future lessons/projects will have one canonical explanation and separate student starter and openly accessible worked-solution files. Future site templates/assets plus a small Python build will render source content into generated `dist/` pages, catalogue metadata and downloadable files. No handwritten duplicate of the lesson prose in HTML. No empty lessons, site or dist folders are needed yet.

## Future website boundary

Static HTML/CSS/vanilla JavaScript with readable HTML before JavaScript enhancement. Relative paths must work under `/Learn_Python_Mech_Students/`. Copy downloads into the publishing output rather than linking above its root. Colab or local Python executes code; Pages does not execute Python server-side. Optional local progress must explain its device/browser-local scope and tolerate blocked storage. Authentication, personal-data collection, backends and formal assessment monitoring are out of scope.

## Preserved assets and migration

Keep the utility, original CSV, notebook and utility tests byte-for-byte unchanged in Phase 2. Keep the old problem-statement index and team-template path as navigation pointers once improved guidance exists. Later relocation of the generic notebook/data must update imports, relative paths and tests together. Do not copy substantial Course Hub code or content without resolving permission. Its navigation/design ideas inform the future site; no changes are made to that repository.

## Metadata conventions

JSON uses schema_version 1; stable IDs are L0–L6 and P00–P23. Prerequisites refer to these IDs; prerequisite_knowledge is human-readable engineering knowledge. Estimated durations use positive integer minutes. Content refs are repository-relative file paths, never guessed future paths. Planned records use empty content_refs and reviews. Content policies and template sections are centralised in curriculum/content-contract.json; assessment marks and bands live in docs/faculty/rubric.json. No learner personal data belongs in these records.
