import io
import os
import sys
import unittest
import DesertRide

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class TestBlackBox(unittest.TestCase):
    def setUp(self):
        self.tempFile = os.path.join(BASE_DIR, 'heading_only.csv')
        self.realStdin = sys.stdin
        self.realStdout = sys.stdout

    def tearDown(self):
        sys.stdin = self.realStdin
        sys.stdout = self.realStdout
        if os.path.exists(self.tempFile):
            os.remove(self.tempFile)

    def callWithInput(self, function, keyboardText, *args):
        # Simulates the keyboard, captures the console output and calls the function.
        sys.stdin = io.StringIO(keyboardText)
        capturedOutput = io.StringIO()
        sys.stdout = capturedOutput
        actual = function(*args)
        return actual, capturedOutput.getvalue()

    def testLoadVehicles(self):
        # B01 - Valid vehicles file
        vehicles = DesertRide.load_vehicles(os.path.join(BASE_DIR, 'vehicles.csv'))
        self.assertEqual(5, len(vehicles), 'B01 no. of vehicles')
        self.assertEqual({'id': 'D01', 'name': 'Creek Compact', 'passenger_capacity': 4,
                          'air_conditioned': True, 'wheelchair_accessible': False,
                          'luggage_space': True, 'hourly_rate': 45.0},
                         vehicles[0], 'B01 first vehicle')
        self.assertEqual({'id': 'D05', 'name': 'Community Shuttle', 'passenger_capacity': 12,
                          'air_conditioned': False, 'wheelchair_accessible': True,
                          'luggage_space': False, 'hourly_rate': 110.0},
                         vehicles[4], 'B01 last vehicle')

        # B02 - Heading row only
        with open(self.tempFile, 'w') as file:
            file.write('ID,Vehicle,Passenger Capacity,Air Conditioned,'
                       'Wheelchair Accessible,Luggage Space,Hourly Rate($)\n')
        self.assertEqual([], DesertRide.load_vehicles(self.tempFile), 'B02 heading row only')

        # B03 - Missing file
        self.assertEqual([], DesertRide.load_vehicles('no_such_file.csv'), 'B03 missing file')

    def testChooseFromMenu(self):
        heading = 'Colours'
        options = ['Red', 'Green', 'Blue']
        prompt = 'Choose: '
        errorMsg = 'Invalid choice.'

        # B04 - Valid menu number
        actual, output = self.callWithInput(DesertRide.choose_from_menu, '2',
                                            heading, options, prompt, errorMsg)
        self.assertEqual('Green', actual, 'B04 returned option')
        self.assertIn('Colours', output, 'B04 heading shown')
        self.assertIn('1. Red', output, 'B04 option 1 shown')
        self.assertIn('2. Green', output, 'B04 option 2 shown')
        self.assertIn('3. Blue', output, 'B04 option 3 shown')

        # B05 - Number out of range
        actual, output = self.callWithInput(DesertRide.choose_from_menu, '4\n2',
                                            heading, options, prompt, errorMsg)
        self.assertEqual('Green', actual, 'B05 returned option')
        self.assertEqual(1, output.count(errorMsg), 'B05 error message printed once')

        # B06 - Not a number
        actual, output = self.callWithInput(DesertRide.choose_from_menu, 'abc\n2',
                                            heading, options, prompt, errorMsg)
        self.assertEqual('Green', actual, 'B06 returned option')
        self.assertEqual(1, output.count(errorMsg), 'B06 error message printed once')

if __name__ == '__main__':
    unittest.main()