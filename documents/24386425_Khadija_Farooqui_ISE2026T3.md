# DesertRide Transport Booking System

**Unit:** ISAD1000, Introduction to Software Engineering, Trimester 3 2026 

**Assessment:** Introduction to Software Engineering Assignment

**Student name:** Khadija Farooqui

**Student ID:** 24386425

**Report filename:** 24386425_Khadija_Farooqui_ISE2026T3

<div style="page-break-after: always;"></div>

## Introduction

This report documents my work on the DesertRide Transport Booking System, a Python 3 console program that finds the vehicles suited to a journey, calculates a hire estimate and saves a booking summary. It reads the vehicle data from `vehicles.csv` and uses only the Python standard library.

I first divided the program into 17 modules, each with one clear responsibility, and described each one by its inputs, outputs, behaviour and error handling. I then reviewed every module against a modularity checklist. The review found repeated menu code and repeated number-entry code, which I replaced with two shared modules, `choose_from_menu` and `ask_number`. This gave the final program 19 modules.

I designed 77 black-box tests (B01 to B77) using equivalence partitioning for every testable module and boundary value analysis for passenger count and hire duration. I designed 9 white-box tests (W01 to W09) for `find_suitable_vehicles` and `ask_number`, based on their loops, `if` statements and `try/except` logic. Running the black-box tests exposed one failure, in `get_vehicle_choice` when the vehicle list is empty. I fixed it and ran the tests again, and all tests now pass.

I kept the work in one local Git repository, developed on separate branches and merged into `master`. The sections that follow cover the module design, the implementation and review, the test designs and results, the traceability matrix, the version control history and a discussion of what I learned.

## Production code design: module descriptions

This section gives the module descriptions as first designed, before the modularity review. The 17 modules are described one by one, followed by the input and output methods used across the program, how the modularity principles are applied and the assumptions made.

### Overview

The program has four stages.

1. It loads the vehicle data.
2. It collects and validates the user's inputs.
3. It finds, shows and lets the user choose a suitable vehicle, then calculates the estimate.
4. It makes a booking summary, prints it and saves it to a file.

Each stage is made of small modules so that each one can be tested on its own. The `main()` module runs the stages in order. The program has 17 modules in total.

### Module descriptions

#### Module 1: load_vehicles

| Item | Description |
|---|---|
| Module name | `load_vehicles(filename)` |
| Purpose | Reads vehicles.csv and turns each row into a vehicle record. |
| Imports / inputs | filename (string): location of vehicles.csv. |
| Exports / outputs | List of vehicle dictionaries. Each has id (string), name (string), passenger_capacity (integer), air_conditioned (Boolean), wheelchair_accessible (Boolean), luggage_space (Boolean) and hourly_rate (float). Returns an empty list if the file cannot be read. |
| Behavior | Opens the file with the csv module, skips the heading row, converts the capacity to an integer and the rate to a float, and converts the text "true" to True and anything else to False. |
| Dependencies | Reads the file vehicles.csv. Uses the csv module. |
| Exceptions / error handling | If the file is missing or cannot be read (OSError), returns an empty list so the program does not crash. Malformed rows are not checked as the rows in vehicles.csv are correct. |

#### Module 2: get_journey_type

| Item | Description |
|---|---|
| Module name | `get_journey_type()` |
| Purpose | Asks the user to choose a journey type from a numbered menu. |
| Imports / inputs | Keyboard input (the menu number). |
| Exports / outputs | Journey type name (string). Prints the menu and any error message to the console. |
| Behavior | Prints the four journey types numbered 1 to 4 and asks for a number. Accepts only the text 1, 2, 3 or 4. Returns the matching journey type name. |
| Dependencies | None. Uses the `input()` function. |
| Exceptions / error handling | Any other entry prints "Enter a valid journey type." and asks again. The program does not crash. Validation is done here, so no separate validation module is needed. |

#### Module 3: get_passenger_count

