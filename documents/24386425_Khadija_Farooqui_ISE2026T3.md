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

![Sample run of DesertRide.py](images/sample_run1.png)
![Sample run of DesertRide.py](images/sample_run2.png)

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

Black-box tests are designed from the final module descriptions, after refactoring. Equivalence partitioning (EP) is used for every testable module. Boundary value analysis (BVA) is used for `get_passenger_count` and `get_duration`, the two modules with a fixed numeric range, with tests on each boundary and one value either side of it. Every test has a unique ID (B01 to B77) and shows its technique, input data, reason for selection, expected result and assumptions. The tests cover integer, string and Boolean data, input by parameter, keyboard and file, and output by return value, console and file.

### Module 1: load_vehicles

Partitions:
1. A file with the heading row and vehicle rows
2. A file with the heading row only, and no vehicle rows
3. A file that cannot be read (missing)

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B01 | Valid vehicles file | EP | filename = path to the real `vehicles.csv` (file input) | The five required records must be supported, so the real data is used. | List of 5 dictionaries in file order. First: `{'id': 'D01', 'name': 'Creek Compact', 'passenger_capacity': 4, 'air_conditioned': True, 'wheelchair_accessible': False, 'luggage_space': True, 'hourly_rate': 45.0}`. Last: `{'id': 'D05', 'name': 'Community Shuttle', 'passenger_capacity': 12, 'air_conditioned': False, 'wheelchair_accessible': True, 'luggage_space': False, 'hourly_rate': 110.0}`. | `vehicles.csv` holds the five required rows. |
| B02 | Heading row only | EP | filename = temporary file containing only the heading row (file input written by the test) | The heading row must be skipped, so with no vehicle rows nothing is returned. | Empty list `[]` | The test writes the temporary file first and deletes it afterwards. |
| B03 | Missing file | EP | `filename = "no_such_file.csv"` (the file does not exist) | An unreadable file returns an empty list and does not crash. | Empty list `[]`, with no exception raised | The file name does not exist in the test folder. |

### Module 2: choose_from_menu

Test menu used in every test: `heading = "Colours"`, `options = ["Red", "Green", "Blue"]`, `prompt = "Choose: "`, `error_msg = "Invalid choice."`

Partitions:
1. Entry is a menu number from 1 to the number of options
2. Entry is a number outside that range
3. Entry is not a number

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B04 | Valid menu number | EP | Test menu; keyboard input `"2"` | A number in range selects that option. | Returns `"Green"`. Console output shows the heading "Colours" and the three options numbered 1 to 3. | Keyboard input is simulated and console output is captured. Each option is shown as its number, a dot and the option text, for example "1. Red". |
| B05 | Number out of range | EP | Test menu; keyboard input `"4\n2"` | A number above the last option must be rejected and asked for again. | "Invalid choice." is printed once, then returns `"Green"`. | The second entry `"2"` lets the loop end. |
| B06 | Not a number | EP | Test menu; keyboard input `"abc\n2"` | Text must be rejected and asked for again. | "Invalid choice." is printed once, then returns `"Green"`. | The second entry `"2"` lets the loop end. |

### Module 3: ask_number

Test settings used in every test: `prompt = "Enter: "`, `low = 5`, `high = 15`, `error_msg = "Invalid number."`

Partitions:
1. Whole number from low to high
2. Whole number below low
3. Whole number above high
4. Not a whole number (decimals or text such as "abc")

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B07 | Number in range | EP | Test settings; keyboard input `"10"` | A number inside the range is accepted. | Returns `10` (integer). | Keyboard input is simulated and console output is captured. |
| B08 | Number below range | EP | Test settings; keyboard input `"2\n10"` | A number below low must be rejected and asked for again. | "Invalid number." is printed once, then returns `10`. | The second entry `"10"` lets the loop end. |
| B09 | Number above range | EP | Test settings; keyboard input `"20\n10"` | A number above high must be rejected and asked for again. | "Invalid number." is printed once, then returns `10`. | The second entry `"10"` lets the loop end. |
| B10 | Not a number | EP | Test settings; keyboard input `"abc\n10"` | Text cannot be converted to an integer and must be rejected. | "Invalid number." is printed once, then returns `10`. | The second entry `"10"` lets the loop end. |

### Module 4: ask_yes_no

Question used in every test: `"Ok? "`

Partitions:
1. Answer "yes"
2. Answer "no"
3. "Yes" typed with capitals or extra spaces
4. Any other answer

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B11 | Valid - yes | EP | Keyboard input `"yes"` | A yes answer returns True. | Returns `True`. | Keyboard input is simulated and console output is captured. |
| B12 | Valid - no | EP | Keyboard input `"no"` | A no answer returns False. | Returns `False`. | Same as B11. |
| B13 | Yes with capitals and spaces | EP | Keyboard input `"  YES "` | Spaces are stripped and case is ignored. | Returns `True`. | Answers are matched ignoring case and surrounding spaces. |
| B14 | Other answer | EP | Keyboard input `"maybe\nno"` | An answer that is not yes or no must be rejected and asked for again. | "Please enter yes or no." is printed once, then returns `False`. | The second entry `"no"` lets the loop end. |

### Module 5: get_journey_type

Partitions (each menu number gives a different journey type, so each is its own category):
1. Entry 1 (Airport Transfer)
2. Entry 2 (City Tour)
3. Entry 3 (Business Travel)
4. Entry 4 (Community Transport)
5. Any other entry

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B15 | Airport Transfer | EP | Keyboard input `"1"` | Menu number 1 maps to its own journey type. | Returns `"Airport Transfer"`. | Keyboard input is simulated and console output is captured. |
| B16 | City Tour | EP | Keyboard input `"2"` | Menu number 2 maps to its own journey type. | Returns `"City Tour"`. | Same as B15. |
| B17 | Business Travel | EP | Keyboard input `"3"` | Menu number 3 maps to its own journey type. | Returns `"Business Travel"`. | Same as B15. |
| B18 | Community Transport | EP | Keyboard input `"4"` | Menu number 4 maps to its own journey type. | Returns `"Community Transport"`. | Same as B15. |
| B19 | Invalid journey entry | EP | Keyboard input `"5\n1"` | An entry outside the menu must be rejected and asked for again. | "Enter a valid journey type." is printed once, then returns `"Airport Transfer"`. | The second entry `"1"` lets the loop end. |

