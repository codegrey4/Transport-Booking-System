# Module Design

## Overview
The program has four stages.
1. It loads the vehicle data. 
2. It collects and validates the user's search and booking details. 
3. It finds, shows and lets the user choose a suitable vehicle, then calculates the estimate. 
4. It builds the booking summary, prints it and saves it to a file. 

Each stage is made of small modules so that each one can be tested on its own. The main() module runs the stages in order.

## Module descriptions

### Module 1: load_vehicles

| Item | Description |
|---|---|
| Module name | load_vehicles(filename) |
| Purpose | Reads vehicles.csv and turns each row into a vehicle record. |
| Imports / inputs | filename (string, parameter): location of vehicles.csv. |
| Exports / outputs | List of vehicle dictionaries (return value). Each has id (string), name (string), passenger_capacity (integer), air_conditioned (boolean), wheelchair_accessible (boolean), luggage_space (boolean) and hourly_rate (float). Returns an empty list if the file cannot be read. |
| Behavior | Opens the file with the csv module, skips the heading row, converts each text value to its type, and converts "true" and "false" to True and False. |
| Dependencies | Reads the file vehicles.csv. Uses the csv and os modules. |
| Exceptions / error handling | If the file is missing or cannot be read (OSError), returns an empty list so the program does not crash. Malformed rows are not checked. |

### Module 2: get_user_requirements

| Item | Description |
|---|---|
| Module name | get_user_requirements() |
| Purpose | Asks the user at the keyboard for the journey type, passenger count and the three requirements. |
| Imports / inputs | Keyboard input (typed text). |
| Exports / outputs | Dictionary (return value) with journey_type (string), passenger_count (integer, or None if not a whole number), air_conditioning_required, wheelchair_access_required and luggage_space_required (booleans). |
| Behavior | Asks for each value in turn. Strips spaces and title-cases the journey type. Converts the passenger count with int(). Converts each yes or no answer to True or False. |
| Dependencies | None. Uses the input() function. |
| Exceptions / error handling | A passenger count that is not a whole number becomes None, which validate_search_requirements reports. A requirement answer that is not yes or no is asked again. |

### Module 3: validate_input

| Item | Description |
|---|---|
| Module name | validate_input(journey_type, passenger_count) |
| Purpose | Checks that the journey type and passenger count are allowed values. |
| Imports / inputs | journey_type (string, parameter), passenger_count (integer or None, parameter). |
| Exports / outputs | Tuple (return value): (is_valid as boolean, message as string). The message is empty when the values are valid. |
| Behavior | Checks that journey_type is one of the four journey types. Checks that passenger_count is a whole number from 1 to 12 inclusive. Returns True with an empty message, or False with a message that names the problem. |
| Dependencies | The list of four journey types defined in the program. |
| Exceptions / error handling | A value of None counts as invalid. No exception is raised. |

### Module 4: find_suitable_vehicles

| Item | Description |
|---|---|
| Module name | find_suitable_vehicles(vehicles, passenger_count, air_conditioning_required, wheelchair_access_required, luggage_space_required) |
| Purpose | Returns the vehicles that meet every requirement the user has set. |
| Imports / inputs | vehicles (list, parameter), passenger_count (integer, parameter), three requirement flags (booleans, parameters). |
| Exports / outputs | List of vehicle records (return value). The list is empty if no vehicle matches. |
| Behavior | Keeps a vehicle when its passenger_capacity is at least passenger_count. For each requirement set to True, keeps the vehicle only if it has that feature. A requirement set to False does not exclude any vehicle. |
| Dependencies | Vehicle records from load_vehicles. |
| Exceptions / error handling | An empty vehicles list returns an empty list. No exception is raised. |

### Module 5: display_vehicles

| Item | Description |
|---|---|
| Module name | display_vehicles(suitable_vehicles) |
| Purpose | Shows the suitable vehicles on the console, or a clear message if there are none. |
| Imports / inputs | suitable_vehicles (list, parameter). |
| Exports / outputs | Lines printed to the console (console output). Returns nothing. |
| Behavior | If the list is empty, prints "No vehicle meets your requirements." Otherwise prints each vehicle with a number starting at 1, its name, passenger capacity and hourly rate. |
| Dependencies | The output of find_suitable_vehicles. |
| Exceptions / error handling | None needed. An empty list is handled by the message. |

### Module 6: get_vehicle_choice

