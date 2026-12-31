"""Extra edge cases for the theater functions. Run: python extra_tests.py"""
import unittest
from theater import open_seats, all_spots, best_spot, run_night, marathon_plan


class ExtraTests(unittest.TestCase):
    def test_empty_theater(self):
        # An empty chart must not crash.
        self.assertEqual(open_seats([]), [])
        self.assertIsNone(best_spot([], 1))

    def test_invalid_group_size(self):
        # A group with zero or fewer people should not create fake seats.
        self.assertEqual(all_spots(['OO'], 0), [])
        self.assertEqual(all_spots(['OO'], -1), [])

    def test_wall_counts_as_space(self):
        # A group can fill an entire open row.
        self.assertEqual(best_spot(['OO'], 2), (1, 1))

    def test_waitlist_cancellation(self):
        # Cancelling a waiting group must not affect existing bookings.
        chart = ['OO']
        events = [('book', 'A', 2), ('book', 'B', 2), ('cancel', 'B')]
        self.assertEqual(run_night(chart, events), (['XX'], {'A': (1, 1)}, []))
        self.assertEqual(chart, ['OO'])

    def test_no_shows(self):
        # No shows require no seats or moves.
        self.assertEqual(marathon_plan([], 1), [])

    def test_distance_breaks_marathon_tie(self):
        # Two plans with zero moves: the center seat should win.
        shows = [('1', ['OOOOO']), ('2', ['OOOOO'])]
        self.assertEqual(marathon_plan(shows, 1), [(1, 3), (1, 3)])

    def test_moves_beat_distance(self):
        # A shared seat beats closer seats that would require moving.
        shows = [('1', ['OOOOOOO']), ('2', ['OOXXXXX'])]
        self.assertEqual(marathon_plan(shows, 1), [(1, 1), (1, 1)])


if __name__ == '__main__':
    unittest.main()