### Module 6: get_passenger_count

Partitions:
1. Whole number below 1
2. Whole number from 1 to 12
3. Whole number above 12
4. Not a whole number (decimals or text such as "abc")

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B20 | Valid count | EP | Keyboard input `"6"` | A value from the middle of the valid range. | Returns `6` (integer). | Keyboard input is simulated and console output is captured. |
| B21 | Not a number | EP | Keyboard input `"abc\n6"` | Text cannot be converted to an integer and must be rejected. | "Enter a valid passenger count." is printed once, then returns `6`. | The second entry `"6"` lets the loop end. |
| B22 | Just below lowest count | BVA | Keyboard input `"0\n6"` | Boundary: one below the lowest valid count (1). | "Enter a valid passenger count." is printed once, then returns `6`. | The second entry `"6"` lets the loop end. |
| B23 | Lowest valid count | BVA | Keyboard input `"1"` | Boundary: the lowest valid count. | Returns `1`. | Same as B20. |
| B24 | Just above lowest count | BVA | Keyboard input `"2"` | One step inside the lower boundary. | Returns `2`. | Same as B20. |
| B25 | Just below highest count | BVA | Keyboard input `"11"` | One step inside the upper boundary. | Returns `11`. | Same as B20. |
| B26 | Highest valid count | BVA | Keyboard input `"12"` | Boundary: the highest valid count (12). | Returns `12`. | Same as B20. |
| B27 | Just above highest count | BVA | Keyboard input `"13\n6"` | Boundary: one above the highest valid count. | "Enter a valid passenger count." is printed once, then returns `6`. | The second entry `"6"` lets the loop end. |

### Module 7: get_requirements

The keyboard questions are asked in this order: journey type, passenger count, air conditioning, wheelchair access, luggage space. The journey type and passenger count are valid in every test (they are tested in modules 5 and 6).

Partitions (answers to the three requirement questions):
1. All three answered "yes"
2. All three answered "no"
3. A mix of "yes" and "no"

Invalid entries are handled and tested in the modules this module calls (see Modules 4, 5 and 6), so no separate invalid-entry partition is used here.

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B28 | All requirements yes | EP | Keyboard input `"1\n4\nyes\nyes\nyes"` | Every requirement is wanted. | Returns `['Airport Transfer', 4, True, True, True]`. | Keyboard input is simulated and console output is captured. |
| B29 | All requirements no | EP | Keyboard input `"2\n12\nno\nno\nno"` | No requirement is wanted. | Returns `['City Tour', 12, False, False, False]`. | Same as B28. |
| B30 | Mixed requirements | EP | Keyboard input `"3\n7\nyes\nno\nyes"` | Different answers show that each one lands in its own position in the list. | Returns `['Business Travel', 7, True, False, True]`. | Same as B28. |

### Module 8: find_suitable_vehicles

Vehicle data used in every test unless stated: the five required vehicles D01 to D05 (parameter, the same data as `vehicles.csv`).

Partitions:
1. No feature required (only the passenger count)
2. One feature required
3. Several features required
4. No vehicle matches
5. Empty vehicle list

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B31 | Passenger count only | EP | Required vehicles; `passenger_count = 6`; `air_conditioning_required = False`; `wheelchair_access_required = False`; `luggage_space_required = False` | A requirement set to False must not exclude any vehicle, so only the capacity filters. | List of 3 vehicle records in file order: D03 (Desert SUV), D04 (Palm People Mover), D05 (Community Shuttle). | A vehicle is suitable when its capacity is at least the passenger count. |
| B32 | One feature required | EP | Required vehicles; `passenger_count = 1`; `wheelchair_access_required = True`; the other two False | Only vehicles with the required feature stay. | List of 3 vehicle records: D02 (Marina Sedan), D04 (Palm People Mover), D05 (Community Shuttle). | Same as B31. |
| B33 | Several features required | EP | Required vehicles; `passenger_count = 6`; `air_conditioning_required = True`; `wheelchair_access_required = True`; `luggage_space_required = True` | Every required feature must be met together with the capacity. | List of 1 vehicle record: D04 (Palm People Mover). | Same as B31. |
| B34 | No vehicle matches | EP | Required vehicles; `passenger_count = 12`; `air_conditioning_required = True`; the other two False | D05 has room for 12 but no air conditioning, so nothing is left. | Empty list `[]` | Same as B31. |
| B35 | Empty vehicle list | EP | `vehicles = []`; `passenger_count = 1`; all three requirements False | Corner case: there is no vehicle data. | Empty list `[]`, with no exception raised | An empty vehicles list is a valid input and no exception is raised. |

### Module 9: display_vehicles

Partitions:
1. A list with vehicles
2. An empty list

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B36 | List of vehicles | EP | suitable_vehicles = records for D01 (Creek Compact) and D03 (Desert SUV) | Each vehicle gets a numbered row with its details. | Console output has a heading, then two rows: 1, Creek Compact, 4, 45.00 and 2, Desert SUV, 7, 85.00. Returns nothing. | Console output is captured. Only the values in each row are checked, not the exact column spacing. |
| B37 | Empty list | EP | suitable_vehicles = `[]` | A clear message is needed when no vehicle is suitable. | Console output is "No vehicle meets your requirements." Returns nothing. | Console output is captured. |

### Module 10: get_vehicle_choice

