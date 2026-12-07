# DesertRide Transport Booking System

A Python console application that finds suitable vehicles for a journey, calculates a hire estimate and saves a booking summary.

## Built With

* Python 3 (standard library only)
* unittest

## Features

* Vehicle search by journey type, passenger count and requirements
* Fare estimate with customer discounts and weekend surcharge
* Booking summary saved to a text file
* Black-box and white-box test suites

## Version Control

This project was developed using a branching workflow:

* `feature/*` for new functionality
* `fix/*` for bug fixes
* `refactor/*` for modularity improvements
* `test/*` for black-box and white-box tests

Each branch was merged into `main` once its work was complete. The full plan is in [`documents/version_control_plan.md`](documents/version_control_plan.md).

## Run

```bash
cd code
python3 DesertRide.py
```

## Test

```bash
python3 -m unittest -v black_box_tests
python3 -m unittest -v white_box_tests
```

### Exploring the history

```bash
git log --oneline --graph --all   # commit history with branches and merges
git branch -a                     # list all branches
```

Branches were merged with `git merge --no-ff`, so every feature, fix, refactor and test branch shows up as a merge commit in the history.