| Item | Description |
|---|---|
| Module name | `get_passenger_count()` |
| Purpose | Asks the user for the number of passengers. |
| Imports / inputs | Keyboard input (typed text). |
| Exports / outputs | Passenger count (integer from 1 to 12). Prints any error message to the console. |
| Behavior | Asks for a number and converts it with `int()`. Returns it if it is from 1 to 12 inclusive. |
| Dependencies | None. Uses the `input()` function. |
| Exceptions / error handling | Text that is not a whole number (ValueError) or a number outside 1 to 12 prints "Enter a valid passenger count." and asks again. The program does not crash. |

#### Module 4: ask_yes_no

| Item | Description |
|---|---|
| Module name | `ask_yes_no(question)` |
| Purpose | Asks a yes or no question and returns the answer as a Boolean. |
| Imports / inputs | question (string). Keyboard input (typed text). |
| Exports / outputs | True for yes, False for no (Boolean). |
| Behavior | Prints the question, strips spaces and lower-cases the answer. Returns True for "yes" and False for "no". |
| Dependencies | None. Uses the `input()` function. |
| Exceptions / error handling | Any other answer prints "Please enter yes or no." and asks again. |

#### Module 5: get_requirements

| Item | Description |
|---|---|
| Module name | `get_requirements()` |
| Purpose | Collects the journey type, passenger count and the three requirements. |
| Imports / inputs | Keyboard input, through the modules it calls. |
| Exports / outputs | List in this order: journey type (string), passenger count (integer), air conditioning required, wheelchair access required, luggage space required (Booleans). |
| Behavior | Calls `get_journey_type` and `get_passenger_count`, then calls `ask_yes_no` once for each of the three requirements. Returns the five values as a list. |
| Dependencies | `get_journey_type`, `get_passenger_count`, `ask_yes_no`. |
| Exceptions / error handling | None of its own. The modules it calls re-ask until each value is valid, so the returned values are always valid. |

#### Module 6: find_suitable_vehicles

| Item | Description |
|---|---|
| Module name | `find_suitable_vehicles(vehicles, passenger_count, air_conditioning_required, wheelchair_access_required, luggage_space_required)` |
| Purpose | Returns the vehicles that meet every requirement the user has set. |
| Imports / inputs | vehicles (list), passenger_count (integer), three requirement flags (Booleans). |
| Exports / outputs | List of vehicle records. The list is empty if no vehicle matches. |
| Behavior | Keeps a vehicle when its passenger_capacity is at least passenger_count. For each requirement set to True, keeps the vehicle only if it has that feature. A requirement set to False does not exclude any vehicle. |
| Dependencies | Vehicle records from `load_vehicles`. |
| Exceptions / error handling | An empty vehicles list returns an empty list. No exception is raised. |

#### Module 7: display_vehicles

| Item | Description |
|---|---|
| Module name | `display_vehicles(suitable_vehicles)` |
| Purpose | Shows the suitable vehicles on the console, or a clear message if there are none. |
| Imports / inputs | suitable_vehicles (list). |
| Exports / outputs | Lines printed to the console (console output). Returns nothing. |
| Behavior | If the list is empty, prints "No vehicle meets your requirements." Otherwise prints a heading and a column header, then one row per vehicle with a number starting at 1, its name, passenger capacity and hourly rate to two decimal places. |
| Dependencies | The output of `find_suitable_vehicles`. |
| Exceptions / error handling | An empty list is handled by the message. |

#### Module 8: get_vehicle_choice

| Item | Description |
|---|---|
| Module name | `get_vehicle_choice(suitable_vehicles)` |
| Purpose | Asks the user to choose one suitable vehicle by its number. |
| Imports / inputs | suitable_vehicles (list). Keyboard input (the chosen number). |
| Exports / outputs | The chosen vehicle record. |
| Behavior | Asks for a number and converts it with `int()`. Accepts a whole number from 1 to the length of the list and returns the matching vehicle. |
| Dependencies | The list from `find_suitable_vehicles`. Requires a list that is not empty. `main` checks this before calling. |
| Exceptions / error handling | Text that is not a whole number (ValueError), or a number out of range, prints "Enter a valid number" and asks again. The program does not crash. |

