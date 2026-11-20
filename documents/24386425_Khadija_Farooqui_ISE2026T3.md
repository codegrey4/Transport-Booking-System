# DesertRide Transport Booking System

**Unit:** ISAD1000, Introduction to Software Engineering, Trimester 3 2026 

**Student name:** Khadija Farooqui

**Student ID:** 24386425

**Report filename:** 24386425_Khadija_Farooqui_ISE2026T3

<div style="page-break-after: always;"></div>

## Introduction

This report documents my work on the DesertRide Transport Booking System, a Python 3 console program that finds the vehicles suited to a journey, calculates a hire estimate and saves a booking summary. It reads the vehicle data from `vehicles.csv` and uses only the Python standard library.

I divided the program into 19 modules, each with one clear responsibility, and described each one by its inputs, outputs, behaviour and error handling. I then reviewed every module against a modularity checklist. The review found repeated menu code and repeated number-entry code, which I replaced with two shared modules, `choose_from_menu` and `ask_number`.

I designed 77 black-box tests (B01 to B77) using equivalence partitioning for every testable module and boundary value analysis for passenger count and hire duration. I designed 9 white-box tests (W01 to W09) for `find_suitable_vehicles` and `ask_number`, based on their loops, `if` statements and `try/except` logic. Running the black-box tests exposed one failure, in `get_vehicle_choice` when the vehicle list is empty. I fixed it and ran the tests again, and all tests now pass.

I kept the work in one local Git repository, developed on separate branches and merged into `master`. The sections that follow cover the module design, the implementation and review, the test designs and results, the traceability matrix, the version control history and a discussion of what I learned.

## Production code design: module descriptions

## Production code implementation, review and refactoring

## Black-box test design

## White-box test design

## Test implementation and execution

## Traceability matrix

| | | Design of Test Cases | | | | | Implementation and execution | | |
|---|---|---|---|---|---|---|---|---|---|
| **Module name** | **Test IDs** | **BB (EP)** | **BB (BVA)** | **WB** | **Data type(s)** | **Form of input / output** | **EP** | **BVA** | **White-box** |
| `load_vehicles` | B01–B03 | Done | Not applicable | Not done | String, integer, float, Boolean, list | Input: parameter, file input. Output: return value | Done | Not applicable | Not done |
| `choose_from_menu` | B04–B06 | Done | Not applicable | Not done | String, list | Input: parameter, keyboard. Output: return value, console | Done | Not applicable | Not done |
| `ask_number` | B07–B10, W07–W09 | Done | Not done | Done | Integer, string | Input: parameter, keyboard. Output: return value, console | Done | Not done | Done |
| `ask_yes_no` | B11–B14 | Done | Not applicable | Not done | String, Boolean | Input: parameter, keyboard. Output: return value, console | Done | Not applicable | Not done |
| `get_journey_type` | B15–B19 | Done | Not applicable | Not done | String | Input: keyboard. Output: return value, console | Done | Not applicable | Not done |
| `get_passenger_count` | B20–B27 | Done | Done | Not done | Integer | Input: keyboard. Output: return value, console | Done | Done | Not done |
| `get_requirements` | B28–B30 | Done | Not applicable | Not done | List, string, integer, Boolean | Input: keyboard. Output: return value | Done | Not applicable | Not done |
| `find_suitable_vehicles` | B31–B35, W01–W06 | Done | Not done | Done | List, integer, Boolean | Input: parameter. Output: return value | Done | Not done | Done |
| `display_vehicles` | B36–B37 | Done | Not applicable | Not done | List, string | Input: parameter. Output: console | Done | Not applicable | Not done |
| `get_vehicle_choice` | B38–B41 | Done | Not done | Not done | List, integer | Input: parameter, keyboard. Output: return value, console | Done | Not done | Not done |
| `get_duration` | B42–B49 | Done | Done | Not done | Integer | Input: keyboard. Output: return value, console | Done | Done | Not done |
| `get_customer_category` | B50–B54 | Done | Not applicable | Not done | String | Input: keyboard. Output: return value, console | Done | Not applicable | Not done |
| `get_service_fee` | B55–B59 | Done | Not applicable | Not done | String, float | Input: parameter. Output: return value | Done | Not applicable | Not done |
| `get_discount` | B60–B64 | Done | Not applicable | Not done | String, float | Input: parameter. Output: return value | Done | Not applicable | Not done |
| `get_booking_details` | B65–B66 | Done | Not applicable | Not done | Tuple, integer, string, Boolean | Input: keyboard. Output: return value | Done | Not applicable | Not done |
| `calculate_estimate` | B67–B70 | Done | Not applicable | Not done | Float, integer, Boolean | Input: parameter. Output: return value | Done | Not applicable | Not done |
| `booking_summary` | B71–B72 | Done | Not applicable | Not done | String, integer, float, Boolean | Input: parameter. Output: return value | Done | Not applicable | Not done |
| `save_summary` | B73–B75 | Done | Not applicable | Not done | String, Boolean | Input: parameter. Output: file output, return value | Done | Not applicable | Not done |
| `main` | B76–B77 | Done | Not applicable | Not done | String, integer, float, Boolean, list | Input: keyboard, file input. Output: console, file output | Done | Not applicable | Not done |

## Version control

## Discussion