# Module Design

## Overview
The program has four stages.
1. It loads the vehicle data.
2. It collects and validates the user's inputs.
3. It finds, shows and lets the user choose a suitable vehicle, then calculates the estimate.
4. It makes a booking summary, prints it and saves it to a file.

Each stage is made of small modules so that each one can be tested on its own. The `main()` module runs the stages in order. The program has 19 modules in total.

## Module descriptions

### Module 1: load_vehicles

| Item | Description |
|---|---|
| Module name | `load_vehicles(filename)` |
| Purpose | Reads vehicles.csv and turns each row into a vehicle record. |
| Imports / inputs | filename (string): location of vehicles.csv. |
| Exports / outputs | List of vehicle dictionaries. Each has id (string), name (string), passenger_capacity (integer), air_conditioned (boolean), wheelchair_accessible (boolean), luggage_space (boolean) and hourly_rate (float). Returns an empty list if the file cannot be read. |
| Behavior | Opens the file with the csv module, skips the heading row, converts the capacity to an integer and the rate to a float, and converts the text "true" to True and anything else to False. |
| Dependencies | Reads the file vehicles.csv. Uses the csv module. |
| Exceptions / error handling | If the file is missing or cannot be read (OSError), returns an empty list so the program does not crash. Malformed rows are not checked as the rows in vehicles.csv are correct. |

### Module 2: choose_from_menu

| Item | Description |
|---|---|
| Module name | `choose_from_menu(heading, options, prompt, error_msg)` |
| Purpose | Shows a numbered menu and asks the user to choose one option. |
| Imports / inputs | heading (string), options (list of strings), prompt (string), error_msg (string). Keyboard input (the menu number). |
| Exports / outputs | The chosen option (string). Prints the heading, the numbered options and any error message to the console. |
| Behavior | Prints the heading and the options numbered from 1, then asks for a number. Accepts only the text of a number from 1 to the number of options. Returns the matching option. |
| Dependencies | None. Uses the `input()` function. |
| Exceptions / error handling | Any other entry prints the error message and asks again. The program does not crash. |

### Module 3: ask_number

| Item | Description |
|---|---|
| Module name | `ask_number(prompt, low, high, error_msg)` |
| Purpose | Asks the user for a whole number within a range. |
| Imports / inputs | prompt (string), low (integer), high (integer), error_msg (string). Keyboard input (typed text). |
| Exports / outputs | The number entered (integer from low to high). Prints any error message to the console. |
| Behavior | Asks for a number and converts it with `int()`. Returns it if it is from low to high inclusive. |
| Dependencies | None. Uses the `input()` function. |
| Exceptions / error handling | Text that is not a whole number (ValueError), or a number outside the range, prints the error message and asks again. The program does not crash. |

### Module 4: ask_yes_no

| Item | Description |
|---|---|
| Module name | `ask_yes_no(question)` |
| Purpose | Asks a yes or no question and returns the answer as a Boolean. |
| Imports / inputs | question (string). Keyboard input (typed text). |
| Exports / outputs | True for yes, False for no (boolean). |
| Behavior | Prints the question, strips spaces and lower-cases the answer. Returns True for "yes" and False for "no". |
| Dependencies | None. Uses the `input()` function. |
| Exceptions / error handling | Any other answer prints "Please enter yes or no." and asks again. |

### Module 5: get_journey_type

| Item | Description |
|---|---|
| Module name | `get_journey_type()` |
| Purpose | Asks the user to choose a journey type from a numbered menu. |
| Imports / inputs | Keyboard input (the menu number), through `choose_from_menu`. |
| Exports / outputs | Journey type name (string). Prints the menu and any error message to the console. |
| Behavior | Holds the four journey types (Airport Transfer, City Tour, Business Travel, Community Transport) and calls `choose_from_menu` to show them numbered 1 to 4 and ask for a number. Returns the matching journey type name. |
| Dependencies | `choose_from_menu`. |
| Exceptions / error handling | Any other entry prints "Enter a valid journey type." and asks again, handled by `choose_from_menu`. The program does not crash. Validation is done through `choose_from_menu`, so no separate validation module is needed. |

### Module 6: get_passenger_count