#### Module 9: get_duration

| Item | Description |
|---|---|
| Module name | `get_duration()` |
| Purpose | Asks the user for the hire duration in hours. |
| Imports / inputs | Keyboard input (typed text). |
| Exports / outputs | Duration (integer from 1 to 8). Prints any error message to the console. |
| Behavior | Asks for a number and converts it with `int()`. Returns it if it is from 1 to 8 inclusive. |
| Dependencies | None. Uses the `input()` function. |
| Exceptions / error handling | Text that is not a whole number (ValueError) or a number outside 1 to 8 prints "Enter a valid duration." and asks again. The program does not crash. |

#### Module 10: get_customer_category

| Item | Description |
|---|---|
| Module name | `get_customer_category()` |
| Purpose | Asks the user to choose a customer category from a numbered menu. |
| Imports / inputs | Keyboard input (the menu number). |
| Exports / outputs | Customer category name (string). Prints the menu and any error message to the console. |
| Behavior | Prints the four categories numbered 1 to 4 and asks for a number. Accepts only the text 1, 2, 3 or 4. Returns the matching category name. |
| Dependencies | None. Uses the `input()` function. |
| Exceptions / error handling | Any other entry prints "Enter a valid category." and asks again. The program does not crash. |

#### Module 11: get_service_fee

| Item | Description |
|---|---|
| Module name | `get_service_fee(journey_type)` |
| Purpose | Returns the fixed service fee for a journey type. |
| Imports / inputs | journey_type (string). |
| Exports / outputs | Service fee in dollars (float). |
| Behavior | Looks up the journey type in a fixed fee table and returns the matching service fee. |
| Dependencies | The fixed fee table inside this module. |
| Exceptions / error handling | An unknown journey type returns None. `main` only passes a journey type from the menu, so this should not happen. |

#### Module 12: get_discount

| Item | Description |
|---|---|
| Module name | `get_discount(customer_category)` |
| Purpose | Returns the discount percentage for a customer category. |
| Imports / inputs | customer_category (string). |
| Exports / outputs | Discount as a percentage (float). |
| Behavior | Looks up the customer category in a fixed discount table and returns the matching percentage. |
| Dependencies | The fixed discount table inside this module. |
| Exceptions / error handling | An unknown category returns None. `main` only passes a category from the menu, so this should not happen. |

#### Module 13: get_booking_details

| Item | Description |
|---|---|
| Module name | `get_booking_details()` |
| Purpose | Collects the hire duration, customer category and whether the journey is on a weekend. |
| Imports / inputs | Keyboard input, through the modules it calls. |
| Exports / outputs | Tuple: duration (integer), customer category (string), is_weekend (Boolean). |
| Behavior | Calls `get_duration` and `get_customer_category`, then calls `ask_yes_no` for the weekend question. Returns the three values as a tuple. |
| Dependencies | `get_duration`, `get_customer_category`, `ask_yes_no`. |
| Exceptions / error handling | None of its own. The modules it calls re-ask until each value is valid. |

#### Module 14: calculate_estimate

| Item | Description |
|---|---|
| Module name | `calculate_estimate(hourly_rate, duration, service_fee, discount_percent, is_weekend)` |
| Purpose | Calculates the total booking cost, applying each step in the required order. |
| Imports / inputs | hourly_rate (float), duration (integer), service_fee (float), discount_percent (float), is_weekend (Boolean). |
| Exports / outputs | Total cost in dollars (float), rounded to two decimal places. |
| Behavior | Multiplies the hourly rate by the duration, adds the service fee, reduces that subtotal by the discount percentage, then adds a 10 percent surcharge if the booking is on a weekend. Only the final total is rounded, to two decimal places. |
| Dependencies | Values passed in by `main`. |
| Exceptions / error handling | Assumes its inputs are valid, because the input modules check them first. |

#### Module 15: booking_summary

