# PyMech Learning Hub

**Python for Mechanical Engineering Students**  
*Learn Python. Solve Engineering Problems.*

Learn to translate a mechanical engineering problem into a calculation, a small Python program and an answer you can justify. PyMech Learning Hub is a provisional display name; this repository is in **Phase 2 foundation development**. The learning website and full project lessons are not yet available.

## Who is this for?

Undergraduate Mechanical Engineering students, including complete programming beginners. Start with school-level arithmetic and familiar engineering quantities. You do not need Git, scientific Python packages or machine learning to begin. On a phone, use the Colab guide; a PC or college lab is more comfortable for longer work.

## Why Python?

Mechanical engineers repeat calculations, inspect measurements and explain graphs. Python can help with unit conversion, load cases, dimensional inspection, thermal records and mechanical tests. It does not replace equations, assumptions, measurement quality or engineering judgement.

## How learning works

Engineering problem → Theory → Mathematical model → Python concepts → Implementation → Validation → Interpretation → Reflection.

First calculate by hand, then express the same model in minimal code. Predict an input change before running it. Add interaction, loops and error handling only when the level introduces them.

## Choose your learning pathway

- **Guided:** worked example, partially completed starter, expected result, small changes, errors and a hand check.
- **Independent:** extend that same task with fewer prompts, an alternative method or a parameter study.

Both use the same curriculum. A correct output is only one part of the evidence; explain the model and its limits. See the [curriculum overview](curriculum/overview.md).

## Curriculum roadmap

| Level | Focus |
|---|---|
| 0 | Getting Started |
| 1 | Python Fundamentals |
| 2 | Programming Logic |
| 3 | Engineering Data Handling |
| 4 | Engineering Visualisation |
| 5 | Intermediate Engineering Computation |
| 6 | Capstone Project-Based Learning |

The [level metadata](curriculum/levels.json) defines outcomes, prerequisites, estimated time and status. All levels are currently planned. Learner confidence and content readiness are different; see [readiness definitions](docs/development/content-readiness.md).

## Proposed project catalogue

The [24-project catalogue](curriculum/projects.json) spans mechanics, materials, manufacturing, thermal engineering, fluids, machine design and fatigue. All 24 entries are **planned**, not completed lessons. The first model projects will be P00 unit conversion, P01 axial stress and strain, and P06 beam reactions. Data handling, visualisation and capstones follow later.

## Start with one calculation

Choose the [Colab guide](docs/student/colab.md) or [Windows guide](docs/student/windows-python.md). Run this in a code cell or Python editor:

```python
length_mm = 250
length_m = length_mm / 1000
print(length_m, "m")
```

Expected output: `0.25 m`. Hand check: 1000 mm = 1 m, so 250 mm is one quarter of a metre. Before replacing 250 with 500, predict the new output. This onboarding example needs no package installation and is not a completed P00 project.

## Learning resources

- [Student starting guide](docs/student/start-here.md)
- [Glossary](docs/student/glossary.md), [common errors](docs/student/troubleshooting.md) and [units](docs/student/units.md)
- [Responsible AI use](docs/student/responsible-ai.md) and [submission guidance](docs/student/submissions.md)
- [Faculty teaching guide](docs/faculty/teaching-guide.md) and [pilot feedback](docs/faculty/pilot-feedback.md)
- Existing [generic notebook](notebooks/00_starter_template.ipynb), [synthetic CSV](data/sample_experiment_data.csv) and [utility code](src/eng_utils.py): later-level reference material, not the beginner starting route

## Repository structure

| Folder | Contents |
|---|---|
| curriculum/ | Canonical level/project metadata and teaching design |
| docs/student/ | Setup and learning support |
| docs/faculty/ | Teaching, assessment and pilot guidance |
| docs/development/ | Architecture, validation and project decisions |
| templates/ | Lesson, project and submission formats |
| src/, data/, notebooks/ | Preserved original engineering-analysis starter |
| tests/, tools/, requirements/ | Tests, content checks and dependency groups |

Some foundation files arrive in later segments of this branch. See the [progress record](docs/development/phase-2-progress.md), [architecture](docs/development/architecture.md), [roadmap](ROADMAP.md) and [changelog](CHANGELOG.md).

## Contributions

Students can start without a GitHub account and submit through a faculty-approved channel. Do not upload personal identifiers or marks to this public repository. Faculty contributors should check engineering assumptions, units, prerequisite burden and validation evidence. See [CONTRIBUTING.md](CONTRIBUTING.md) for branch and review instructions once the foundation segment is complete.

## Testing and technical validation

From the repository root, contributors will use:

```bash
python -m pip install -r requirements/dev.txt
python -m pytest
python tools/check_content.py
```

The original utilities and 12 baseline test cases are preserved. Dependency policy and checks are established in Segment 2D; do not infer Windows or Colab compatibility from Linux tests. For the retained notebook workflow, use [dependency guidance](docs/development/dependencies.md) when that segment is complete. Beginners do not need these contributor commands.

## Development status

Phase 1 was approved with refinements. Phase 2 establishes the foundation; Phase 3 builds the website; later phases deliver the curriculum. Future deployment destination: https://sreearravind.github.io/Learn_Python_Mech_Students/ — **not verified or deployed by this work**.

The default branch remains `copilot/build-starter-repository`. Phase 2 changes are on `development/pbl-foundation`. The existing `main` branch is not the learning release. Do not change branches based on old setup instructions.

## Maintainer and licensing

Maintainer: **Dr. Sreearravind M**. PyMech is a working display name, not an accreditation or certification claim. A definitive licence is **pending explicit maintainer approval**. The [licensing recommendation](docs/development/licensing-recommendation.md) separates code, teaching materials, datasets and third-party resources. No broad reuse permission is granted by this proposal.
