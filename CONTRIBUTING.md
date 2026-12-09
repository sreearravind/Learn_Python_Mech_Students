# Contributing to PyMech Learning Hub

## Students

Begin with the [student guide](docs/student/start-here.md); Git is optional. Submit through the faculty-approved channel. Do not publish names, registration numbers, marks, email addresses, credentials or confidential industrial data. If contributing an example, explain your equation/code, prediction, independent check, limitations and significant AI assistance.

## Faculty and developers

1. Check the current remote default branch and its latest commit before starting. At the Phase 2 checkpoint it is `copilot/build-starter-repository`, not `main`.
2. Create a focused feature branch from the reviewed base, or coordinate changes to `development/pbl-foundation`. Preserve existing history; never reset or force-push another contributor's branch.
3. Use the [lesson](templates/lesson.md) and [project](templates/project.md) templates. Keep metadata canonical in curriculum JSON. Keep starters separate from worked solutions; all files in this public repository are publicly accessible.
4. Keep guided and independent activities in one learning resource. Include industrial relevance, units, assumptions, expected outputs and genuinely independent checks. Do not use scientific libraries in Levels 0–2.
5. Update the changelog/progress record and relevant references. Run the utility tests and content validator described in the development documentation.
6. Open a draft PR against the current agreed base; for this phase that is `copilot/build-starter-repository`. Explain the problem, resulting behaviour, teaching decisions, validation and known limitations. Request review; do not merge without maintainer approval.

## Review checklist

- Is the engineering problem meaningful, with clear quantities and valid equations?
- Are assumptions, property conditions, SI conversions and limits explained?
- Can a beginner follow the current-level syntax and error guidance?
- Are data origin/units and AI assistance disclosed?
- Are IDs, prerequisite edges, links and readiness evidence valid?
- Can another person reproduce the result from the inputs?
- Does the author have permission to contribute every included asset?

Licensing is pending; follow [the recommendation and decision record](docs/development/licensing-recommendation.md). Do not assume a public source grants reuse rights. Student authorship and permissions must be handled before incorporation; educational participation alone is not a blanket permission to publish work. Do not copy substantial Course Hub code/content during this phase.

## Scope

Phase 2 is foundation only. No website deployment, default-branch change, authentication, database or submission backend. Later stages require their review checkpoints.