| Item | Description |
|---|---|
| Module name | `booking_summary(vehicle_name, journey_type, duration, customer_category, is_weekend, total)` |
| Purpose | Formats the booking details and total as text. |
| Imports / inputs | vehicle_name (string), journey_type (string), duration (integer), customer_category (string), is_weekend (Boolean), total (float). |
| Exports / outputs | Summary text (string), with one item per line. |
| Behavior | Builds a dashed line, a "Booking summary" heading and a second dashed line, then one line each for the vehicle, journey type, duration in hours, customer category, weekend Yes or No, and total fare with two decimal places. |
| Dependencies | Values passed in by `main`. |
| Exceptions / error handling | None needed, because the inputs are valid before this is called. |

#### Module 16: save_summary

| Item | Description |
|---|---|
| Module name | `save_summary(summary, filename)` |
| Purpose | Writes the booking summary to a text file. |
| Imports / inputs | summary (string), filename (string). |
| Exports / outputs | A file on disk (file output). Returns True if the file was written, or False if it was not. |
| Behavior | Opens the file for writing, writes the text, closes the file and returns True. If the file already exists, the old contents are replaced. |
| Dependencies | None beyond the file system. |
| Exceptions / error handling | If writing fails (OSError), returns False so `main` can show a message instead of crashing. |

#### Module 17: main

| Item | Description |
|---|---|
| Module name | `main()` |
| Purpose | Runs the whole program in order and handles the messages shown to the user. |
| Imports / inputs | Keyboard input and vehicles.csv are read through the modules it calls. |
| Exports / outputs | Messages on the console, and `booking_summary.txt` written through `save_summary`. |
| Behavior | 1. Finds its own folder and loads vehicles.csv from it, stopping with a message if the list is empty. 2. Gets the search requirements. 3. Finds and displays the suitable vehicles, and stops if there are none. 4. Gets the user's vehicle choice. 5. Gets the booking details. 6. Gets the service fee and discount, then calculates the total. 7. Builds the summary, prints it, saves it to `booking_summary.txt` in its own folder and reports whether saving worked. |
| Dependencies | Every module above. |
| Exceptions / error handling | Stops with a clear message at each failure point (no vehicle data, no suitable vehicle) and reports a failed save. It does not crash. Invalid keyboard entries are handled inside the input modules. |

### Input and output coverage

| Module | Input method | Output method | Data types |
|---|---|---|---|
| `load_vehicles` | File input (vehicles.csv), parameter | Return value | String, integer, float, Boolean, list |
| `get_journey_type` | Keyboard | Return value, console output | String |
| `get_passenger_count` | Keyboard | Return value, console output | Integer |
| `ask_yes_no` | Keyboard, parameter | Return value, console output | String, Boolean |
| `get_requirements` | Keyboard through called modules | Return value | List, string, integer, Boolean |
| `find_suitable_vehicles` | Parameter | Return value | List, integer, Boolean |
| `display_vehicles` | Parameter | Console output | List, string |
| `get_vehicle_choice` | Keyboard, parameter | Return value, console output | List, integer |
| `get_duration` | Keyboard | Return value, console output | Integer |
| `get_customer_category` | Keyboard | Return value, console output | String |
| `get_service_fee` | Parameter | Return value | String, float |
| `get_discount` | Parameter | Return value | String, float |
| `get_booking_details` | Keyboard through called modules | Return value | Tuple, integer, string, Boolean |
| `calculate_estimate` | Parameter | Return value | Float, integer, Boolean |
| `booking_summary` | Parameter | Return value | String, integer, float, Boolean |
| `save_summary` | Parameter | File output, return value | String, Boolean |
| `main` | Keyboard and file input through called modules | Console output, file output | All of the above |

### Modularity principles

