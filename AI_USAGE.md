# AI usage

## Tool
Claude (Anthropic), used as a chat assistant.

## What AI did
Claude suggested the project, wrote the code, tests and draft documents, and explained each step.

## What I did
I ran the programs and tests on my Windows computer, placed the files, fixed setup problems with guidance, and uploaded each change to GitHub.

## Representative prompts (translated from Roman Urdu)
- "This is my final project. What has to be done in it? Help me build it."
- "I have no team. Tell me which project to build."
- "What is Sudoku? Explain it to me."
- "Python was not found" (error pasted to get a fix)
- "Check my course lectures and match the project with them."

## Strategy
Built one feature at a time: baseline, CSP, hints, benchmark, screen. Ran each before uploading.

## Validation
- 9 pytest tests pass
- The CSP answer is checked against the backtracking answer on the sample puzzle
- Invalid puzzles are rejected

## Challenges
`python` and `uv` commands were not recognised in the terminal; cached files were uploaded by mistake and later deleted.
