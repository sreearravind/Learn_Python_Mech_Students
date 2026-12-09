# Project authoring template

Copy this structure into a real resource. Replace every authoring prompt with reviewed content before marking it pilot-ready.

## Project identification and metadata

Use a title containing the stable project ID, for example P00. Link its canonical catalogue entry. State level and readiness without duplicating discovery metadata.

## Problem statement

Define the engineering question, measurable outputs and intended use. Explain why computation helps.

## Industrial relevance

Describe the industrial context and realistic applications; avoid exaggerated job or performance claims.

## Learning outcomes

State observable engineering, programming, validation and interpretation outcomes.

## Engineering assumptions

Define the physical model, simplifications, input domain, sign conventions and limits. State what the model excludes.

## Governing equations

Explain each equation before coding. Define quantities and units; cite sources and conditions for material properties.

## Input and output requirements

List quantity, symbol, unit, type, permitted domain and expected output precision. Use SI internally by default and explain conversions.

## Dataset information

State none if unnecessary. Otherwise identify origin, synthetic/experimental status, dictionary, units, missing-data convention, permission and raw-versus-derived files.

## Manual calculation or reference solution

Show at least one independent numerical check with units. Use an analytical result, limiting case or documented reference with tolerance.

## Starter code specification

Link a minimal student starter with purposeful gaps and clear run instructions. Keep it separate from the complete worked solution. Public solutions are available to everyone, not faculty-only.

## Guided development milestones

Plan manual calculation → minimal code → prediction/modification → suitable user interaction → improved logic → validation/error handling → independent challenge → reflection. Defer constructs beyond this level; Level 0 does not require a menu, function, class or exception handler.

## Expected outputs

State concrete reference outputs, units, tolerance and expected figures/tables. Explain whether each value is synthetic, measured or calculated.

## Independent challenge

Extend this same guided project with a new input range, method or design question. Reduce prompts without introducing unexplained prerequisites.

## Validation criteria

List independent checks, physical limits, sign/unit checks and invalid-input behaviour. Specify pass conditions. Code execution alone is insufficient.

## Engineering interpretation

Connect results to the physical problem and industry context; identify uncertainty and limits of the conclusion.

## Submission requirements

Require report, runnable code/notebook, permitted inputs, run instructions, validation evidence, reflection and significant AI assistance. Do not require personal identifiers in this public repository.

## Evaluation rubric

Use the proposed shared 100-mark rubric in docs/faculty/rubric.json and its guidance. Identify any project-specific evidence without silently changing weights. Institutional approval is separate.

## AI-assistance disclosure

Require the learner to explain the equation and code, predict changed-input behaviour, validate independently, state assumptions/limitations and document significant AI help, modifications and checks.

## Optional extensions

Suggest later-level methods or sensitivity studies. Machine learning is never mandatory for the basic project.

## References and downloadable resources

List sources and separate starter/solution/validation resources. All local links must resolve. Include a dataset dictionary when relevant.