Test list used in every test: records for D01 (Creek Compact), D03 (Desert SUV) and D04 (Palm People Mover), in that order.

Partitions:
1. Number from 1 to the length of the list
2. Number outside that range
3. Not a whole number (decimals or text such as "abc")
4. Empty list

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B38 | Valid vehicle number | EP | Test list; keyboard input `"2"` | A number in range selects that vehicle. | Returns the second vehicle: `{'id': 'D03', 'name': 'Desert SUV', 'passenger_capacity': 7, 'air_conditioned': True, 'wheelchair_accessible': False, 'luggage_space': True, 'hourly_rate': 85.0}` | Keyboard input is simulated and console output is captured. |
| B39 | Number out of range | EP | Test list; keyboard input `"4\n2"` | A number above the list length must be rejected and asked for again. | "Enter a valid number" is printed once, then returns the D03 dictionary from B38. | The second entry `"2"` lets the loop end. |
| B40 | Not a number | EP | Test list; keyboard input `"abc\n2"` | Text must be rejected and asked for again. | "Enter a valid number" is printed once, then returns the D03 dictionary from B38. | The second entry `"2"` lets the loop end. |
| B41 | Empty list | EP | `suitable_vehicles = []`; keyboard input `"1"` | Corner case: there is no vehicle to choose. | Returns `None` without asking again. | An empty list returns `None`. The extra entry `"1"` stops a faulty version from waiting at the keyboard. |

### Module 11: get_duration

Partitions:
1. Whole number below 1
2. Whole number from 1 to 8
3. Whole number above 8
4. Not a whole number (decimals or text such as "abc")

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B42 | Valid duration | EP | Keyboard input `"4"` | A value from the middle of the valid range. | Returns `4` (integer). | Keyboard input is simulated and console output is captured. |
| B43 | Not a number | EP | Keyboard input `"abc\n4"` | Text cannot be converted to an integer and must be rejected. | "Enter a valid duration." is printed once, then returns `4`. | The second entry `"4"` lets the loop end. |
| B44 | Just below lowest duration | BVA | Keyboard input `"0\n4"` | Boundary: one below the lowest valid duration (1). | "Enter a valid duration." is printed once, then returns `4`. | The second entry `"4"` lets the loop end. |
| B45 | Lowest valid duration | BVA | Keyboard input `"1"` | Boundary: the lowest valid duration. | Returns `1`. | Same as B42. |
| B46 | Just above lowest duration | BVA | Keyboard input `"2"` | One step inside the lower boundary. | Returns `2`. | Same as B42. |
| B47 | Just below highest duration | BVA | Keyboard input `"7"` | One step inside the upper boundary. | Returns `7`. | Same as B42. |
| B48 | Highest valid duration | BVA | Keyboard input `"8"` | Boundary: the highest valid duration (8). | Returns `8`. | Same as B42. |
| B49 | Just above highest duration | BVA | Keyboard input `"9\n4"` | Boundary: one above the highest valid duration. | "Enter a valid duration." is printed once, then returns `4`. | The second entry `"4"` lets the loop end. |

### Module 12: get_customer_category

Partitions (each menu number gives a different category, so each is its own category):
1. Entry 1 (Student)
2. Entry 2 (Community Organisation)
3. Entry 3 (Curtin Staff)
4. Entry 4 (Visitor or Commercial)
5. Any other entry

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B50 | Student | EP | Keyboard input `"1"` | Menu number 1 maps to its own category. | Returns `"Student"`. | Keyboard input is simulated and console output is captured. |
| B51 | Community Organisation | EP | Keyboard input `"2"` | Menu number 2 maps to its own category. | Returns `"Community Organisation"`. | Same as B50. |
| B52 | Curtin Staff | EP | Keyboard input `"3"` | Menu number 3 maps to its own category. | Returns `"Curtin Staff"`. | Same as B50. |
| B53 | Visitor or Commercial | EP | Keyboard input `"4"` | Menu number 4 maps to its own category. | Returns `"Visitor or Commercial"`. | Same as B50. |
| B54 | Invalid category entry | EP | Keyboard input `"5\n1"` | An entry outside the menu must be rejected and asked for again. | "Enter a valid category." is printed once, then returns `"Student"`. | The second entry `"1"` lets the loop end. |

### Module 13: get_service_fee

Partitions (each journey type has its own fee, so each is its own category):
1. Airport Transfer
2. City Tour
3. Business Travel
4. Community Transport
5. Any other journey type

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B55 | Airport Transfer fee | EP | `journey_type = "Airport Transfer"` (parameter) | Each journey type maps to its own fee. | Returns `25.0` | Fees are in dollars and are compared as floats. |
| B56 | City Tour fee | EP | `journey_type = "City Tour"` | Each journey type maps to its own fee. | Returns `40.0` | Same as B55. |
| B57 | Business Travel fee | EP | `journey_type = "Business Travel"` | Each journey type maps to its own fee. | Returns `15.0` | Same as B55. |
| B58 | Community Transport fee | EP | `journey_type = "Community Transport"` | Each journey type maps to its own fee. | Returns `30.0` | Same as B55. |
| B59 | Unknown journey type | EP | `journey_type = "Helicopter Tour"` | Error case: an unknown journey type returns None. | Returns `None` | The program only passes menu values, so this is checked on the module alone. |

### Module 14: get_discount

