#
# DesertRide.py
#

import csv
import os


def load_vehicles(filename):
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
                    'air_conditioned': row[3] == "true",
                    'wheelchair_accessible': row[4] == "true",
                    'luggage_space': row[5] == "true",
                    'hourly_rate': float(row[6]),
                })
    except OSError:
        return []
    return vehicles


def choose_from_menu(heading, options, prompt, error_msg):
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


def ask_yes_no(question):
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
    journey_types = ['Airport Transfer', 'City Tour', 'Business Travel', 
                     'Community Transport']
    return choose_from_menu('Available journey types: ', journey_types,
                            'Choose a journey type (1, 2, 3, 4): ',
                            'Enter a valid journey type.')


def get_passenger_count():
    print()
    while True:
        try:
            count = int(input('Enter passenger count (1-12): '))
            if 1 <= count <= 12:
                return count
            print('Enter a valid passenger count.')
        except ValueError:
            print('Enter a valid passenger count.')


def get_requirements():
    journey = get_journey_type()
    passenger_count = get_passenger_count()
    air_conditioning = ask_yes_no('Do you need Air Conditioning (Yes/No): ')
    wheelchair_access = ask_yes_no('Do you need Wheelchair Access (Yes/No): ')
    luggage_space = ask_yes_no('Do you need Luggage Space (Yes/No): ')

    return [journey, passenger_count, air_conditioning, wheelchair_access, luggage_space]


def find_suitable_vehicles(vehicles, passenger_count, air_conditioning_required,
                           wheelchair_access_required, luggage_space_required):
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
    if suitable_vehicles:
        print('\nSuitable vehicles:')
        print(f"{'No.':<4}{'Vehicle':<22}{'Capacity':<10}{'Rate/hr':>8}")
        print('-' * 45)

        for number, vehicle in enumerate(suitable_vehicles, start=1):
            name = vehicle['name']
            capacity = vehicle['passenger_capacity']
            rate = vehicle['hourly_rate']

            print(f"{number:<4}{name:<22}{capacity:<10}{rate:>8.2f}")

    else:
        print('No vehicle meets your requirements.')


def get_vehicle_choice(suitable_vehicles):
    print()
    while True:
        try:
            choice = int(input('Choose a vehicle (by number): '))
            if 1 <= choice <= len(suitable_vehicles):
                return suitable_vehicles[choice - 1]
            print('Enter a valid number')
        except ValueError:
            print('Enter a valid number')


def get_duration():
    print()
    while True:
        try:
            duration = int(input('Enter hire duration (1-8 hours): '))
            if 1 <= duration <= 8:
                return duration
            print('Enter a valid duration.')
        except ValueError:
            print('Enter a valid duration.')


def get_customer_category():
    categories = ['Student', 'Community Organisation', 'Curtin Staff', 'Visitor or Commercial']
    return choose_from_menu('Customer categories:', categories,
                            'Choose a category (1, 2, 3, 4): ',
                            'Enter a valid category.')


def get_service_fee(journey_type):
    fees = {'Airport Transfer': 25.00, 'City Tour': 40.00,
            'Business Travel': 15.00, 'Community Transport': 30.00}
    return fees.get(journey_type)


def get_discount(customer_category):
    discounts = {'Student': 20.5, 'Community Organisation': 10.5,
                 'Curtin Staff': 5.0, 'Visitor or Commercial': 0.0}
    return discounts.get(customer_category)


def get_booking_details():
    duration = get_duration()
    category = get_customer_category()
    is_weekend = ask_yes_no('Is the booking for a weekend? (Yes/No): ')
    return duration, category, is_weekend


def calculate_estimate(hourly_rate, duration, service_fee, discount_percent, is_weekend):
    base = hourly_rate * duration
    subtotal = base + service_fee
    discount = subtotal * (discount_percent / 100)
    subtotal -= discount
    if is_weekend:
        subtotal *= 1.10
    total = round(subtotal, 2)
    return total


def booking_summary(vehicle_name, journey_type, duration, customer_category, is_weekend, total):
    if is_weekend:
        weekend = 'Yes'
    else:
        weekend = 'No'

    summary = (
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
    try:
        with open(filename, 'w') as file:
            file.write(summary)
        return True
    except OSError:
        return False


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    vehicles = load_vehicles(os.path.join(base_dir, "vehicles.csv"))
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


if __name__ == "__main__":
    main()
