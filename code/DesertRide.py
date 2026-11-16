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


def


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    vehicles = load_vehicles(os.path.join(base_dir, "vehicles.csv"))
    print(f"Loaded {len(vehicles)} vehicles")
    for i in vehicles:
        print(i)


if __name__ == "__main__":
    main()