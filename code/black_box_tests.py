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
        error_msg = 'Invalid choice.'

        # B04 - Valid menu number
        actual, output = self.callWithInput(DesertRide.choose_from_menu, '2',
                                            heading, options, prompt, error_msg)
        self.assertEqual('Green', actual, 'B04 returned option')
        self.assertIn('Colours', output, 'B04 heading shown')
        self.assertIn('1. Red', output, 'B04 option 1 shown')
        self.assertIn('2. Green', output, 'B04 option 2 shown')
        self.assertIn('3. Blue', output, 'B04 option 3 shown')

        # B05 - Number out of range
        actual, output = self.callWithInput(DesertRide.choose_from_menu, '4\n2',
                                            heading, options, prompt, error_msg)
        self.assertEqual('Green', actual, 'B05 returned option')
        self.assertEqual(1, output.count(error_msg), 'B05 error message printed once')

        # B06 - Not a number
        actual, output = self.callWithInput(DesertRide.choose_from_menu, 'abc\n2',
                                            heading, options, prompt, error_msg)
        self.assertEqual('Green', actual, 'B06 returned option')
        self.assertEqual(1, output.count(error_msg), 'B06 error message printed once')

    def testAskNumber(self):
        prompt = 'Enter: '
        low = 5
        high = 15
        error_msg = 'Invalid number.'

        # B07 - Number in range
        actual, output = self.callWithInput(DesertRide.ask_number, '10',
                                            prompt, low, high, error_msg)
        self.assertEqual(10, actual, 'B07 returned number')
        self.assertIsInstance(actual, int, 'B07 returned an integer')

        # B08 - Number below range
        actual, output = self.callWithInput(DesertRide.ask_number, '2\n10',
                                            prompt, low, high, error_msg)
        self.assertEqual(10, actual, 'B08 returned number')
        self.assertEqual(1, output.count(error_msg), 'B08 error message printed once')

        # B09 - Number above range
        actual, output = self.callWithInput(DesertRide.ask_number, '20\n10',
                                            prompt, low, high, error_msg)
        self.assertEqual(10, actual, 'B09 returned number')
        self.assertEqual(1, output.count(error_msg), 'B09 error message printed once')

        # B10 - Not a number
        actual, output = self.callWithInput(DesertRide.ask_number, 'abc\n10',
                                            prompt, low, high, error_msg)
        self.assertEqual(10, actual, 'B10 returned number')
        self.assertEqual(1, output.count(error_msg), 'B10 error message printed once')
    
    def testAskYesNo(self):
        question = 'Ok? '

        # B11 - Valid - yes
        actual, output = self.callWithInput(DesertRide.ask_yes_no, 'yes', question)
        self.assertEqual(True, actual, 'B11 returned answer')

        # B12 - Valid - no
        actual, output = self.callWithInput(DesertRide.ask_yes_no, 'no', question)
        self.assertEqual(False, actual, 'B12 returned answer')

        # B13 - Yes with capitals and spaces
        actual, output = self.callWithInput(DesertRide.ask_yes_no, '  YES ', question)
        self.assertEqual(True, actual, 'B13 returned answer')

        # B14 - Other answer
        actual, output = self.callWithInput(DesertRide.ask_yes_no, 'maybe\nno', question)
        self.assertEqual(False, actual, 'B14 returned answer')
        self.assertEqual(1, output.count('Please enter yes or no.'), 'B14 error message printed once')

    def testGetJourneyType(self):
        # B15 - Airport Transfer
        actual, output = self.callWithInput(DesertRide.get_journey_type, '1')
        self.assertEqual('Airport Transfer', actual, 'B15 returned journey type')

        # B16 - City Tour
        actual, output = self.callWithInput(DesertRide.get_journey_type, '2')
        self.assertEqual('City Tour', actual, 'B16 returned journey type')

        # B17 - Business Travel
        actual, output = self.callWithInput(DesertRide.get_journey_type, '3')
        self.assertEqual('Business Travel', actual, 'B17 returned journey type')

        # B18 - Community Transport
        actual, output = self.callWithInput(DesertRide.get_journey_type, '4')
        self.assertEqual('Community Transport', actual, 'B18 returned journey type')

        # B19 - Invalid journey entry
        actual, output = self.callWithInput(DesertRide.get_journey_type, '5\n1')
        self.assertEqual('Airport Transfer', actual, 'B19 returned journey type')
        self.assertEqual(1, output.count('Enter a valid journey type.'),
                         'B19 error message printed once')

    def testGetPassengerCount(self):
        error_msg = 'Enter a valid passenger count.'

        # B20 - Valid count
        actual, output = self.callWithInput(DesertRide.get_passenger_count, '6')
        self.assertEqual(6, actual, 'B20 returned count')
        self.assertIsInstance(actual, int, 'B20 returned an integer')

        # B21 - Not a number
        actual, output = self.callWithInput(DesertRide.get_passenger_count, 'abc\n6')
        self.assertEqual(6, actual, 'B21 returned count')
        self.assertEqual(1, output.count(error_msg), 'B21 error message printed once')

        # B22 - Just below lowest count
        actual, output = self.callWithInput(DesertRide.get_passenger_count, '0\n6')
        self.assertEqual(6, actual, 'B22 returned count')
        self.assertEqual(1, output.count(error_msg), 'B22 error message printed once')

        # B23 - Lowest valid count
        actual, output = self.callWithInput(DesertRide.get_passenger_count, '1')
        self.assertEqual(1, actual, 'B23 returned count')

        # B24 - Just above lowest count
        actual, output = self.callWithInput(DesertRide.get_passenger_count, '2')
        self.assertEqual(2, actual, 'B24 returned count')

        # B25 - Just below highest count
        actual, output = self.callWithInput(DesertRide.get_passenger_count, '11')
        self.assertEqual(11, actual, 'B25 returned count')

        # B26 - Highest valid count
        actual, output = self.callWithInput(DesertRide.get_passenger_count, '12')
        self.assertEqual(12, actual, 'B26 returned count')

        # B27 - Just above highest count
        actual, output = self.callWithInput(DesertRide.get_passenger_count, '13\n6')
        self.assertEqual(6, actual, 'B27 returned count')
        self.assertEqual(1, output.count(error_msg), 'B27 error message printed once')
        
if __name__ == '__main__':
    unittest.main()