Partitions (each customer category has its own discount, so each is its own category):
1. Student
2. Community Organisation
3. Curtin Staff
4. Visitor or Commercial
5. Any other category

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B60 | Student discount | EP | `customer_category = "Student"` (parameter) | Each category maps to its own discount. | Returns `20.5` | Discounts are percentages and are compared as floats. |
| B61 | Community Organisation discount | EP | `customer_category = "Community Organisation"` | Each category maps to its own discount. | Returns `10.5` | Same as B60. |
| B62 | Curtin Staff discount | EP | `customer_category = "Curtin Staff"` | Each category maps to its own discount. | Returns `5.0` | Same as B60. |
| B63 | Visitor or Commercial discount | EP | `customer_category = "Visitor or Commercial"` | Each category maps to its own discount. | Returns `0.0` | Same as B60. |
| B64 | Unknown category | EP | `customer_category = "Alumni"` | Error case: an unknown category returns None. | Returns `None` | The program only passes menu values, so this is checked on the module alone. |

### Module 15: get_booking_details

The keyboard questions are asked in this order: duration, customer category, weekend.

Partitions (answer to the weekend question):
1. Weekend booking
2. Not a weekend booking

Invalid entries are handled and tested in the modules this module calls (see Modules 4, 11 and 12), so no separate invalid-entry partition is used here.

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B65 | Weekend booking | EP | Keyboard input `"3\n1\nyes"` | A yes answer gives True in the third position. | Returns `(3, 'Student', True)` | Keyboard input is simulated and console output is captured. |
| B66 | Weekday booking | EP | Keyboard input `"8\n4\nno"` | A no answer gives False in the third position, with a different duration and category. | Returns `(8, 'Visitor or Commercial', False)` | Same as B65. |

### Module 16: calculate_estimate

Partitions:
1. Weekday booking with a discount
2. Weekend booking with a discount
3. Weekday booking with no discount
4. Weekend booking with no discount

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B67 | Weekday with discount | EP | `hourly_rate = 45.0`; `duration = 3`; `service_fee = 15.0`; `discount_percent = 5.0`; `is_weekend = False` | The discount applies and there is no surcharge. | Returns `142.5` (45.0 x 3 = 135.0, plus 15.0 = 150.0, less 5% = 142.5) | Float results are compared with a small tolerance. Only the final total is rounded. |
| B68 | Weekend with discount (Desert SUV example) | EP | `hourly_rate = 85.0`; `duration = 2`; `service_fee = 25.0`; `discount_percent = 20.5`; `is_weekend = True` | The discount and the weekend surcharge both apply, in the required order (discount first, then the surcharge). | Returns `170.53` (85.0 x 2 = 170.0, plus 25.0 = 195.0, less 20.5% = 155.025, plus 10% = 170.5275, rounded to 170.53) | The result is not exactly on a rounding tie (it is 170.5275), so floating point storage does not change the rounded value. |
| B69 | Weekday with no discount | EP | `hourly_rate = 70.0`; `duration = 4`; `service_fee = 40.0`; `discount_percent = 0.0`; `is_weekend = False` | Neither the discount nor the surcharge changes the subtotal. | Returns `320.0` (70.0 x 4 = 280.0, plus 40.0 = 320.0) | Same as B67. |
| B70 | Weekend with no discount | EP | `hourly_rate = 110.0`; `duration = 1`; `service_fee = 30.0`; `discount_percent = 0.0`; `is_weekend = True` | Only the weekend surcharge applies. | Returns `154.0` (110.0 x 1 = 110.0, plus 30.0 = 140.0, plus 10% = 154.0) | Same as B67. |

### Module 17: booking_summary

Partitions:
1. Weekend booking (the weekend line shows Yes)
2. Weekday booking (the weekend line shows No)

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B71 | Summary for a weekend booking | EP | `vehicle_name = "Desert SUV"`; `journey_type = "Airport Transfer"`; `duration = 2`; `customer_category = "Student"`; `is_weekend = True`; `total = 170.53` (parameters) | A weekend booking must show Yes on the weekend line. | Returns the text `"----------------------------\nBooking summary\n----------------------------\nVehicle: Desert SUV\nJourney Type: Airport Transfer\nDuration: 2 hours\nCustomer Category: Student\nWeekend Booking: Yes\nTotal fare: $170.53\n"` | The whole text is compared, including the dashed lines. |
| B72 | Summary for a weekday booking | EP | `vehicle_name = "Creek Compact"`; `journey_type = "Business Travel"`; `duration = 3`; `customer_category = "Curtin Staff"`; `is_weekend = False`; `total = 142.5` (parameters) | A weekday booking must show No on the weekend line. A total with one decimal place must be shown with two. | Returns the text `"----------------------------\nBooking summary\n----------------------------\nVehicle: Creek Compact\nJourney Type: Business Travel\nDuration: 3 hours\nCustomer Category: Curtin Staff\nWeekend Booking: No\nTotal fare: $142.50\n"` | Same as B71. |

### Module 18: save_summary

Partitions:
1. A file that does not exist yet
2. A file that already exists
3. A path that cannot be written

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B73 | Write a new file | EP | `summary = "Booking summary\nTotal fare: $50.00\n"`; filename = a temporary file path that does not exist (file output) | The summary is written to a new file. | Returns `True`. The file contains exactly the summary text. | The test reads the file back afterwards and deletes it. |
| B74 | Overwrite an existing file | EP | `summary = "Booking summary\nTotal fare: $50.00\n"`; filename = a temporary file already containing `"old text"` | The old contents are replaced. | Returns `True`. The file contains only the new summary text. | The test writes the old file first, reads the result afterwards and deletes it. |
| B75 | Path that cannot be written | EP | `summary = "Booking summary\n"`; `filename = "no_such_folder/summary.txt"` (the folder does not exist) | Error case: a failed write must return False and not crash. | Returns `False`, with no exception raised. No file is created. | The folder name does not exist in the test folder. |

### Module 19: main

`main` is tested end to end with a small number of tests. It reads `vehicles.csv` and writes `booking_summary.txt` in its own folder, so each test removes `booking_summary.txt` before it runs and again afterwards. The case where `vehicles.csv` cannot be loaded is not repeated here, because it would need the file removed from the program folder. The missing file behaviour is covered by B03.

