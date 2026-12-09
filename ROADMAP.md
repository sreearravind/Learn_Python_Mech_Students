# Development roadmap

| Phase | Scope | Acceptance checkpoint |
|---|---|---|
| 1 | Audit and architecture | Approved with Phase 2 refinements |
| 2 | Metadata, guides, templates, dependencies and validation | Draft PR reviewed; no release merge assumed |
| 3 | Static website foundation | Responsive navigation, shared templates, catalogue, relative paths and accessibility checks |
| 4 | Levels 0–2 and P00/P01/P06 | Complete guided/independent materials, hand checks, tests and learner pilot |
| 5 | Levels 3–4 | Documented datasets, runnable notebooks and physically interpreted plots |
| 6 | Levels 5–6 and capstones | Numerical validation, uncertainty/model limits and assessable submissions |
| 7 | Release QA and approved deployment | Tested downloads/navigation, reviewed merge, successful workflow and live-site verification |

## Next proposed work after Phase 2 review

1. Implement a small Python renderer using canonical curriculum metadata and Markdown.
2. Add shared semantic HTML, accessible navigation, CSS tokens and minimal vanilla JavaScript.
3. Render Home, Start, Learning Path, Projects, Practice, Resources, Faculty and About routes.
4. Add project filters for domain, difficulty, skills, prerequisites and time; planned cards must not imply ready lessons.
5. Build relative URLs and downloadable resources under the repository subpath; preserve useful navigation without JavaScript.
6. Check keyboard operation, contrast, narrow layouts, zoom, empty states and storage failures.
7. Present the built site for review. Pages publication and release-branch migration require a separate reviewed step.

No authentication, database, personal-data collection, Google Sheets backend or mandatory machine learning is planned for the initial hub. Do not start Phase 3 before the Phase 2 review.
