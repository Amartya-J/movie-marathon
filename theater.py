"""Seat selection and booking for a New Year's Eve movie marathon."""


def open_seats(chart):
    seats = []
    for row, line in enumerate(chart, 1):
        for seat, status in enumerate(line, 1):
            if status == 'O':
                seats.append((row, seat))
    return seats


def all_spots(chart, size):
    spots = []
    if size <= 0:
        return spots
    for row, line in enumerate(chart, 1):
        for start in range(len(line) - size + 1):
            if line[start:start + size] == 'O' * size:
                spots.append([(row, seat + 1) for seat in range(start, start + size)])
    return spots


def best_spot(chart, size):
    return None


def run_night(chart, events):
    return None


def marathon_plan(shows, size):
    return None
