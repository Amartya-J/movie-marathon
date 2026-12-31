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


def valid_spots(chart, size):
    """Return starting seats with an open neighbor on either side or a wall."""
    valid = []
    for group in all_spots(chart, size):
        row, seat = group[0]
        line = chart[row - 1]
        left = seat == 1 or line[seat - 2] == 'O'
        right = seat + size - 1 == len(line) or line[seat + size - 1] == 'O'
        if left and right:
            valid.append((row, seat))
    return valid


def distance(chart, spot, size):
    row, seat = spot
    middle_row = (len(chart) + 1) / 2
    middle_seat = (len(chart[row - 1]) + 1) / 2
    middle_group = seat + (size - 1) / 2
    return abs(row - middle_row) + abs(middle_group - middle_seat)


def best_spot(chart, size):
    spots = valid_spots(chart, size)
    if not spots:
        return None
    # Smaller distance wins, then larger row, then smaller seat.
    return min(spots, key=lambda p: (distance(chart, p, size), -p[0], p[1]))


def run_night(chart, events):
    return None


def marathon_plan(shows, size):
    return None
