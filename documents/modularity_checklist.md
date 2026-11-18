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

## Review results

Yes means the module passes the question. No means an issue, which is described in the issues table below.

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