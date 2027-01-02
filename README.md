# CodinGame Solves

## Description

A collection of my [CodinGame](https://www.codingame.com/) solves

Profile: [Static7424](https://www.codingame.com/profile/aa1b1f15aed409ffdf1f8977249b69c21221406)

## Folder Structure

```text
.
├── easy_puzzles
│   ├── ascii_art
│   ├── defibrillators
│   ├── horse_racing_duals
│   ├── mime_type
│   ├── onboarding
│   ├── power_of_thor_episode_1
│   ├── temperatures
│   ├── the_descent
│   └── unary
├── medium_puzzles
│   └── there_is_no_spoon_episode_1
└── scripts
```

Each puzzle folder holds the puzzle's description, its solution and its tests.

## Running a Solution on CodinGame

Copy the whole solution file, such as `easy_puzzles/unary/unary.py`, into the CodinGame console with Python 3 selected.

## Initial Setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then install the project's Python version and packages from the repo's root folder:

```shell
uv sync
```

## Running the Tests

The tests use the same names, inputs and expected outputs as the test cases on CodinGame. Run them from the repo's root folder.

### Every Puzzle

```shell
uv run pytest
```

### One Puzzle

```shell
uv run pytest [difficulty]_puzzles/[puzzle_name]
```

For example:

```shell
uv run pytest easy_puzzles/unary
```

## Checking Against CodinGame

This compares every test case and puzzle README with the CodinGame website and lists any differences. It never runs a solution there.

```shell
uv run python scripts/check_against_codingame.py
```

- It uses addresses CodinGame does not document, so it can stop working without warning
- For the READMEs, it compares words, numbers and signs such as `≤` but not punctuation, images or ASCII art
- For `onboarding`, it compares the ship names but not the distances or turn order, which only exist while the game runs
- For `power_of_thor_episode_1` and `there_is_no_spoon_episode_1`, it compares the inputs but CodinGame provides no expected outputs
- When you add a puzzle, add its input layout to `_matches_input` in the script
