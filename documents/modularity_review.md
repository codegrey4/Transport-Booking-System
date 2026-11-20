# Modularity Review

## Checklist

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

## Review results before refactoring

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

## Issues found

| Item | Checklist question | Modules | Description of the issue |
|---|---|---|---|
| 1 | C7 | `get_journey_type`, `get_customer_category` | Both modules do the same thing. Each prints a numbered menu, loops until the user enters 1 to 4 and returns the chosen name. Only the list of options and the prompt text differ. |
| 2 | C7 | `get_passenger_count`, `get_duration`, `get_vehicle_choice` | All three repeat the same loop. Each converts the input with `int()`, checks it is within a range, prints an error message and asks again if it is not. Only the prompt, the range and the message differ. |

## Refactoring

### Issue 1: Duplicated menu code

**How it was fixed:** The shared menu code was moved into one new module, `choose_from_menu(heading, options, prompt, error_msg)`. It prints the heading and the numbered options, asks for a number and asks again until the entry is one of the numbers shown. `get_journey_type` and `get_customer_category` now only hold their own list of options and call it.

**How this improves the code:** The menu logic now exists in one place, so a change to how a menu works is made once and not twice. The two original modules each do one job, which is to supply their own options. A new menu in the future could reuse `choose_from_menu` without copying code.

### Issue 2: Duplicated number-entry loop

**How it was fixed:** The shared loop was moved into one new module, `ask_number(prompt, low, high, error_msg)`. It asks for a whole number, converts it with `int()`, and asks again until the number is from `low` to `high`. `get_passenger_count`, `get_duration` and `get_vehicle_choice` now call it with their own prompt, range and error message. `get_vehicle_choice` still returns the chosen vehicle record, taken from the list using the number returned.

**How this improves the code:** The conversion, range check and repeat logic exists once, so a fix to it is made in one place. The three callers are now short and easy to read.

### Effect on the program

The program was run again after each change, with valid and invalid entries. The calling modules take the same arguments and return the same values as before, so `main` did not need to change.

The five modules now depend on two helpers, which slightly increases coupling. This is acceptable because the repeated code did the same task each time.

## Review results after refactoring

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

All 19 modules now pass every question on the checklist.