| Item | Description |
|---|---|
| Module name | get_vehicle_choice(suitable_vehicles) |
| Purpose | Asks the user to choose one suitable vehicle by its number. |
| Imports / inputs | suitable_vehicles (list, parameter). Keyboard input (the chosen number). |
| Exports / outputs | The chosen vehicle record (return value), or None if the list is empty. |
| Behavior | Returns None if the list is empty. Otherwise asks for a number and accepts a whole number from 1 to the length of the list. Returns the matching vehicle. |
| Dependencies | The list from find_suitable_vehicles. |
| Exceptions / error handling | Text that is not a whole number, or a number out of range, prints an error and asks again. The program does not crash. |

### Module 7: get_booking_details

| Item | Description |
|---|---|
| Module name | get_booking_details() |
| Purpose | Asks the user at the keyboard for the hire duration, customer category and whether the journey is on a weekend. |
| Imports / inputs | Keyboard input (typed text). |
| Exports / outputs | Dictionary (return value) with duration (integer, or None if not a whole number), customer_category (string) and is_weekend (boolean). |
| Behavior | Asks for the duration and converts it with int(). Strips spaces and title-cases the customer category. Asks whether the journey is on a weekend and converts yes or no to True or False. |
| Dependencies | None. Uses the input() function. |
| Exceptions / error handling | A duration that is not a whole number becomes None, which validate_booking_details reports. A weekend answer that is not yes or no is asked again. |

### Module 8: validate_booking_details

| Item | Description |
|---|---|
| Module name | validate_booking_details(duration, customer_category) |
| Purpose | Checks that the duration and customer category are allowed values. |
| Imports / inputs | duration (integer or None, parameter), customer_category (string, parameter). |
| Exports / outputs | Tuple (return value): (is_valid as boolean, message as string). The message is empty when the values are valid. |
| Behavior | Checks that duration is a whole number from 1 to 8 inclusive. Checks that customer_category is one of the four customer categories. Returns True with an empty message, or False with a message that names the problem. |
| Dependencies | The list of four customer categories defined in the program. |
| Exceptions / error handling | A value of None counts as invalid. No exception is raised. |

### Module 9: get_service_fee

| Item | Description |
|---|---|
| Module name | get_service_fee(journey_type) |
| Purpose | Returns the fixed service fee for a journey type. |
| Imports / inputs | journey_type (string, parameter). |
| Exports / outputs | Service fee in dollars (float, return value). |
| Behavior | Looks up the journey type in a fixed table: Airport Transfer 25.00, City Tour 40.00, Business Travel 15.00, Community Transport 30.00. |
| Dependencies | The fixed fee table inside this module. |
| Exceptions / error handling | An unknown journey type returns None. main only calls this after validation, so this should not happen. |

### Module 10: get_discount

| Item | Description |
|---|---|
| Module name | get_discount(customer_category) |
| Purpose | Returns the discount percentage for a customer category. |
| Imports / inputs | customer_category (string, parameter). |
| Exports / outputs | Discount as a percentage (float, return value), for example 20.5 for 20.5 percent. |
| Behavior | Looks up the category in a fixed table: Student 20.5, Community Organisation 10.5, Curtin Staff 5.0, Visitor or Commercial 0.0. |
| Dependencies | The fixed discount table inside this module. |
| Exceptions / error handling | An unknown category returns None. main only calls this after validation. |

### Module 11: calculate_estimate

| Item | Description |
|---|---|
| Module name | calculate_estimate(hourly_rate, duration, service_fee, discount_percent, is_weekend) |
| Purpose | Calculates the total booking cost using the five steps in the spec, in order. |
| Imports / inputs | hourly_rate (float), duration (integer), service_fee (float), discount_percent (float), is_weekend (boolean). All are parameters. |
| Exports / outputs | Total cost in dollars (float, return value), rounded to two decimal places. |
| Behavior | Step 1: base = hourly_rate multiplied by duration. Step 2: subtotal = base plus service_fee. Step 3: discounted = subtotal minus (subtotal multiplied by discount_percent divided by 100). Step 4: if is_weekend is True, discounted = discounted multiplied by 1.10. Step 5: return the discounted amount rounded to two decimal places. Rounding is applied only at the end. |
| Dependencies | Receives its values from main, which gets them from load_vehicles, get_booking_details, get_service_fee and get_discount_percent. Calls no other module. |
| Exceptions / error handling | Assumes its inputs are valid, because main checks them first. No other error handling. |

### Module 12: build_booking_summary