Partitions:
1. Every entry is valid and a suitable vehicle exists
2. No vehicle meets the requirements

| Test ID | Test name | Technique | Input data | Reason for selection | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| B76 | Complete booking | EP | Keyboard input `"1\n7\nyes\nno\nyes\n1\n2\n1\nyes"` (journey Airport Transfer; 7 passengers; air conditioning yes, wheelchair no, luggage yes; vehicle number 1; 2 hours; Student; weekend yes) and the real `vehicles.csv` | The full path from the first question to the saved summary, using the Desert SUV worked example. | Console output lists Desert SUV and Palm People Mover, then shows the booking summary for Desert SUV, Airport Transfer, 2 hours, Student, weekend Yes and Total fare $170.53, then a message that the summary was saved. `booking_summary.txt` contains the same summary text. | Keyboard input is simulated and console output is captured. Any message saying the summary was saved is accepted, and its exact wording is not checked. |
| B77 | No suitable vehicle | EP | Keyboard input `"1\n12\nyes\nno\nno"` (journey Airport Transfer; 12 passengers; air conditioning yes; wheelchair no; luggage no) and the real `vehicles.csv` | The only vehicle with room for 12 has no air conditioning, so the program must stop with a message. | Console output is "No vehicle meets your requirements." The program stops without asking for a vehicle. `booking_summary.txt` is not created. | Same as B76. |

## White-box test design

White-box tests are designed from the implemented code of two modules, `find_suitable_vehicles` and `ask_number`. Together they cover four control structures: a `for` loop, `if` statements, a `while` loop and `try/except` exception handling. Every test has a unique ID and names the path it targets.

### Selected modules

I chose `find_suitable_vehicles` (Module 8) and `ask_number` (Module 3) for white-box testing. Both make a lot of decisions inside the code, so testing the paths through it can catch things that testing inputs and outputs alone would miss. For each test I picked input that forces the code down one particular path.

- **Module 8: `find_suitable_vehicles`** goes through every vehicle and has four `if` statements. Each one skips a vehicle for a different reason (too few seats, no air conditioning, no wheelchair access, no luggage space). Every reason is its own path, so each needs its own test.

- **Module 3: `ask_number`** keeps asking until it gets a valid number. An entry can be accepted, fail in `int()` because it is not a whole number, or convert fine but fall outside the range. These are three different paths, so each needs its own test.

#### Module 8: find_suitable_vehicles

Paths (the `for` loop and the four `if` statements):
1. The `for` loop never runs.
2. First `if` true: the vehicle's capacity is below the passenger count, so `continue`.
3. Second `if` true: air conditioning is required and the vehicle has none, so `continue`.
4. Third `if` true: wheelchair access is required and the vehicle has none, so `continue`.
5. Fourth `if` true: luggage space is required and the vehicle has none, so `continue`.
6. No `if` is true, so the vehicle is added to the result.

Vehicle data used: records D01, D02 and D05 from the five required vehicles (parameter, the same data as `vehicles.csv`). Each test passes a list holding only the vehicle named in its row, so only one path runs at a time.

| Test ID | Test name | Control structure | Path targeted | Input data | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| W01 | Empty vehicle list | for loop | Path 1: the loop body never runs. | `vehicles = []`; `passenger_count = 1`; all three requirements False | Empty list `[]` | An empty list is the only way to skip the loop. |
| W02 | Capacity too small | if | Path 2: the first `if` is true. | Only D01 (Creek Compact, capacity 4); `passenger_count = 5`; all three requirements False | Empty list `[]` | No feature is required, so capacity is the only reason D01 is dropped. |
| W03 | Air conditioning missing | if | Path 3: the second `if` is true. | Only D05 (Community Shuttle, no air conditioning, capacity 12); `passenger_count = 1`; `air_conditioning_required = True`; the other two False | Empty list `[]` | D05 has enough capacity, so it gets past the first `if`. |
| W04 | Wheelchair access missing | if | Path 4: the third `if` is true. | Only D01 (Creek Compact, not wheelchair accessible); `passenger_count = 1`; `wheelchair_access_required = True`; the other two False | Empty list `[]` | D01 gets past the first two `if` statements because air conditioning is not required. |
| W05 | Luggage space missing | if | Path 5: the fourth `if` is true. | Only D05 (Community Shuttle, no luggage space); `passenger_count = 1`; `luggage_space_required = True`; the other two False | Empty list `[]` | D05 gets past the first three `if` statements. |
| W06 | Vehicle passes every check | if | Path 6: no `if` is true and the vehicle is added. | Only D02 (Marina Sedan, capacity 5); `passenger_count = 5`; all three requirements True | List of 1 vehicle record: D02 (Marina Sedan). | The passenger count equals the capacity, so the first `if` must let an exact match through. |

#### Module 3: ask_number

Paths (the `while True` loop, the `try/except` and the range `if`):
1. `int()` succeeds and the range `if` is true, so the number is returned.
2. `int()` raises ValueError, so the `except` branch prints the error message and `continue` returns to the top of the loop.
3. `int()` succeeds but the range `if` is false, so the error message is printed after the `if` and the loop repeats.

`while True` has no condition that can fail, so the loop cannot be skipped. Its only exit is the `return` in path 1.

Test settings used in every test: `prompt = "Enter: "`, `low = 5`, `high = 15`, `error_msg = "Invalid number."`