| Item | Description |
|---|---|
| Module name | `get_passenger_count()` |
| Purpose | Asks the user for the number of passengers. |
| Imports / inputs | Keyboard input (typed text), through `ask_number`. |
| Exports / outputs | Passenger count (integer from 1 to 12). Prints any error message to the console. |
| Behavior | Calls `ask_number` with the range 1 to 12 and returns the number it gives back. |
| Dependencies | `ask_number`. |
| Exceptions / error handling | Text that is not a whole number (ValueError) or a number outside 1 to 12 prints "Enter a valid passenger count." and asks again, handled by `ask_number`. The program does not crash. |

### Module 7: get_requirements

| Item | Description |
|---|---|
| Module name | `get_requirements()` |
| Purpose | Collects the journey type, passenger count and the three requirements. |
| Imports / inputs | Keyboard input, through the modules it calls. |
| Exports / outputs | List in this order: journey type (string), passenger count (integer), air conditioning required, wheelchair access required, luggage space required (booleans). |
| Behavior | Calls `get_journey_type` and `get_passenger_count`, then calls `ask_yes_no` once for each of the three requirements. Returns the five values as a list. |
| Dependencies | `get_journey_type`, `get_passenger_count`, `ask_yes_no`. |
| Exceptions / error handling | None of its own. The modules it calls re-ask until each value is valid, so the returned values are always valid. |

### Module 8: find_suitable_vehicles

| Item | Description |
|---|---|
| Module name | `find_suitable_vehicles(vehicles, passenger_count, air_conditioning_required, wheelchair_access_required, luggage_space_required)` |
| Purpose | Returns the vehicles that meet every requirement the user has set. |
| Imports / inputs | vehicles (list), passenger_count (integer), three requirement flags (booleans). |
| Exports / outputs | List of vehicle records. The list is empty if no vehicle matches. |
| Behavior | Keeps a vehicle when its passenger_capacity is at least passenger_count. For each requirement set to True, keeps the vehicle only if it has that feature. A requirement set to False does not exclude any vehicle. |
| Dependencies | Vehicle records from `load_vehicles`. |
| Exceptions / error handling | An empty vehicles list returns an empty list. No exception is raised. |

### Module 9: display_vehicles

| Item | Description |
|---|---|
| Module name | `display_vehicles(suitable_vehicles)` |
| Purpose | Shows the suitable vehicles on the console, or a clear message if there are none. |
| Imports / inputs | suitable_vehicles (list). |
| Exports / outputs | Lines printed to the console (console output). Returns nothing. |
| Behavior | If the list is empty, prints "No vehicle meets your requirements." Otherwise prints a heading and a column header, then one row per vehicle with a number starting at 1, its name, passenger capacity and hourly rate to two decimal places. |
| Dependencies | The output of `find_suitable_vehicles`. |
| Exceptions / error handling | An empty list is handled by the message. |

### Module 10: get_vehicle_choice

| Item | Description |
|---|---|
| Module name | `get_vehicle_choice(suitable_vehicles)` |
| Purpose | Asks the user to choose one suitable vehicle by its number. |
| Imports / inputs | suitable_vehicles (list). Keyboard input (the chosen number), through `ask_number`. |
| Exports / outputs | The chosen vehicle record, or None if the list is empty. |
| Behavior | If the list is empty, returns None without asking. Otherwise calls `ask_number` with the range 1 to the length of the list and returns the vehicle at that number. |
| Dependencies | `ask_number`. The list from `find_suitable_vehicles`. |
| Exceptions / error handling | An empty list returns None, so the program never waits for a number that cannot be valid. Text that is not a whole number (ValueError), or a number out of range, prints "Enter a valid number" and asks again, handled by `ask_number`. The program does not crash. |

### Module 11: get_duration

| Item | Description |
|---|---|
| Module name | `get_duration()` |
| Purpose | Asks the user for the hire duration in hours. |
| Imports / inputs | Keyboard input (typed text), through `ask_number`. |
| Exports / outputs | Duration (integer from 1 to 8). Prints any error message to the console. |
| Behavior | Calls `ask_number` with the range 1 to 8 and returns the number it gives back. |
| Dependencies | `ask_number`. |
| Exceptions / error handling | Text that is not a whole number (ValueError) or a number outside 1 to 8 prints "Enter a valid duration." and asks again, handled by `ask_number`. The program does not crash. |

### Module 12: get_customer_category

