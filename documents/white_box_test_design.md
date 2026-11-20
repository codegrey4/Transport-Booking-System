# White Box Test Design

## Selected modules

I chose `find_suitable_vehicles` (Module 8) and `ask_number` (Module 3) for white-box testing. Both make a lot of decisions inside the code, so testing the paths through it can catch things that testing inputs and outputs alone would miss. For each test I picked input that forces the code down one particular path.

- **Module 8: `find_suitable_vehicles`** goes through every vehicle and has four `if` statements. Each one skips a vehicle for a different reason (too few seats, no air conditioning, no wheelchair access, no luggage space). Every reason is its own path, so each needs its own test.

- **Module 3: `ask_number`** keeps asking until it gets a valid number. An entry can be accepted, fail in `int()` because it is not a whole number, or convert fine but fall outside the range. These are three different paths, so each needs its own test.

### Module 8: find_suitable_vehicles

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

### Module 3: ask_number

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