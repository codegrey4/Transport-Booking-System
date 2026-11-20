# Black Box Test Design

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