| Test ID | Test name | Control structure | Path targeted | Input data | Expected result | Assumptions |
|---|---|---|---|---|---|---|
| W07 | Number accepted first time | while loop, if | Path 1: `int()` succeeds and the range `if` is true. | Test settings; keyboard input `"10"` | Returns `10` (integer). "Invalid number." is not printed, and the prompt is shown once. | Keyboard input is simulated and console output is captured. |
| W08 | Decimal rejected by int() | try/except | Path 2: `int()` raises ValueError and the `except` branch runs. | Test settings; keyboard input `"3.5\n10"` | "Invalid number." is printed once and the prompt is shown twice, then returns `10`. | `int('3.5')` raises ValueError because `3.5` is not a whole number. The second entry `"10"` lets the loop end. |
| W09 | Number out of range after conversion | while loop, if | Path 3: `int()` succeeds and the range `if` is false. | Test settings; keyboard input `"20\n10"` | "Invalid number." is printed once and the prompt is shown twice, then returns `10`. | The error message comes from the line after the `if`, not from the `except` branch. The second entry `"10"` lets the loop end. |

## Test implementation and execution

### Running the tests

The tests are written in Python with the `unittest` module and run from the `code` folder. Each test ID in the designs is checked by assertions labelled with that ID, so a failure names the test.

```
cd code
python3 -m unittest -v black_box_tests
python3 -m unittest -v white_box_tests
```

The black-box tests call each module directly. Keyboard input is simulated with `io.StringIO` and console output is captured, so no typing is needed. The tests remove `booking_summary.txt` and any temporary files they create.

### Test designs, implemented tests and outcomes

Each test method in the test files covers the tests for one module. The first run was made before the fix described below and is shown in Figure 2. The final run is shown in Figures 3 and 4. The saved output of each run is in the `documents` folder.

#### Black-box tests (`black_box_tests.py`)

| Module | Test IDs | Test method | First run | Final run |
|---|---|---|---|---|
| `load_vehicles` | B01–B03 | `testLoadVehicles` | Pass | Pass |
| `choose_from_menu` | B04–B06 | `testChooseFromMenu` | Pass | Pass |
| `ask_number` | B07–B10 | `testAskNumber` | Pass | Pass |
| `ask_yes_no` | B11–B14 | `testAskYesNo` | Pass | Pass |
| `get_journey_type` | B15–B19 | `testGetJourneyType` | Pass | Pass |
| `get_passenger_count` | B20–B27 | `testGetPassengerCount` | Pass | Pass |
| `get_requirements` | B28–B30 | `testGetRequirements` | Pass | Pass |
| `find_suitable_vehicles` | B31–B35 | `testFindSuitableVehicles` | Pass | Pass |
| `display_vehicles` | B36–B37 | `testDisplayVehicles` | Pass | Pass |
| `get_vehicle_choice` | B38–B41 | `testGetVehicleChoice` | **Fail** (B41: error) | Pass |
| `get_duration` | B42–B49 | `testGetDuration` | Pass | Pass |
| `get_customer_category` | B50–B54 | `testGetCustomerCategory` | Pass | Pass |
| `get_service_fee` | B55–B59 | `testGetServiceFee` | Pass | Pass |
| `get_discount` | B60–B64 | `testGetDiscount` | Pass | Pass |
| `get_booking_details` | B65–B66 | `testGetBookingDetails` | Pass | Pass |
| `calculate_estimate` | B67–B70 | `testCalculateEstimate` | Pass | Pass |
| `booking_summary` | B71–B72 | `testBookingSummary` | Pass | Pass |
| `save_summary` | B73–B75 | `testSaveSummary` | Pass | Pass |
| `main` | B76–B77 | `testMain` | Pass | Pass |

#### White-box tests (`white_box_tests.py`)

| Module | Test IDs | Test method | Final run |
|---|---|---|---|
| `find_suitable_vehicles` | W01–W06 | `testFindSuitableVehicles` | Pass |
| `ask_number` | W07–W09 | `testAskNumber` | Pass |

In every test the actual outcome matched the expected result in the test design, except B41 in the first run.

### First run and fix

The first black-box run found one failure, in `testGetVehicleChoice`.

![Black-box test run before the fix, part 1](images/black_box_run_before1.png)

![Black-box test run before the fix, part 2](images/black_box_run_before2.png)

*Figure 2: First black-box run, before the fix, shown in two parts. `testGetVehicleChoice` stops with an `EOFError` at B41.*

| Item | Description |
|---|---|
| Failing test | B41: `get_vehicle_choice` called with an empty list and keyboard input `"1"`. |
| Problem | The module still asked for a number even though there was no vehicle to choose. With an empty list the valid range is empty, so no entry could be accepted. In the test the input ran out and raised `EOFError`. In the program, `main` stops before calling this module when no vehicle is suitable, so the user would not have met this, but the module would have asked again and again if it were ever called with an empty list. |
| Action | I added a check at the start of `get_vehicle_choice`. If the list is empty, it returns `None` without asking for a number. `main` already stops when no vehicle is suitable, so the normal run is not affected. |
| Result | B41 passes, and all 19 black-box test methods and both white-box test methods pass. |

The description of `get_vehicle_choice` was updated after the fix:

| Item | Description |
|---|---|
| Module name | `get_vehicle_choice(suitable_vehicles)` |
| Purpose | Asks the user to choose one suitable vehicle by its number. |
| Imports / inputs | suitable_vehicles (list). Keyboard input (the chosen number), through `ask_number`. |
| Exports / outputs | The chosen vehicle record, or None if the list is empty. |
| Behavior | If the list is empty, returns None without asking. Otherwise calls `ask_number` with the range 1 to the length of the list and returns the vehicle at that number. |
| Dependencies | `ask_number`. The list from `find_suitable_vehicles`. |
| Exceptions / error handling | An empty list returns None, so the program never waits for a number that cannot be valid. Text that is not a whole number (ValueError), or a number out of range, prints "Enter a valid number" and asks again, handled by `ask_number`. The program does not crash. |

### Final runs

After the fix, both test files were run again from the `code` folder.

![Black-box test run](images/black_box_run.png)

*Figure 3: Black-box test run after the fix. All 19 test methods (B01 to B77) pass.*

![White-box test run](images/white_box_run.png)

*Figure 4: White-box test run. Both test methods (W01 to W09) pass.*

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

