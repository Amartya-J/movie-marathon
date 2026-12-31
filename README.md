# Starlight Theater — Movie Marathon

A Python ticket-counter and seating optimizer for a New Year's Eve movie marathon. Built from the Code2College winter-break assessment starter with AI-assisted development.

## Features

- Find open seats and every contiguous seating option for a group.
- Rank seats by distance from the center while respecting the empty-neighbor rule.
- Process bookings, cancellations, and the waitlist without modifying the original seating chart.
- Plan seats across multiple movies while minimizing moves first and total distance second.
- Use an interactive terminal ticket counter with ticket-style seat labels and persistent bookings.

## Getting started

Python 3 is the only requirement. No third-party packages are needed.

```bash
git clone https://github.com/Amartya-J/movie-marathon.git
cd movie-marathon
python check.py
python extra_tests.py
python ticket_counter.py
```

The ticket counter displays the theater, accepts bookings and cancellations, and automatically saves events to a local `bookings.json` file. Delete that file to reset the counter.

## How the five levels work

| Level | Function | Approach |
| --- | --- | --- |
| 1 | `open_seats` | Loop through each row and seat, collecting open coordinates. |
| 2 | `all_spots` | Slide a window of the requested size through each row. |
| 3 | `best_spot` | Filter by available space on both sides and rank by center distance, then back row, then left seat. |
| 4 | `run_night` | Track groups and their sizes, update a copy of the chart, and retry waiting groups after cancellations. |
| 5 | `marathon_plan` | Use dynamic programming to retain the best path ending at each valid spot for each show. |

### Why dynamic programming?

Choosing the closest seat independently at each showing may cause unnecessary moves. Instead, the planner compares every valid current spot against the best paths from the previous show. Each path is scored by a pair: number of moves and accumulated distance. Python compares those values in order, so minimizing moves always comes first.

For the supplied two-person example, the optimal path is:

```text
7:00 PM   (2, 5)
9:30 PM   (2, 2)
12:00 AM  (2, 2)
2:30 AM   (2, 2)
```

That requires one move instead of three.

## Project files

| File | Purpose |
| --- | --- |
| `theater.py` | Five core assessment levels and shared helpers |
| `data.py` | Original sample charts, events and showtimes |
| `check.py` | Original assessment checker |
| `extra_tests.py` | Seven additional edge-case tests, with explanations |
| `ticket_counter.py` | Interactive booking menu, seat labels and JSON persistence |

## Tests

Additional tests cover an empty theater, invalid group sizes, wall seating, waitlist cancellation, an empty marathon, distance tie-breaking, and minimizing moves over distance.

Coordinates are one-based: `(3, 2)` means row 3, seat B. The chart uses `O` for open seats and `X` for occupied seats.

The original Code2College checker and test data are unchanged. Core levels were imported in separate commits from the previously prepared implementation.
