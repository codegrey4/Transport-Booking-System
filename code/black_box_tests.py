import io
import os
import sys
import unittest
import DesertRide

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class TestBlackBox(unittest.TestCase):
    def setUp(self):
        self.tempFile = os.path.join(BASE_DIR, 'heading_only.csv')
        self.summaryFile = os.path.join(BASE_DIR, 'temp_summary.txt')
        self.bookingFile = os.path.join(BASE_DIR, 'booking_summary.txt')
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
        for file in (self.tempFile, self.summaryFile, self.bookingFile):
            if os.path.exists(file):
                os.remove(file)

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
    
    def testGetRequirements(self):
        # B28 - All requirements yes
        actual, output = self.callWithInput(DesertRide.get_requirements,
                                            '1\n4\nyes\nyes\nyes')
        self.assertEqual(['Airport Transfer', 4, True, True, True], actual,
                         'B28 returned requirements')

        # B29 - All requirements no
        actual, output = self.callWithInput(DesertRide.get_requirements,
                                            '2\n12\nno\nno\nno')
        self.assertEqual(['City Tour', 12, False, False, False], actual,
                         'B29 returned requirements')

        # B30 - Mixed requirements
        actual, output = self.callWithInput(DesertRide.get_requirements,
                                            '3\n7\nyes\nno\nyes')
        self.assertEqual(['Business Travel', 7, True, False, True], actual,
                         'B30 returned requirements')

    def testFindSuitableVehicles(self):
        vehicles = self.vehicles

        # B31 - Passenger count only
        actual = DesertRide.find_suitable_vehicles(vehicles, 6, False, False, False)
        self.assertEqual([vehicles[2], vehicles[3], vehicles[4]], actual,
                         'B31 suitable vehicles')

        # B32 - One feature required
        actual = DesertRide.find_suitable_vehicles(vehicles, 1, False, True, False)
        self.assertEqual([vehicles[1], vehicles[3], vehicles[4]], actual,
                         'B32 suitable vehicles')

        # B33 - Several features required
        actual = DesertRide.find_suitable_vehicles(vehicles, 6, True, True, True)
        self.assertEqual([vehicles[3]], actual, 'B33 suitable vehicles')

        # B34 - No vehicle matches
        actual = DesertRide.find_suitable_vehicles(vehicles, 12, True, False, False)
        self.assertEqual([], actual, 'B34 suitable vehicles')

        # B35 - Empty vehicle list
        actual = DesertRide.find_suitable_vehicles([], 1, False, False, False)
        self.assertEqual([], actual, 'B35 suitable vehicles')

    def testDisplayVehicles(self):
        # B36 - List of vehicles
        suitableVehicles = [self.vehicles[0], self.vehicles[2]]
        actual, output = self.callWithInput(DesertRide.display_vehicles, '',
                                            suitableVehicles)
        self.assertEqual(None, actual, 'B36 returns nothing')
        self.assertIn('Suitable vehicles', output, 'B36 heading shown')
        firstRow = [line.split() for line in output.splitlines() if 'Creek Compact' in line]
        secondRow = [line.split() for line in output.splitlines() if 'Desert SUV' in line]
        self.assertEqual([['1', 'Creek', 'Compact', '4', '45.00']], firstRow, 'B36 first row')
        self.assertEqual([['2', 'Desert', 'SUV', '7', '85.00']], secondRow, 'B36 second row')

        # B37 - Empty list
        actual, output = self.callWithInput(DesertRide.display_vehicles, '', [])
        self.assertEqual(None, actual, 'B37 returns nothing')
        self.assertEqual('No vehicle meets your requirements.', output.strip(),
                         'B37 message shown')

    def testGetVehicleChoice(self):
        testList = [self.vehicles[0], self.vehicles[2], self.vehicles[3]]
        error_msg = 'Enter a valid number'

        # B38 - Valid vehicle number
        actual, output = self.callWithInput(DesertRide.get_vehicle_choice, '2', testList)
        self.assertEqual(self.vehicles[2], actual, 'B38 returned vehicle')

        # B39 - Number out of range
        actual, output = self.callWithInput(DesertRide.get_vehicle_choice, '4\n2', testList)
        self.assertEqual(self.vehicles[2], actual, 'B39 returned vehicle')
        self.assertEqual(1, output.count(error_msg), 'B39 error message printed once')

        # B40 - Not a number
        actual, output = self.callWithInput(DesertRide.get_vehicle_choice, 'abc\n2', testList)
        self.assertEqual(self.vehicles[2], actual, 'B40 returned vehicle')
        self.assertEqual(1, output.count(error_msg), 'B40 error message printed once')

        # B41 - Empty list
        actual, output = self.callWithInput(DesertRide.get_vehicle_choice, '1', [])
        self.assertEqual(None, actual, 'B41 returned vehicle')

    def testGetDuration(self):
        error_msg = 'Enter a valid duration.'

        # B42 - Valid duration
        actual, output = self.callWithInput(DesertRide.get_duration, '4')
        self.assertEqual(4, actual, 'B42 returned duration')
        self.assertIsInstance(actual, int, 'B42 returned an integer')

        # B43 - Not a number
        actual, output = self.callWithInput(DesertRide.get_duration, 'abc\n4')
        self.assertEqual(4, actual, 'B43 returned duration')
        self.assertEqual(1, output.count(error_msg), 'B43 error message printed once')

        # B44 - Just below lowest duration
        actual, output = self.callWithInput(DesertRide.get_duration, '0\n4')
        self.assertEqual(4, actual, 'B44 returned duration')
        self.assertEqual(1, output.count(error_msg), 'B44 error message printed once')

        # B45 - Lowest valid duration
        actual, output = self.callWithInput(DesertRide.get_duration, '1')
        self.assertEqual(1, actual, 'B45 returned duration')

        # B46 - Just above lowest duration
        actual, output = self.callWithInput(DesertRide.get_duration, '2')
        self.assertEqual(2, actual, 'B46 returned duration')

        # B47 - Just below highest duration
        actual, output = self.callWithInput(DesertRide.get_duration, '7')
        self.assertEqual(7, actual, 'B47 returned duration')

        # B48 - Highest valid duration
        actual, output = self.callWithInput(DesertRide.get_duration, '8')
        self.assertEqual(8, actual, 'B48 returned duration')

        # B49 - Just above highest duration
        actual, output = self.callWithInput(DesertRide.get_duration, '9\n4')
        self.assertEqual(4, actual, 'B49 returned duration')
        self.assertEqual(1, output.count(error_msg), 'B49 error message printed once')

    def testGetCustomerCategory(self):
        # B50 - Student
        actual, output = self.callWithInput(DesertRide.get_customer_category, '1')
        self.assertEqual('Student', actual, 'B50 returned category')

        # B51 - Community Organisation
        actual, output = self.callWithInput(DesertRide.get_customer_category, '2')
        self.assertEqual('Community Organisation', actual, 'B51 returned category')

        # B52 - Curtin Staff
        actual, output = self.callWithInput(DesertRide.get_customer_category, '3')
        self.assertEqual('Curtin Staff', actual, 'B52 returned category')

        # B53 - Visitor or Commercial
        actual, output = self.callWithInput(DesertRide.get_customer_category, '4')
        self.assertEqual('Visitor or Commercial', actual, 'B53 returned category')

        # B54 - Invalid category entry
        actual, output = self.callWithInput(DesertRide.get_customer_category, '5\n1')
        self.assertEqual('Student', actual, 'B54 returned category')
        self.assertEqual(1, output.count('Enter a valid category.'),
                         'B54 error message printed once')

    def testGetServiceFee(self):
        # B55 - Airport Transfer fee
        self.assertEqual(25.0, DesertRide.get_service_fee('Airport Transfer'), 'B55 fee')

        # B56 - City Tour fee
        self.assertEqual(40.0, DesertRide.get_service_fee('City Tour'), 'B56 fee')

        # B57 - Business Travel fee
        self.assertEqual(15.0, DesertRide.get_service_fee('Business Travel'), 'B57 fee')

        # B58 - Community Transport fee
        self.assertEqual(30.0, DesertRide.get_service_fee('Community Transport'), 'B58 fee')

        # B59 - Unknown journey type
        self.assertEqual(None, DesertRide.get_service_fee('Helicopter Tour'), 'B59 fee')

    def testGetDiscount(self):
        # B60 - Student discount
        self.assertEqual(20.5, DesertRide.get_discount('Student'), 'B60 discount')

        # B61 - Community Organisation discount
        self.assertEqual(10.5, DesertRide.get_discount('Community Organisation'),
                         'B61 discount')

        # B62 - Curtin Staff discount
        self.assertEqual(5.0, DesertRide.get_discount('Curtin Staff'), 'B62 discount')

        # B63 - Visitor or Commercial discount
        self.assertEqual(0.0, DesertRide.get_discount('Visitor or Commercial'), 'B63 discount')

        # B64 - Unknown category
        self.assertEqual(None, DesertRide.get_discount('Alumni'), 'B64 discount')

    def testGetBookingDetails(self):
        # B65 - Weekend booking
        actual, output = self.callWithInput(DesertRide.get_booking_details, '3\n1\nyes')
        self.assertEqual((3, 'Student', True), actual, 'B65 returned booking details')

        # B66 - Weekday booking
        actual, output = self.callWithInput(DesertRide.get_booking_details, '8\n4\nno')
        self.assertEqual((8, 'Visitor or Commercial', False), actual,
                         'B66 returned booking details')

    def testCalculateEstimate(self):
        # B67 - Weekday with discount
        actual = DesertRide.calculate_estimate(45.0, 3, 15.0, 5.0, False)
        self.assertAlmostEqual(142.5, actual, delta=0.001, msg='B67 total')

        # B68 - Weekend with discount (Desert SUV example)
        actual = DesertRide.calculate_estimate(85.0, 2, 25.0, 20.5, True)
        self.assertAlmostEqual(170.53, actual, delta=0.001, msg='B68 total')

        # B69 - Weekday with no discount
        actual = DesertRide.calculate_estimate(70.0, 4, 40.0, 0.0, False)
        self.assertAlmostEqual(320.0, actual, delta=0.001, msg='B69 total')

        # B70 - Weekend with no discount
        actual = DesertRide.calculate_estimate(110.0, 1, 30.0, 0.0, True)
        self.assertAlmostEqual(154.0, actual, delta=0.001, msg='B70 total')

    def testBookingSummary(self):
        # B71 - Summary for a weekend booking
        expected = ('----------------------------\n'
                    'Booking summary\n'
                    '----------------------------\n'
                    'Vehicle: Desert SUV\n'
                    'Journey Type: Airport Transfer\n'
                    'Duration: 2 hours\n'
                    'Customer Category: Student\n'
                    'Weekend Booking: Yes\n'
                    'Total fare: $170.53\n')
        actual = DesertRide.booking_summary('Desert SUV', 'Airport Transfer', 2,
                                            'Student', True, 170.53)
        self.assertEqual(expected, actual, 'B71 summary text')

        # B72 - Summary for a weekday booking
        expected = ('----------------------------\n'
                    'Booking summary\n'
                    '----------------------------\n'
                    'Vehicle: Creek Compact\n'
                    'Journey Type: Business Travel\n'
                    'Duration: 3 hours\n'
                    'Customer Category: Curtin Staff\n'
                    'Weekend Booking: No\n'
                    'Total fare: $142.50\n')
        actual = DesertRide.booking_summary('Creek Compact', 'Business Travel', 3,
                                            'Curtin Staff', False, 142.5)
        self.assertEqual(expected, actual, 'B72 summary text')

    def testSaveSummary(self):
        summary = 'Booking summary\nTotal fare: $50.00\n'

        # B73 - Write a new file
        actual = DesertRide.save_summary(summary, self.summaryFile)
        self.assertEqual(True, actual, 'B73 returned result')
        with open(self.summaryFile, 'r') as file:
            content = file.read()
        self.assertEqual(summary, content, 'B73 file content')
        os.remove(self.summaryFile)

        # B74 - Overwrite an existing file
        with open(self.summaryFile, 'w') as file:
            file.write('old text')
        actual = DesertRide.save_summary(summary, self.summaryFile)
        self.assertEqual(True, actual, 'B74 returned result')
        with open(self.summaryFile, 'r') as file:
            content = file.read()
        self.assertEqual(summary, content, 'B74 file content')

        # B75 - Path that cannot be written
        badFile = os.path.join(BASE_DIR, 'no_such_folder', 'summary.txt')
        actual = DesertRide.save_summary('Booking summary\n', badFile)
        self.assertEqual(False, actual, 'B75 returned result')
        self.assertEqual(False, os.path.exists(badFile), 'B75 file not created')

    def testMain(self):
        # B76 - Complete booking
        if os.path.exists(self.bookingFile):
            os.remove(self.bookingFile)
        expected = ('----------------------------\n'
                    'Booking summary\n'
                    '----------------------------\n'
                    'Vehicle: Desert SUV\n'
                    'Journey Type: Airport Transfer\n'
                    'Duration: 2 hours\n'
                    'Customer Category: Student\n'
                    'Weekend Booking: Yes\n'
                    'Total fare: $170.53\n')
        actual, output = self.callWithInput(DesertRide.main,
                                            '1\n7\nyes\nno\nyes\n1\n2\n1\nyes')
        self.assertIn('Desert SUV', output, 'B76 Desert SUV listed')
        self.assertIn('Palm People Mover', output, 'B76 Palm People Mover listed')
        self.assertIn(expected, output, 'B76 summary shown')
        self.assertIn('saved', output, 'B76 saved message shown')
        with open(self.bookingFile, 'r') as file:
            content = file.read()
        self.assertEqual(expected, content, 'B76 file content')
        os.remove(self.bookingFile)

        # B77 - No suitable vehicle
        if os.path.exists(self.bookingFile):
            os.remove(self.bookingFile)
        actual, output = self.callWithInput(DesertRide.main, '1\n12\nyes\nno\nno')
        self.assertIn('No vehicle meets your requirements.', output, 'B77 message shown')
        self.assertNotIn('Choose a vehicle', output, 'B77 vehicle not asked')
        self.assertEqual(False, os.path.exists(self.bookingFile), 'B77 file not created')


if __name__ == '__main__':
    unittest.main()