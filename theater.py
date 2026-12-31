"""Seat selection and booking for a New Year's Eve movie marathon."""


def open_seats(chart):
    seats = []
    for row, line in enumerate(chart, 1):
        for seat, status in enumerate(line, 1):
            if status == 'O':
                seats.append((row, seat))
    return seats


def all_spots(chart, size):
    return None


def best_spot(chart, size):
    return None


def run_night(chart, events):
    return None


def marathon_plan(shows, size):
    return None
