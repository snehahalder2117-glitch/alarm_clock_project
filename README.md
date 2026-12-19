# ⏰ Python CLI Alarm Clock

A simple command-line alarm clock written in Python. Set one or more alarms, watch a live countdown, and snooze when the alarm rings. No third-party dependencies required.

## Features

- Set multiple alarms in a single session
- 24-hour `HH:MM` input with validation
- Automatically schedules for tomorrow if the time has already passed today
- Live countdown to the next alarm
- Snooze support (default: 5 minutes)
- Audible beeps on Windows (`winsound`), with a terminal bell fallback on macOS and Linux
- Cancel anytime with `Ctrl+C`

## Requirements

- Python 3.6+
- No external packages (uses only the standard library)

## Getting Started

1. Clone the repository:

   ```bash
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>
   ```

2. Run the script:

   ```bash
   python alarm_clock.py
   ```

   > Replace `alarm_clock.py` with the actual filename of your script.

## Usage

```text
Alarm time (HH:MM, 24-hour): 07:30
Add another alarm? (y/n): y
Alarm time (HH:MM, 24-hour): 18:45
Add another alarm? (y/n): n

Alarms set: 07:30, 18:45
Press Ctrl+C to cancel.

Next alarm 07:30 in 08:12:41
```

When an alarm rings, you'll be asked whether to snooze:

```text
⏰ WAKE UP! Alarm for 07:30 is ringing!
Snooze for 5 min? (y/n): y
Snoozed until 07:35
```

## Configuration

Change the snooze length by editing the constant at the top of the script:

```python
SNOOZE_MINUTES = 5
```

## How It Works

| Function | Purpose |
| --- | --- |
| `get_alarm_time()` | Prompts for `HH:MM` and returns the next matching datetime |
| `setup_alarms()` | Collects one or more alarms and sorts them |
| `ring(alarm)` | Plays 5 beeps and prints a wake-up message |
| `show_countdown(alarm)` | Displays a live countdown to the next alarm |
| `main()` | Runs the alarm loop, handles snooze and `Ctrl+C` |

## Platform Notes

- **Windows:** Uses `winsound.Beep` for audible tones.
- **macOS / Linux:** Falls back to the terminal bell (`\a`). Make sure your terminal's bell/sound is enabled.
- Keep the terminal window open and your computer awake while the alarm is running. Sleep mode will prevent the alarm from firing on time.

## Ideas for Improvement

- Custom alarm labels
- Configurable snooze duration at runtime
- Repeating (daily/weekday) alarms
- Cross-platform sound playback

## License

This project is licensed under the [MIT License](LICENSE). Update this section to match your chosen license.