| Item | Description |
|---|---|
| Module name | `get_customer_category()` |
| Purpose | Asks the user to choose a customer category from a numbered menu. |
| Imports / inputs | Keyboard input (the menu number), through `choose_from_menu`. |
| Exports / outputs | Customer category name (string). Prints the menu and any error message to the console. |
| Behavior | Holds the four customer categories (Student, Community Organisation, Curtin Staff, Visitor or Commercial) and calls `choose_from_menu` to show them numbered 1 to 4 and ask for a number. Returns the matching category name. |
| Dependencies | `choose_from_menu`. |
| Exceptions / error handling | Any other entry prints "Enter a valid category." and asks again, handled by `choose_from_menu`. The program does not crash. |

### Module 13: get_service_fee

| Item | Description |
|---|---|
| Module name | `get_service_fee(journey_type)` |
| Purpose | Returns the fixed service fee for a journey type. |
| Imports / inputs | journey_type (string). |
| Exports / outputs | Service fee in dollars (float). |
| Behavior | Looks up the journey type in a fixed fee table and returns the matching service fee. |
| Dependencies | The fixed fee table inside this module. |
| Exceptions / error handling | An unknown journey type returns None. `main` only passes a journey type from the menu, so this should not happen. |

### Module 14: get_discount

| Item | Description |
|---|---|
| Module name | `get_discount(customer_category)` |
| Purpose | Returns the discount percentage for a customer category. |
| Imports / inputs | customer_category (string). |
| Exports / outputs | Discount as a percentage (float). |
| Behavior | Looks up the customer category in a fixed discount table and returns the matching percentage. |
| Dependencies | The fixed discount table inside this module. |
| Exceptions / error handling | An unknown category returns None. `main` only passes a category from the menu, so this should not happen. |

### Module 15: get_booking_details

| Item | Description |
|---|---|
| Module name | `get_booking_details()` |
| Purpose | Collects the hire duration, customer category and whether the journey is on a weekend. |
| Imports / inputs | Keyboard input, through the modules it calls. |
| Exports / outputs | Tuple: duration (integer), customer category (string), is_weekend (boolean). |
| Behavior | Calls `get_duration` and `get_customer_category`, then calls `ask_yes_no` for the weekend question. Returns the three values as a tuple. |
| Dependencies | `get_duration`, `get_customer_category`, `ask_yes_no`. |
| Exceptions / error handling | None of its own. The modules it calls re-ask until each value is valid. |

### Module 16: calculate_estimate

| Item | Description |
|---|---|
| Module name | `calculate_estimate(hourly_rate, duration, service_fee, discount_percent, is_weekend)` |
| Purpose | Calculates the total booking cost, applying each step in the required order. |
| Imports / inputs | hourly_rate (float), duration (integer), service_fee (float), discount_percent (float), is_weekend (boolean). |
| Exports / outputs | Total cost in dollars (float), rounded to two decimal places. |
| Behavior | Multiplies the hourly rate by the duration, adds the service fee, reduces that subtotal by the discount percentage, then adds a 10 percent surcharge if the booking is on a weekend. Only the final total is rounded, to two decimal places. |
| Dependencies | Values passed in by `main`. |
| Exceptions / error handling | Assumes its inputs are valid, because the input modules check them first. |

### Module 17: booking_summary

| Item | Description |
|---|---|
| Module name | `booking_summary(vehicle_name, journey_type, duration, customer_category, is_weekend, total)` |
| Purpose | Formats the booking details and total as text. |
| Imports / inputs | vehicle_name (string), journey_type (string), duration (integer), customer_category (string), is_weekend (boolean), total (float). |
| Exports / outputs | Summary text (string), with one item per line. |
| Behavior | Builds a dashed line, a "Booking summary" heading and a dashed line, then one line each for the vehicle, journey type, duration in hours, customer category, weekend Yes or No, and total fare with two decimal places. |
| Dependencies | Values passed in by `main`. |
| Exceptions / error handling | None needed, because the inputs are valid before this is called. |

### Module 18: save_summary

| Item | Description |
|---|---|
| Module name | `save_summary(summary, filename)` |
| Purpose | Writes the booking summary to a text file. |
| Imports / inputs | summary (string), filename (string). |
| Exports / outputs | A file on disk (file output). Returns True if the file was written, or False if it was not. |
| Behavior | Opens the file for writing, writes the text, closes the file and returns True. If the file already exists, the old contents are replaced. |
| Dependencies | None beyond the file system. |
| Exceptions / error handling | If writing fails (OSError), returns False so `main` can show a message instead of crashing. |