- **Cohesion:** Each module has one job. `find_suitable_vehicles` only filters vehicles, and `display_vehicles` only prints the vehicles.
- **Coupling:** Modules communicate through parameters and return values, not global variables. `calculate_estimate` needs no knowledge of the CSV file or the keyboard.
- **Information hiding:** The fee and discount tables are inside `get_service_fee` and `get_discount`. Other modules call the function and never see the table, so the numbers can change without affecting them.
- **Reusability:** `find_suitable_vehicles` works on any list of vehicle records. `ask_yes_no` is used for four different questions. `calculate_estimate` does no input or output, so a different front end could reuse it unchanged.
- **Separation of input, processing and output:** Each input module asks for one value and checks it before returning, so an invalid value never leaves the module. Searching, calculating and formatting are in modules that do no input or output, and display and save modules only output. This keeps the calculation and formatting modules easy to test directly. The input modules are tested by replacing `input()` with fixed answers.

### Assumptions

- Menu choices (journey type and customer category) must be exactly 1, 2, 3 or 4.
- Yes or no answers are matched ignoring case and surrounding spaces.
- Numeric entries (passenger count, duration, vehicle number) must be whole numbers within their range. Anything else is asked for again.
- Invalid entries are asked for again at the keyboard, and the program does not stop.
- Discounts are stored as percentages.
- vehicles.csv is in the same folder as the program file.
- Malformed CSV rows are not checked. The rows in vehicles.csv are correct.
- The summary is saved as `booking_summary.txt` in the same folder as the program and overwritten on each run.
- Hourly rates and fees are in dollars.

## Production code implementation, review and refactoring

### Running the production code

The program is run from the `code` folder with Python 3. It needs no packages beyond the Python standard library.

```
cd code
python3 DesertRide.py
```

The sample run below repeats the booking in `documents/sample_run.txt` (Desert SUV, Airport Transfer, 7 passengers, 2 hours, Student, weekend) by feeding the keyboard answers in from `printf`:

```
printf '1\n7\nyes\nno\nyes\n1\n2\n1\nyes\n' | python3 DesertRide.py
```

![Sample run of DesertRide.p](images/sample_run1.png)
![Sample run of DesertRide.p](images/sample_run2.png)

*Figure 1: Sample run for a weekend Airport Transfer booking. The total of $170.53 is shown and the summary is saved to `booking_summary.txt`.*

### Modularity review checklist

Each module was reviewed with the following nine questions.

| Item | Checklist question | Related to |
|---|---|---|
| C1 | Does the module avoid global variables, using only parameters, local variables and return values? | Coupling |
| C2 | Does the module take no more than about six parameters? | Coupling |
| C3 | Is the module free of control flags, meaning parameters that switch it between different operations? | Coupling, cohesion |
| C4 | Does the module do one clear task? | Cohesion |
| C5 | Does the module avoid doing several unrelated tasks one after another? | Cohesion |
| C6 | Does the module work on one related set of data, not different data for different tasks? | Cohesion |
| C7 | Is the module's logic free of duplication with other modules? | Redundancy |
| C8 | Does the module hide its internal details (such as tables), so callers need to know only its interface? | Information hiding |
| C9 | Does the module's name match what it does? | Cohesion |

### Review results before refactoring

| Module | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | C9 |
|---|---|---|---|---|---|---|---|---|---|
| 1 `load_vehicles` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 2 `get_journey_type` | Yes | Yes | Yes | Yes | Yes | Yes | **No** | Yes | Yes |
| 3 `get_passenger_count` | Yes | Yes | Yes | Yes | Yes | Yes | **No** | Yes | Yes |
| 4 `ask_yes_no` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 5 `get_requirements` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 6 `find_suitable_vehicles` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 7 `display_vehicles` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 8 `get_vehicle_choice` | Yes | Yes | Yes | Yes | Yes | Yes | **No** | Yes | Yes |
| 9 `get_duration` | Yes | Yes | Yes | Yes | Yes | Yes | **No** | Yes | Yes |
| 10 `get_customer_category` | Yes | Yes | Yes | Yes | Yes | Yes | **No** | Yes | Yes |
| 11 `get_service_fee` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 12 `get_discount` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 13 `get_booking_details` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 14 `calculate_estimate` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 15 `booking_summary` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 16 `save_summary` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 17 `main` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