### Branch plan

The `master` branch always holds a working version of the program. Each feature, fix, refactoring and testing stage is developed on its own branch and merged into `master` with `git merge --no-ff`, so every branch shows up as a merge commit in the log. Documents (plans, design notes and the report) are committed directly to `master`, because they do not affect the running code. Commit messages use the imperative tone, and each commit holds one logical change.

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

### Log evidence

The history of the repository up to the commit before this section was added is shown below, with `git --no-pager log --graph --oneline --all --decorate`. Each branch appears as a line that splits from `master` and returns through a merge commit.

```
* 04cbf48 (HEAD -> master) Fix wording in module design and README file list
* 1534f89 Add images folder to README file list
* 0ee91e8 Add screenshots of the black-box run before the fix
* 7b4e17f Fix wording about the empty vehicle list in report
* 389e606 Add discussion section to report
* 61c27b0 Add version control section to report
* 3d36be0 Reorder test execution section in report
* 2936586 Add test implementation and execution in report with screenshots
* 86c3a6f Add screenshots for black-box and white-box test runs
* cab1b9e Add white-box test design to report
* af7e673 Add black-box test design to report
* 4ceff34 Add sample run screenshots in report
* 82628fe Add sample run screenshots
* 78f230f Add implementation, review and refactoring section to report
* 48c8111 Add original module descriptions to report
* 6be4503 Add introduction to report
* bb4dfe8 Add cover page and section headings to report
* 5e17c12 Add Traceability Matrix to Report
* 9986bfe Fix cd command in README to start from the repository folder
* a2eddae Add missing B71 and B72 tests to black-box design for booking_summary
* d47712f Update booking summary format in module design and test design
*   0e16c33 Merge feature/calculate-estimate
|\  
| * 55de31a (feature/calculate-estimate) Add top dashed line to booking summary
|/  
* c5c685d Clean up README
* 9dc0fc5 Rename modularity checklist to modularity review
* aa6f837 Add sample program output
*   365cb80 Merge refactor/docstrings
|\  
| * 168ec62 (refactor/docstrings) Add docstrings to all modules
|/  
* a9a0bfe Remove trailing comma
* 00a2e29 Add white-box test results
*   914d5fa Merge test/white-box branch
|\  
| * d4d2433 (test/white-box) Add white-box tests for find_suitable_vehicles and ask_number
|/  
* eb2ea10 Clarify vehicle data in white-box test design
* bcc1821 Add white-box test design
* 4e2897e Add black-box test results after get_vehicle_choice fix
* ce5ac04 Add black-box test results before get_vehicle_choice fix
* 9c2ecb1 Update Module 10 description for empty list
*   fe5fa13 Merge fix/get-vehicle-choice
|\  
| * 87b19f8 (fix/get-vehicle-choice) Return None for an empty list in get_vehicle_choice
|/  
* f4ab5c7 Update B04 assumption in black-box test design
*   14a67bf Merge test/black-box
|\  
| * eef8d72 (test/black-box) Add black-box tests for modules 7 to 19
| * f605bfe Add black-box tests for get_journey_type and get_passenger_count
| * 4247d75 Add black-box tests for ask_number and ask_yes_no
| * 472d2ac Add black-box tests for load_vehicles and choose_from_menu
| * 88da6b9 Add black-box test design for all modules
* | 516a992 Added $ symbol for rate
|/  
* 21703c6 Update module design and modularity review after the refactor
*   df315e5 Merge branch 'refactor/modularity'
|\  
| * dd8a5fd (refactor/modularity) Fix parameter names
| * d9f14b1 Add refactoring section and post-refactor results to modularity review
| * 5363b11 Extract ask_number from passenger count, duration and vehicle choice
| * 4d1133a Extract choose_from_menu from journey type and customer category
| * 22d9b91 Add modularity review results and issues found
| * 03af1bd Add modularity review checklist
|/  
* 5fb87ef Fix filename formatting in module design
* a5d9ed7 Split test branch into black-box and white-box in version control plan
* 54a5d7f Add refactor/<short-description> branch pattern to version control plan
* 6b1de2c Update module design to match the final code
*   42e62d2 Merge branch 'refactor/load-vehicles'
|\  
| * 48a2882 (refactor/load-vehicles) Simplify load_vehicles
* | b24cc84 Update version control plan with main-func branch and merge style
|/  
*   e41e5f8 Merge branch 'fix/input-validation'
|\  
| * b46a825 (fix/input-validation) Fix crash on non-digit characters in passenger count and vehicle choice
|/  
*   9e39796 Merge branch 'main-func'
|\  
| * 600490b (main-func) Add main flow that runs the whole booking
|/  
*   5e5470a Merge branch 'feature/calculate-estimate'
|\  
| * eb21205 Add save_summary to write booking summary to a file
| * 3eedfdf Add booking_summary function
| * 414498b Add get_booking_details function
| * 60b6ecb Add get_duration and get_customer_category functions
| * 59af635  Add fare estimation calculation with discounts and weekend surcharge
| * 2590ea7 Add get_service_fee and get_discount lookup tables
|/  
*   fa1b53c Merge branch 'feature/find-vehicles'
|\  
| * 1a01c30 (feature/find-vehicles) Return journey type name from get_journey_type
* | 8e894bb Merge branch 'feature/find-vehicles'
|\| 
| * dd7c79f Add get_vehicle_choice and call it from  main
| * e9d3428 Add display_vehicles with aligned table output
| * 2f12b4e Add find_suitable_vehicles and connect to main
| * 53c9653 Add user requirements input functions
| * d77efb9 Add load_vehicles function to read vehicle data from CSV
|/  
* 5a195b9 Add Module design for the Booking System
* 8ee6be5 Add Version Control Plan with branch descriptions
* 66bbfe4 Remove executable permission from vehicles.csv
* 9afbb81 Add vehicles.csv with the required vehicle records
* a779031 Agent host session df8d7e15-205d-44e9-9e5b-954345ebaa23 - turn 2
* 138206a Agent host session df8d7e15-205d-44e9-9e5b-954345ebaa23 - turn 2 start
* 0bebdd4 Agent host session df8d7e15-205d-44e9-9e5b-954345ebaa23 - turn 1
* 2a8320a Agent host session df8d7e15-205d-44e9-9e5b-954345ebaa23 - turn 1 start
* aa543cb Agent host session df8d7e15-205d-44e9-9e5b-954345ebaa23 - baseline checkpoint
```