### Module 19: main

| Item | Description |
|---|---|
| Module name | `main()` |
| Purpose | Runs the whole program in order and handles the messages shown to the user. |
| Imports / inputs | Keyboard input and vehicles.csv are read through the modules it calls. |
| Exports / outputs | Messages on the console, and `booking_summary.txt` written through `save_summary`. |
| Behavior | 1. Finds its own folder and loads vehicles.csv from it, stopping with a message if the list is empty. 2. Gets the search requirements. 3. Finds and displays the suitable vehicles, and stops if there are none. 4. Gets the user's vehicle choice. 5. Gets the booking details. 6. Gets the service fee and discount, then calculates the total. 7. Builds the summary, prints it, saves it to `booking_summary.txt` in its own folder and reports whether saving worked. |
| Dependencies | Every module above. |
| Exceptions / error handling | Stops with a clear message at each failure point (no vehicle data, no suitable vehicle) and reports a failed save. It does not crash. Invalid keyboard entries are handled inside the input modules. |

## Input/output coverage

| Module | Input method | Output method | Data types |
|---|---|---|---|
| `load_vehicles` | File input (vehicles.csv), parameter | Return value | String, integer, float, boolean, list |
| `choose_from_menu` | Keyboard, parameter | Return value, console output | String, list |
| `ask_number` | Keyboard, parameter | Return value, console output | Integer, string |
| `ask_yes_no` | Keyboard, parameter | Return value, console output | String, boolean |
| `get_journey_type` | Keyboard | Return value, console output | String |
| `get_passenger_count` | Keyboard | Return value, console output | Integer |
| `get_requirements` | Keyboard through called modules | Return value | List, string, integer, boolean |
| `find_suitable_vehicles` | Parameter | Return value | List, integer, boolean |
| `display_vehicles` | Parameter | Console output | List, string |
| `get_vehicle_choice` | Keyboard, parameter | Return value, console output | List, integer |
| `get_duration` | Keyboard | Return value, console output | Integer |
| `get_customer_category` | Keyboard | Return value, console output | String |
| `get_service_fee` | Parameter | Return value | String, float |
| `get_discount` | Parameter | Return value | String, float |
| `get_booking_details` | Keyboard through called modules | Return value | Tuple, integer, string, boolean |
| `calculate_estimate` | Parameter | Return value | Float, integer, boolean |
| `booking_summary` | Parameter | Return value | String, integer, float, boolean |
| `save_summary` | Parameter | File output, return value | String, boolean |
| `main` | Keyboard and file input through called modules | Console output, file output | All of the above |

## Modularity principles

- **Cohesion:** Each module has one job. `find_suitable_vehicles` only filters vehicles, and `display_vehicles` only prints the vehicles.
- **Coupling:** Modules communicate through parameters and return values, not global variables. `calculate_estimate` needs no knowledge of the CSV file or the keyboard.
- **Information hiding:** The fee and discount tables are inside `get_service_fee` and `get_discount`. Other modules call the function and never see the table, so the numbers can change without affecting them.
- **Reusability:** `find_suitable_vehicles` works on any list of vehicle records. `ask_yes_no` is used for four different questions. `calculate_estimate` does no input or output, so a different front end could reuse it unchanged. 
- **Separation of input, processing and output:** Each input module asks for one value and checks it before returning, so an invalid value never leaves the module. Searching, calculating and formatting are in modules that do no input or output, and display and save modules only output. This keeps the calculation and formatting modules easy to test directly. The input modules are tested by replacing `input()` with fixed answers.

## Assumptions

- Menu choices (journey type and customer category, entered through `choose_from_menu`) must be exactly 1, 2, 3 or 4.
- Yes or no answers are matched ignoring case and surrounding spaces.
- Numeric entries (passenger count, duration, vehicle number) must be whole numbers within their range. Anything else is asked for again.
- Invalid entries are asked for again at the keyboard, and the program does not stop.
- Discounts are stored as percentages and divided by 100 in calculation.
- vehicles.csv is in the same folder as the program file.
- Malformed CSV rows are not checked. The rows in vehicles.csv are correct.
- The summary is saved as `booking_summary.txt` in the same folder as the program and overwritten on each run.
- Hourly rates and fees are in dollars.