### Issues found

| Item | Checklist question | Modules | Description of the issue |
|---|---|---|---|
| 1 | C7 | `get_journey_type`, `get_customer_category` | Both modules do the same thing. Each prints a numbered menu, loops until the user enters 1 to 4 and returns the chosen name. Only the list of options and the prompt text differ. |
| 2 | C7 | `get_passenger_count`, `get_duration`, `get_vehicle_choice` | All three repeat the same loop. Each converts the input with `int()`, checks it is within a range, prints an error message and asks again if it is not. Only the prompt, the range and the message differ. |

### Refactoring

#### Issue 1: Duplicated menu code

The shared menu code was moved into one new module, `choose_from_menu(heading, options, prompt, error_msg)`. It prints the heading and the numbered options, asks for a number and asks again until the entry is one of the numbers shown. `get_journey_type` and `get_customer_category` now only hold their own list of options and call it.

The menu logic now exists in one place, so a change to how a menu works is made once and not twice. The two original modules each do one job, which is to supply their own options. A new menu in the future could reuse `choose_from_menu` without copying code.

#### Issue 2: Duplicated number-entry loop

The shared loop was moved into one new module, `ask_number(prompt, low, high, error_msg)`. It asks for a whole number, converts it with `int()`, and asks again until the number is from `low` to `high`. `get_passenger_count`, `get_duration` and `get_vehicle_choice` now call it with their own prompt, range and error message. `get_vehicle_choice` still returns the chosen vehicle record, taken from the list using the number returned.

The conversion, range check and repeat logic exists once, so a fix to it is made in one place. The three callers are now short and easy to read.

#### Effect on the program

The program was run again after each change, with valid and invalid entries. The calling modules take the same arguments and return the same values as before, so `main` did not need to change.

Five modules now depend on two helpers, which slightly increases coupling. This is acceptable because the repeated code did the same task each time. The program now has 19 modules.

### Review results after refactoring

| Module | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | C9 |
|---|---|---|---|---|---|---|---|---|---|
| 1 `load_vehicles` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 2 `choose_from_menu` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 3 `ask_number` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 4 `ask_yes_no` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 5 `get_journey_type` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 6 `get_passenger_count` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 7 `get_requirements` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 8 `find_suitable_vehicles` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 9 `display_vehicles` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 10 `get_vehicle_choice` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 11 `get_duration` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 12 `get_customer_category` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 13 `get_service_fee` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 14 `get_discount` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 15 `get_booking_details` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 16 `calculate_estimate` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 17 `booking_summary` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 18 `save_summary` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 19 `main` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

All 19 modules now answer Yes to every question on the checklist.

### Revised module descriptions

Seven descriptions changed because of the refactoring: the two new modules and the five modules that now call them. The other 12 modules are unchanged from the original descriptions, apart from their numbers in the list above.

#### Module 2: choose_from_menu (new)

| Item | Description |
|---|---|
| Module name | `choose_from_menu(heading, options, prompt, error_msg)` |
| Purpose | Shows a numbered menu and asks the user to choose one option. |
| Imports / inputs | heading (string), options (list of strings), prompt (string), error_msg (string). Keyboard input (the menu number). |
| Exports / outputs | The chosen option (string). Prints the heading, the numbered options and any error message to the console. |
| Behavior | Prints the heading and the options numbered from 1, then asks for a number. Accepts only the text of a number from 1 to the number of options. Returns the matching option. |
| Dependencies | None. Uses the `input()` function. |
| Exceptions / error handling | Any other entry prints the error message and asks again. The program does not crash. |

#### Module 3: ask_number (new)

| Item | Description |
|---|---|
| Module name | `ask_number(prompt, low, high, error_msg)` |
| Purpose | Asks the user for a whole number within a range. |
| Imports / inputs | prompt (string), low (integer), high (integer), error_msg (string). Keyboard input (typed text). |
| Exports / outputs | The number entered (integer from low to high). Prints any error message to the console. |
| Behavior | Asks for a number and converts it with `int()`. Returns it if it is from low to high inclusive. |
| Dependencies | None. Uses the `input()` function. |
| Exceptions / error handling | Text that is not a whole number (ValueError), or a number outside the range, prints the error message and asks again. The program does not crash. |

