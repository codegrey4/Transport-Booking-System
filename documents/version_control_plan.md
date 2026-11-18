# Version Control Plan

## Repository

- **Repository name:** Farooqui_Khadija24386425_ISErepo
- **Default branch:** master
- **Directories:**
    - `code/` – production code, test code and `vehicles.csv`
    - `documents/` – version control plan, design documents and the report

## Branching strategy

The `master` branch will always hold a working version of the program. New features, refactoring and testing will each be developed on a separate branch, so unfinished or broken code never affects the working version. A branch is merged into `master` only after its merge condition below has been checked.

Branches are merged with `git merge --no-ff`, so each branch appears as a merge commit in the Git log even when `master` has not changed since the branch was created.

This approach suits the project because the two required features can be developed and verified independently, and because the refactoring and testing stages each change existing code. Keeping each stage on its own branch also makes the development history clear in the Git log.

## Branches

| Branch | Purpose | Merged into master when |
|---|---|---|
| `feature/find-vehicles` | Load `vehicles.csv` and find the vehicles that suit the user's journey requirements | The program runs without errors in Linux and returns the correct vehicles for sample inputs |
| `feature/calculate-estimate` | Calculate the booking estimate for a selected vehicle | The estimate matches hand-calculated totals for sample bookings, including discounts and the weekend surcharge |
| `main-func` | Add `main()` so the program runs the whole booking from start to finish | The program runs end to end in Linux, from the first prompt to the saved booking summary |
| `refactor/modularity` | Fix issues found in the modularity review | All functionality still works as before the refactoring |
| `test/black-box` | Design and implement the black-box tests (equivalence partitioning and boundary value analysis) | All tests have been run and their results recorded |
| `test/white-box` | Design and implement the white-box tests for at least two modules covering two control-structure types | All tests have been run and their results recorded |
| `fix/<short-description>` | One short-lived branch per bug, created when the bug is found | The bug is fixed and checked again by running the program, and a test that covers it passes once the tests exist |
| `refactor/<short-description>` | One short-lived branch per small code cleanup that does not change behaviour | The program behaves exactly as before: it runs in Linux and the affected tests or sample runs give the same results |

Documentation (plans, design notes and the report) will be committed directly to `master`, as it does not affect the running code.

## Commit conventions

- Commit messages use the imperative tone, with a short summary line, e.g. `Add discount calculation for customer categories`.
- Each commit contains one logical change, so the history shows how the work progressed step by step.
- A commit is made each time a module, test or document section is working or complete.