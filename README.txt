## DesertRide Transport Booking System
ISAD1000 Introduction to Software Engineering, Trimester 3 2026
Student Name: Khadija Farooqui 
Student ID: 24386425


## ABOUT

DesertRide is a Python 3 console program. It finds the vehicles that suit a
journey, calculates a hire estimate and saves a booking summary.

Only the Python standard library is used (csv, os, io, sys, unittest), so
nothing needs to be installed.


## HOW TO RUN

Run every command from the code folder.
From inside the repository folder (Farooqui_Khadija24386425_ISErepo), type:

    cd code

Run the program:

    python3 DesertRide.py

Run the black-box tests (19 tests, all should pass):

    python3 -m unittest -v black_box_tests

Run the white-box tests (2 tests, all should pass):

    python3 -m unittest -v white_box_tests

The program saves the booking to booking_summary.txt in the code folder and
replaces it on each run. The tests delete that file when they run.

To repeat the sample run in documents/sample_run.txt (Desert SUV, Airport
Transfer, 7 passengers, 2 hours, Student, weekend):

    printf '1\n7\nyes\nno\nyes\n1\n2\n1\nyes\n' | python3 DesertRide.py


## FILES

Farooqui_Khadija24386425_ISErepo/        the complete Git repository
  .git/                                  full commit history (hidden folder)
  README.txt                             this file

  code/
    DesertRide.py                        the main program
    vehicles.csv                         the five required vehicles
    black_box_tests.py                   black-box tests B01 to B77
    white_box_tests.py                   white-box tests W01 to W09

  documents/
    version_control_plan.md              branches, their purpose and merge conditions
    module_design.md                     module descriptions
    modularity_review.md                 modularity checklist and review
    black_box_test_design.md             black-box test design (B01 to B77)
    white_box_test_design.md             white-box test design (W01 to W09)
    black_box_results_before.txt         black-box test run before the fix
    black_box_results_after.txt          black-box test run after the fix
    white_box_results.txt                white-box test run
    sample_run.txt                       sample program output
    images/                                screenshots used in the report
    24386425_Khadija_Farooqui_ISE2026T3.md    report source
    24386425_Khadija_Farooqui_ISE2026T3.pdf   final report