#### Module 5: get_journey_type (revised)

| Item | Description |
|---|---|
| Module name | `get_journey_type()` |
| Purpose | Asks the user to choose a journey type from a numbered menu. |
| Imports / inputs | Keyboard input (the menu number), through `choose_from_menu`. |
| Exports / outputs | Journey type name (string). Prints the menu and any error message to the console. |
| Behavior | Holds the four journey types (Airport Transfer, City Tour, Business Travel, Community Transport) and calls `choose_from_menu` to show them numbered 1 to 4 and ask for a number. Returns the matching journey type name. |
| Dependencies | `choose_from_menu`. |
| Exceptions / error handling | Any other entry prints "Enter a valid journey type." and asks again, handled by `choose_from_menu`. The program does not crash. Validation is done through `choose_from_menu`, so no separate validation module is needed. |

#### Module 6: get_passenger_count (revised)

| Item | Description |
|---|---|
| Module name | `get_passenger_count()` |
| Purpose | Asks the user for the number of passengers. |
| Imports / inputs | Keyboard input (typed text), through `ask_number`. |
| Exports / outputs | Passenger count (integer from 1 to 12). Prints any error message to the console. |
| Behavior | Calls `ask_number` with the range 1 to 12 and returns the number it gives back. |
| Dependencies | `ask_number`. |
| Exceptions / error handling | Text that is not a whole number (ValueError) or a number outside 1 to 12 prints "Enter a valid passenger count." and asks again, handled by `ask_number`. The program does not crash. |

#### Module 10: get_vehicle_choice (revised)

| Item | Description |
|---|---|
| Module name | `get_vehicle_choice(suitable_vehicles)` |
| Purpose | Asks the user to choose one suitable vehicle by its number. |
| Imports / inputs | suitable_vehicles (list). Keyboard input (the chosen number), through `ask_number`. |
| Exports / outputs | The chosen vehicle record. |
| Behavior | Calls `ask_number` with the range 1 to the length of the list and returns the vehicle at that number. |
| Dependencies | `ask_number`. The list from `find_suitable_vehicles`. Requires a list that is not empty. `main` checks this before calling. |
| Exceptions / error handling | Text that is not a whole number (ValueError), or a number out of range, prints "Enter a valid number" and asks again, handled by `ask_number`. The program does not crash. |

#### Module 11: get_duration (revised)

| Item | Description |
|---|---|
| Module name | `get_duration()` |
| Purpose | Asks the user for the hire duration in hours. |
| Imports / inputs | Keyboard input (typed text), through `ask_number`. |
| Exports / outputs | Duration (integer from 1 to 8). Prints any error message to the console. |
| Behavior | Calls `ask_number` with the range 1 to 8 and returns the number it gives back. |
| Dependencies | `ask_number`. |
| Exceptions / error handling | Text that is not a whole number (ValueError) or a number outside 1 to 8 prints "Enter a valid duration." and asks again, handled by `ask_number`. The program does not crash. |

#### Module 12: get_customer_category (revised)

| Item | Description |
|---|---|
| Module name | `get_customer_category()` |
| Purpose | Asks the user to choose a customer category from a numbered menu. |
| Imports / inputs | Keyboard input (the menu number), through `choose_from_menu`. |
| Exports / outputs | Customer category name (string). Prints the menu and any error message to the console. |
| Behavior | Holds the four customer categories (Student, Community Organisation, Curtin Staff, Visitor or Commercial) and calls `choose_from_menu` to show them numbered 1 to 4 and ask for a number. Returns the matching category name. |
| Dependencies | `choose_from_menu`. |
| Exceptions / error handling | Any other entry prints "Enter a valid category." and asks again, handled by `choose_from_menu`. The program does not crash. |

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