| Item | Description |
|---|---|
| Module name | build_booking_summary(vehicle_name, journey_type, duration, customer_category, is_weekend, total) |
| Purpose | Formats the booking details and total as text. |
| Imports / inputs | vehicle_name (string), journey_type (string), duration (integer), customer_category (string), is_weekend (boolean), total (float). All are parameters. |
| Exports / outputs | Summary text (string, return value), with one item per line. |
| Behavior | Builds one line each for the vehicle, journey type, duration in hours, customer category, weekend yes or no, and total with two decimal places. Joins the lines with newline characters and returns the text. |
| Dependencies | Values passed in by main. |
| Exceptions / error handling | None needed, because the inputs are validated before this is called. |

### Module 13: save_summary

| Item | Description |
|---|---|
| Module name | save_summary(text, filename) |
| Purpose | Writes the booking summary to a text file. |
| Imports / inputs | text (string, parameter), filename (string, parameter). |
| Exports / outputs | A file on disk (file output). Returns True if the file was written, or False if it was not (return value). |
| Behavior | Opens the file for writing, writes the text, closes the file and returns True. If the file is overwritten, the old contents are replaced. |
| Dependencies | None beyond the file system. |
| Exceptions / error handling | If writing fails (OSError), returns False so main can show a message instead of crashing. |

### Module 14: main

| Item | Description |
|---|---|
| Module name | main() |
| Purpose | Runs the whole program in order and handles the messages shown to the user. |
| Imports / inputs | None as parameters. Keyboard input and vehicles.csv are read through the modules it calls. |
| Exports / outputs | Messages on the console, and booking_summary.txt written through save_summary. |
| Behavior | 1. Loads the vehicles and stops with a message if the list is empty. 2. Asks for the search requirements until they are valid. 3. Finds and displays the suitable vehicles, and stops if there are none. 4. Gets the user's vehicle choice. 5. Asks for the booking details until they are valid. 6. Gets the service fee and discount, then calculates the total. 7. Builds the summary, prints it, saves it and reports whether saving worked. |
| Dependencies | Every module above. |
| Exceptions / error handling | Stops with a clear message at each failure point (no file, no suitable vehicle, failed save). It does not crash. |

## Input/output coverage

| Module | Input method | Output method | Data types |
|---|---|---|---|
| load_vehicles | File input (vehicles.csv), parameter | Return value | String, integer, float, boolean, list |
| get_user_requirements | Keyboard | Return value | String, integer, boolean |
| validate_input | Parameter | Return value | String, integer, boolean |
| find_suitable_vehicles | Parameter | Return value | List, integer, boolean |
| display_vehicles | Parameter | Console output | List, string |
| get_vehicle_choice | Keyboard, parameter | Return value, console output | List, integer |
| get_booking_details | Keyboard | Return value | Integer, string, boolean |
| validate_booking_details | Parameter | Return value | Integer, string |
| get_service_fee | Parameter | Return value | String, float |
| get_discount | Parameter | Return value | String, float |
| calculate_estimate | Parameter | Return value | Float, integer, boolean |
| build_booking_summary | Parameter | Return value | String, integer, float, boolean |
| save_summary | Parameter | File output, return value | String, boolean |
| main | Keyboard and file input through called modules | Console output, file output | All of the above |

## Modularity principles

- **Cohesion:** each module has one job. find_suitable_vehicles only filters vehicles, and display_vehicles only prints the vehicles.
- **Coupling:** modules communicate through parameters and return values, not global variables. calculate_estimate needs no knowledge of the CSV file or the keyboard.
- **Information hiding:** the fee and discount tables are inside get_service_fee and get_discount. Other modules call the function and never see the table, so the numbers can change without affecting them.
- **Reusability:** calculate_estimate does no input or output, so a different front end could reuse it unchanged. find_suitable_vehicles works on any list of vehicle records.
- **Separation of input, validation and output:** input modules only collect values, validation modules only check them, and display and save modules only output them. This makes each one easier to test.

## Assumptions

- Journey type, customer category and yes or no answers are matched ignoring case and surrounding spaces.
- Invalid entries are asked for again at the keyboard, and the program does not stop.
- Discounts are stored as percentages (for example 20.5) and divided by 100 in calculation.
- The weekend answer is yes or no.
- vehicles.csv is in the same folder as the program file.
- The summary is saved as booking_summary.txt and overwritten on each run.
- Malformed CSV rows are not checked.
- Hourly rates and fees are in dollars.