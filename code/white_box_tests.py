import io
import sys
import unittest
import DesertRide


class TestWhiteBox(unittest.TestCase):
    def setUp(self):
        self.realStdin = sys.stdin
        self.realStdout = sys.stdout

        # The five required vehicles (the same data as vehicles.csv)
        self.vehicles = [
            {'id': 'D01', 'name': 'Creek Compact', 'passenger_capacity': 4,
             'air_conditioned': True, 'wheelchair_accessible': False,
             'luggage_space': True, 'hourly_rate': 45.0},
            {'id': 'D02', 'name': 'Marina Sedan', 'passenger_capacity': 5,
             'air_conditioned': True, 'wheelchair_accessible': True,
             'luggage_space': True, 'hourly_rate': 70.0},
            {'id': 'D03', 'name': 'Desert SUV', 'passenger_capacity': 7,
             'air_conditioned': True, 'wheelchair_accessible': False,
             'luggage_space': True, 'hourly_rate': 85.0},
            {'id': 'D04', 'name': 'Palm People Mover', 'passenger_capacity': 8,
             'air_conditioned': True, 'wheelchair_accessible': True,
             'luggage_space': True, 'hourly_rate': 95.0},
            {'id': 'D05', 'name': 'Community Shuttle', 'passenger_capacity': 12,
             'air_conditioned': False, 'wheelchair_accessible': True,
             'luggage_space': False, 'hourly_rate': 110.0}
        ]

    def tearDown(self):
        sys.stdin = self.realStdin
        sys.stdout = self.realStdout

    def callWithInput(self, function, keyboardText, *args):
        # Simulates the keyboard, captures the console output and calls the function.
        sys.stdin = io.StringIO(keyboardText)
        capturedOutput = io.StringIO()
        sys.stdout = capturedOutput
        actual = function(*args)
        return actual, capturedOutput.getvalue()

    def testFindSuitableVehicles(self):
        vehicles = self.vehicles

        # W01 - Empty vehicle list
        actual = DesertRide.find_suitable_vehicles([], 1, False, False, False)
        self.assertEqual([], actual, 'W01 suitable vehicles')

        # W02 - Capacity too small
        actual = DesertRide.find_suitable_vehicles([vehicles[0]], 5, False, False, False)
        self.assertEqual([], actual, 'W02 suitable vehicles')

        # W03 - Air conditioning missing
        actual = DesertRide.find_suitable_vehicles([vehicles[4]], 1, True, False, False)
        self.assertEqual([], actual, 'W03 suitable vehicles')

        # W04 - Wheelchair access missing
        actual = DesertRide.find_suitable_vehicles([vehicles[0]], 1, False, True, False)
        self.assertEqual([], actual, 'W04 suitable vehicles')

        # W05 - Luggage space missing
        actual = DesertRide.find_suitable_vehicles([vehicles[4]], 1, False, False, True)
        self.assertEqual([], actual, 'W05 suitable vehicles')

        # W06 - Vehicle passes every check
        actual = DesertRide.find_suitable_vehicles([vehicles[1]], 5, True, True, True)
        self.assertEqual([vehicles[1]], actual, 'W06 suitable vehicles')

    def testAskNumber(self):
        prompt = 'Enter: '
        low = 5
        high = 15
        error_msg = 'Invalid number.'

        # W07 - Number accepted first time
        actual, output = self.callWithInput(DesertRide.ask_number, '10',
                                            prompt, low, high, error_msg)
        self.assertEqual(10, actual, 'W07 returned number')
        self.assertEqual(0, output.count(error_msg), 'W07 no error message printed')
        self.assertEqual(1, output.count(prompt), 'W07 prompt shown once')

        # W08 - Decimal rejected by int()
        actual, output = self.callWithInput(DesertRide.ask_number, '3.5\n10',
                                            prompt, low, high, error_msg)
        self.assertEqual(10, actual, 'W08 returned number')
        self.assertEqual(1, output.count(error_msg), 'W08 error message printed once')
        self.assertEqual(2, output.count(prompt), 'W08 prompt shown twice')

        # W09 - Number out of range after conversion
        actual, output = self.callWithInput(DesertRide.ask_number, '20\n10',
                                            prompt, low, high, error_msg)
        self.assertEqual(10, actual, 'W09 returned number')
        self.assertEqual(1, output.count(error_msg), 'W09 error message printed once')
        self.assertEqual(2, output.count(prompt), 'W09 prompt shown twice')


if __name__ == '__main__':
    unittest.main()