### Development history

At the time of the log above, the repository held 90 commits, 12 of them merge commits, across 10 branches. The history follows the branch plan.

1. **Setup and design.** The repository was created with `vehicles.csv`, the version control plan and the module design, all committed to `master` before any code was written.
2. **Features.** `feature/find-vehicles` added loading the vehicles, collecting the requirements, finding and displaying the suitable vehicles, and choosing one. `feature/calculate-estimate` added the fee and discount tables, the estimate, the booking details, the summary and saving it to a file. `main-func` joined everything into one booking flow. Each commit adds one function or one small group of functions.
3. **Fixes and small cleanups.** `fix/input-validation` fixed a crash when the passenger count or vehicle choice contained non-digit characters. `refactor/load-vehicles` simplified `load_vehicles`. The version control plan and module design were updated on `master` to match the code.
4. **Modularity review.** `refactor/modularity` added the checklist and the review results, then extracted `choose_from_menu` and `ask_number` in one commit each, and recorded the post-refactoring results. The module design and review were updated on `master` afterwards.
5. **Black-box testing.** The black-box test design was committed first. `test/black-box` then added the tests in groups of modules. The B41 failure was fixed on `fix/get-vehicle-choice`, and the updated Module 10 description and the before and after results were committed as separate document commits.
6. **White-box testing.** The white-box design went to `master`, `test/white-box` added the tests, and the results were committed afterwards.
7. **Final changes.** `refactor/docstrings` added docstrings to all modules without changing behaviour. A last change on `feature/calculate-estimate` added the top dashed line to the booking summary, and the module design and test design were updated to match.
8. **Report.** The report was written on `master` one section at a time, with a separate commit for each section and for its screenshots.

Code changes were made on branches and documents on `master`, so each stage can be seen on its own in the log.

## Discussion

### Achievements

The DesertRide booking system works from start to finish. It loads the vehicles from `vehicles.csv`, filters them by journey type, passenger count and requirements, calculates the fare with the service fee, customer discount and weekend surcharge, and saves the booking summary to a file. The final program has 19 modules, each with one clear job. The test suite has 77 black-box tests (B01–B77) covering every module with equivalence partitioning, and 9 white-box tests (W01–W09) covering the loop, `if` and `try/except` structures of two modules. After the one fix described below, all of them pass. The Git history shows the whole process: over 90 commits, 10 branches and 12 merges, with code on branches and documents on `master`.

### Challenges

The first challenge was repeated code. The modularity review found the same menu loop in `get_journey_type` and `get_customer_category`, and the same number-checking loop in `get_passenger_count`, `get_duration` and `get_vehicle_choice`. I extracted `choose_from_menu` and `ask_number`, which raised the program from 17 to 19 modules. After that, a change to how a menu or a number is validated has to be made in only one place, and the old behaviour was kept.

The second challenge was a bug that only the black-box tests found. When `get_vehicle_choice` was given an empty vehicle list, it still asked the user to choose, so test B41 failed with an `EOFError`. `main` stops before calling it when no vehicle is suitable, so the user never met the problem, but my design relied on `main` to guard the call instead of making the module safe on its own. I fixed it on the `fix/get-vehicle-choice` branch so the function returns `None` for an empty list, updated the Module 10 description, and kept the results from before and after the fix. This showed me that a module should not depend on its caller's checks, and that testing each module on its own makes this kind of gap visible.

The third challenge was keeping the documents and the code consistent. Whenever the code changed, for example the booking summary format, the module design and the test design had to change with it. Two expected-output examples in the test design were wrong until I rechecked them against the real output.

### Limitations

- Boundary value analysis was applied to only two modules, `get_passenger_count` (1–12) and `get_duration` (1–8), because they are the only ones with numeric ranges. Other modules rely on equivalence partitioning alone.
- White-box testing covers only `find_suitable_vehicles` and `ask_number`. The other 17 modules were tested only from the outside.
- `load_vehicles` handles only errors from opening the file (`OSError`). A file with a damaged row or unreadable text is not handled.
- The program is text-only, and the vehicle list and the discount and fee tables are fixed.

### What I would do differently

- **Branches for small fixes.** The change `516a992 Added $ symbol for rate` went straight to `master` while `test/black-box` was open, and its message is in the past tense, while my plan says imperative. A small change like this should have its own `fix/` branch like the others, so that `master` only ever receives merges for code.
- **Write the tests earlier.** I wrote the tests after most of the code was finished, so the B41 bug was found late. Writing the tests for each module on its branch, right after the code, would have shown it sooner.
- **Plan the modularity checks before coding.** Both extracted modules came from repetition I could have seen while writing the second copy.

### Future improvements

- Add a fee breakdown to the booking summary instead of showing only the total. The customer would see the base fare, service fee, discount and weekend surcharge, so they can understand how the price was calculated. This is more transparent and fair to the customer.
- Extend the white-box tests to modules with more decisions, such as `calculate_estimate`, and check by hand that every branch is covered.
- Make `load_vehicles` report a damaged `vehicles.csv` with a clear message instead of failing.
- Add a test for the "no suitable vehicle" path through `main`, not only through `get_vehicle_choice`.
- Store the fees and discounts in a data file, like the vehicles, so they can change without editing the code.