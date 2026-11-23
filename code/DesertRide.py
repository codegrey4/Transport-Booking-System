#
# DesertRide.py
#

import csv
import os


def load_vehicles(filename):
    '''Read vehicles.csv and return the vehicles as a list of records.'''
    vehicles = []
    try:
        with open(filename, 'r', newline='') as file:
            reader = csv.reader(file)
            next(reader, None)  # skip the heading row
            for row in reader:
                vehicles.append({
                    'id': row[0],
                    'name': row[1],
                    'passenger_capacity': int(row[2]),
                    'air_conditioned': row[3] == 'true',
                    'wheelchair_accessible': row[4] == 'true',
                    'luggage_space': row[5] == 'true',
                    'hourly_rate': float(row[6]),
                })
    except OSError:
        return []
    return vehicles


def choose_from_menu(heading, options, prompt, error_msg):
    '''Show a numbered menu and return the option the user chooses.'''
    print()
    print(heading)
    for number, option in enumerate(options, start=1):
        print(f"{number}. {option}")

    valid_choices = []
    for i in range(1, len(options) + 1):
        valid_choices.append(str(i))

    while True:
        choice = input(prompt)
        if choice in valid_choices:
            return options[int(choice) - 1]
        print(error_msg)


def ask_number(prompt, low, high, error_msg):
    '''Ask for a whole number from low to high.'''
    print()
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print(error_msg)
            continue
        if low <= value <= high:
            return value
        print(error_msg)


def ask_yes_no(question):
    '''Ask a yes or no question and return True or False.'''
    print()
    while True:
        answer = input(question).strip().lower()
        if answer == 'yes':
            return True
        elif answer == 'no':
            return False
        else:
            print('Please enter yes or no.')


def get_journey_type():
    '''Ask the user to choose a journey type from a numbered menu.'''
    journey_types = ['Airport Transfer', 'City Tour', 'Business Travel',
                     'Community Transport']
    return choose_from_menu('Available Journey Types: ', journey_types,
                            'Choose a journey type (1, 2, 3, 4): ',
                            'Enter a valid journey type.')


def get_passenger_count():
    '''Ask the user for the number of passengers (1 to 12).'''
    return ask_number('Enter passenger count (1-12): ', 1, 12,
                      'Enter a valid passenger count.')


def get_requirements():
    '''Collect the journey type, passenger count and the three requirements.'''
    journey = get_journey_type()
    passenger_count = get_passenger_count()
    air_conditioning = ask_yes_no('Do you need Air Conditioning (Yes/No): ')
    wheelchair_access = ask_yes_no('Do you need Wheelchair Access (Yes/No): ')
    luggage_space = ask_yes_no('Do you need Luggage Space (Yes/No): ')

    return [journey, passenger_count, air_conditioning, wheelchair_access, luggage_space]


def find_suitable_vehicles(vehicles, passenger_count, air_conditioning_required,
                           wheelchair_access_required, luggage_space_required):
    '''Return the vehicles that meet every requirement the user needs.'''
    suitable_vehicles = []

    for vehicle in vehicles:
        if vehicle['passenger_capacity'] < passenger_count:
            continue
        if air_conditioning_required and not vehicle['air_conditioned']:
            continue
        if wheelchair_access_required and not vehicle['wheelchair_accessible']:
            continue
        if luggage_space_required and not vehicle['luggage_space']:
            continue
        suitable_vehicles.append(vehicle)

    return suitable_vehicles


def display_vehicles(suitable_vehicles):
    '''Print the suitable vehicles, or a message if there are none.'''
    if suitable_vehicles:
        print('\nSuitable vehicles:')
        print(f"{'No.':<4}{'Vehicle':<22}{'Capacity':<10}{'Rate($)/hr':>8}")
        print('-' * 45)

        for number, vehicle in enumerate(suitable_vehicles, start=1):
            name = vehicle['name']
            capacity = vehicle['passenger_capacity']
            rate = vehicle['hourly_rate']

            print(f"{number:<4}{name:<22}{capacity:<10}{rate:>8.2f}")

    else:
        print('No vehicle meets your requirements.')


