"""Optional ticket counter with seat labels and a saved event log."""
import json
from pathlib import Path
from theater import run_night

SAVE_FILE = Path(__file__).with_name('bookings.json')


def seat_label(spot):
    row, seat = spot
    letters = ''
    while seat:
        seat, remainder = divmod(seat - 1, 26)
        letters = chr(65 + remainder) + letters
    return str(row) + letters


def load_events(path):
    if path.exists():
        return json.loads(path.read_text())
    return []


def save_events(path, events):
    path.write_text(json.dumps(events, indent=2))


def show_night(chart, events):
    final_chart, seated, waiting = run_night(chart, events)
    print('\n          SCREEN')
    print('    ' + ' '.join(seat_label((1, i))[1:] for i in range(1, max(map(len, chart), default=0) + 1)))
    for row, seats in enumerate(final_chart, 1):
        print(f'{row:>2}  ' + ' '.join(seats))
    print('O = open, X = occupied')
    print('Bookings:', ', '.join(f'{name}: {seat_label(spot)}' for name, spot in seated.items()) or 'None')
    print('Waitlist:', ', '.join(waiting) or 'None')
    return seated, waiting


def main():
    from data import CHART
    events = load_events(SAVE_FILE)
    while True:
        seated, waiting = show_night(CHART, events)
        choice = input('\n1. Book  2. Cancel  3. Quit: ').strip()
        if choice == '3':
            break
        if choice not in ('1', '2'):
            print('Choose 1, 2 or 3.')
            continue
        name = input('Group name: ').strip()
        if not name:
            print('Enter a name.')
            continue
        if choice == '1':
            if name in seated or name in waiting:
                print('That group already exists.')
                continue
            try:
                size = int(input('Group size: '))
                if size < 1:
                    raise ValueError
            except ValueError:
                print('Enter a positive whole number.')
                continue
            events.append(['book', name, size])
        else:
            if name not in seated and name not in waiting:
                print('No group with that name.')
                continue
            events.append(['cancel', name])
        save_events(SAVE_FILE, events)


if __name__ == '__main__':
    main()
