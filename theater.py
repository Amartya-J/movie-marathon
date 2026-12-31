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
    final_chart = chart[:]
    seated = {}
    sizes = {}
    waiting = []

    def mark(spot, size, status):
        row, seat = spot
        start = seat - 1
        line = final_chart[row - 1]
        final_chart[row - 1] = line[:start] + status * size + line[start + size:]

    def try_book(name, size):
        spot = best_spot(final_chart, size)
        if spot is None:
            return False
        mark(spot, size, 'X')
        seated[name] = spot
        sizes[name] = size
        return True

    for event in events:
        action, name = event[:2]
        if action == 'book':
            if name in seated or any(n == name for n, _ in waiting):
                continue
            size = event[2]
            if not try_book(name, size):
                waiting.append((name, size))
        elif action == 'cancel':
            if name in seated:
                mark(seated.pop(name), sizes.pop(name), 'O')
                # Try every waiting group, even if an earlier one cannot fit.
                remaining = []
                for waiting_name, size in waiting:
                    if not try_book(waiting_name, size):
                        remaining.append((waiting_name, size))
                waiting = remaining
            else:
                waiting = [(n, size) for n, size in waiting if n != name]
    return final_chart, seated, [name for name, _ in waiting]


def marathon_plan(shows, size):
    if not shows:
        return []
    # Each state stores (moves, total distance, path) for its last seat.
    states = {}
    for index, (_, chart) in enumerate(shows):
        spots = valid_spots(chart, size)
        if not spots:
            return None
        next_states = {}
        for spot in spots:
            d = distance(chart, spot, size)
            if index == 0:
                next_states[spot] = (0, d, [spot])
                continue
            options = []
            for previous, (moves, total, path) in states.items():
                options.append((moves + int(previous != spot), total + d, path + [spot]))
            next_states[spot] = min(options, key=lambda option: option[:2])
        states = next_states
    return min(states.values(), key=lambda option: option[:2])[2]
