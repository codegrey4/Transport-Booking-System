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
                    'id': row[0].strip(),
                    'name': row[1].strip(),
                    'passenger_capacity': int(row[2]),
                    'air_conditioned': row[3].strip().lower() == "true",
                    'wheelchair_accessible': row[4].strip().lower() == "true",
                    'luggage_space': row[5].strip().lower() == "true",
                    'hourly_rate': float(row[6]),
                })
    except OSError:
        return []
    return vehicles


def get_journey_type():
    print('''Available Journey Types -
              1. Airport Transfer
              2. City Tour
              3. Business Travel
              4. Community Transport''')
    print()
    while True:
        choice = input('Choose a journey type (1, 2, 3, 4): ')
        if choice in ['1', '2', '3', '4']:
            return choice
        print('Enter a valid journey type.')


def get_passenger_count():
    print()
    while True:
        count = input('Enter passenger count (1-12): ')
        if count.isdigit() and 1 <= int(count) <= 12:
            return int(count)
        print('Enter a valid passenger count')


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


def get_user_requirements():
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


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    vehicles = load_vehicles(os.path.join(base_dir, "vehicles.csv"))

    requirements = get_user_requirements()
    suitable = find_suitable_vehicles(vehicles, requirements[1], requirements[2],
                                      requirements[3], requirements[4])
    print('\nSuitable vehicles:')
    if suitable:
        for i in suitable:
            print(i)
    else:
        print('No suitable vehicles available.')


if __name__ == "__main__":
    main()