def get_vehicle_choice(suitable_vehicles):
    '''Ask the user to choose a vehicle by number, or return None for an empty list.'''
    if not suitable_vehicles:
        return None
    choice = ask_number('Choose a vehicle (by number): ', 1,
                        len(suitable_vehicles), 'Enter a valid number')
    return suitable_vehicles[choice - 1]


def get_duration():
    '''Ask the user for the hire duration in hours (1 to 8).'''
    return ask_number('Enter hire duration (1-8 hours): ', 1, 8,
                      'Enter a valid duration.')


def get_customer_category():
    '''Ask the user to choose a customer category from a numbered menu.'''
    categories = ['Student', 'Community Organisation', 'Curtin Staff', 'Visitor or Commercial']
    return choose_from_menu('Customer Categories:', categories,
                            'Choose a category (1, 2, 3, 4): ',
                            'Enter a valid category.')


def get_service_fee(journey_type):
    '''Return the fixed service fee for a journey type.'''
    fees = {'Airport Transfer': 25.00, 'City Tour': 40.00,
            'Business Travel': 15.00, 'Community Transport': 30.00}
    return fees.get(journey_type)


def get_discount(customer_category):
    '''Return the discount percentage for a customer category.'''
    discounts = {'Student': 20.5, 'Community Organisation': 10.5,
                 'Curtin Staff': 6.0, 'Visitor or Commercial': 0.0}
    return discounts.get(customer_category)


def get_booking_details():
    '''Collect the hire duration, customer category and weekend answer.'''
    duration = get_duration()
    category = get_customer_category()
    is_weekend = ask_yes_no('Is the booking for a weekend? (Yes/No): ')
    return duration, category, is_weekend


def calculate_estimate(hourly_rate, duration, service_fee, discount_percent, is_weekend):
    '''Calculate the total cost, applying the discount before the weekend surcharge.'''
    base = hourly_rate * duration
    subtotal = base + service_fee
    discount = subtotal * (discount_percent / 100)
    subtotal -= discount
    if is_weekend:
        subtotal *= 1.10
    total = round(subtotal, 2)
    return total


def booking_summary(vehicle_name, journey_type, duration, customer_category, is_weekend, total):
    '''Format the booking details and total as text.'''
    if is_weekend:
        weekend = 'Yes'
    else:
        weekend = 'No'

    summary = (
        f'----------------------------\n'
        f'Booking summary\n'
        f'----------------------------\n'
        f'Vehicle: {vehicle_name}\n'
        f'Journey Type: {journey_type}\n'
        f'Duration: {duration} hours\n'
        f'Customer Category: {customer_category}\n'
        f'Weekend Booking: {weekend}\n'
        f'Total fare: ${total:.2f}\n'
    )
    return summary


def save_summary(summary, filename):
    '''Write the booking summary to a text file and return True if it worked.'''
    try:
        with open(filename, 'w') as file:
            file.write(summary)
        return True
    except OSError:
        return False


def main():
    '''Run the whole booking from loading the vehicles to saving the summary.'''
    base_dir = os.path.dirname(os.path.abspath(__file__))
    vehicles = load_vehicles(os.path.join(base_dir, 'vehicles.csv'))
    if not vehicles:
        print('Vehicle data could not be loaded.')
        return

    (journey_type, passenger_count, air_conditioning,
     wheelchair_access, luggage_space) = get_requirements()

    suitable_vehicles = find_suitable_vehicles(
        vehicles, passenger_count, air_conditioning,
        wheelchair_access, luggage_space)

    display_vehicles(suitable_vehicles)
    if not suitable_vehicles:
        return

    vehicle = get_vehicle_choice(suitable_vehicles)

    duration, category, is_weekend = get_booking_details()
    service_fee = get_service_fee(journey_type)
    discount_percent = get_discount(category)
    total = calculate_estimate(vehicle['hourly_rate'], duration,
                               service_fee, discount_percent, is_weekend)

    summary = booking_summary(vehicle['name'], journey_type, duration,
                              category, is_weekend, total)
    print()
    print(summary)

    summary_path = os.path.join(base_dir, 'booking_summary.txt')
    if save_summary(summary, summary_path):
        print('Booking summary saved to booking_summary.txt.')
    else:
        print('Could not save the booking summary.')


if __name__ == '__main__':
    main()
