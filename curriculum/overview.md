# Curriculum overview

PyMech Learning Hub is the provisional display name for **Python for Mechanical Engineering Students**, maintained by Dr. Sreearravind M. The repository name stays unchanged. This is an educational development project, not an accredited or certified course.

## Learning sequence

Engineering problem → Theory → Mathematical model → Python concepts → Implementation → Validation → Interpretation → Reflection.

Begin with quantities and a manual calculation. Introduce code to express the model, not to hide it. Levels 0–2 use the standard library; arrays, tables and plotting arrive only when a problem needs them. Numerical methods and capstones follow data literacy. Machine learning is optional future enrichment.

## One curriculum with two pathways

Guided learners see a worked example, partially completed code, expected output, common errors and an independent numerical check. They then predict an input change, modify the code and explain the result. Independent learners extend the same activity with fewer prompts, an alternative method or a parameter study. Do not duplicate lesson files for the pathways.

Progress through: manual calculation; minimal code; prediction/modification; input interaction where appropriate; improved logic; validation/error handling; independent challenge; reflection. These are revisits across levels, not eight mandatory programming features in every first lesson. Level 0 needs neither functions nor exception handling.

## Curriculum records

[levels.json](levels.json) is the canonical seven-level sequence. [projects.json](projects.json) owns the 24 stable project IDs, discovery metadata and content references. Durations are learner estimates, not official contact hours. A project may require its own level's concepts: level records never depend on their projects, so this creates no curriculum cycle.

All records are planned. The three initial model projects are P00 (unit conversion), P01 (axial stress and strain) and P06 (beam reactions). Their full teaching materials belong to Phase 4. Existing generic data-analysis utilities/notebook remain available but are not a completed beginner lesson or one of these projects.

## Student readiness versus content readiness

Student readiness means the learner can explain the prerequisites and demonstrate the previous skills. It is a teaching judgement, not a public learner record. Content readiness describes whether a learning resource has been authored, reviewed and piloted. Metadata does not establish student mastery. See [readiness rules](../docs/development/content-readiness.md).

## Evidence of learning

Require an equation explanation, input-change prediction, independent check, physical interpretation and limitations. A correct printed number alone is insufficient. In early activities work individually; in later teams require each learner to explain a contribution. Use industry examples from mechanical design, manufacturing, testing and reliability without promising employment outcomes.
