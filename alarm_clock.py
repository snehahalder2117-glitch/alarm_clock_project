import time
from datetime import datetime, timedelta

try:
    import winsound  # Windows only
except ImportError:
    winsound = None

SNOOZE_MINUTES = 5


def get_alarm_time():
    """Ask for HH:MM and return the next datetime with that time."""
    while True:
        text = input("Alarm time (HH:MM, 24-hour): ").strip()
        try:
            t = datetime.strptime(text, "%H:%M").time()
        except ValueError:
            print("Invalid format. Example: 07:30 or 18:45")
            continue
        alarm = datetime.combine(datetime.now().date(), t)
        if alarm <= datetime.now():  # time already passed today -> tomorrow
            alarm += timedelta(days=1)
        return alarm


def setup_alarms():
    alarms = []
    while True:
        alarms.append(get_alarm_time())
        again = input("Add another alarm? (y/n): ").strip().lower()
        if again != "y":
            break
    return sorted(alarms)


def ring(alarm):
    print(f"\n\n⏰ WAKE UP! Alarm for {alarm.strftime('%H:%M')} is ringing!")
    for _ in range(5):
        if winsound:
            winsound.Beep(1000, 500)  # frequency, duration (ms)
        else:
            print("\a", end="", flush=True)  # terminal bell fallback
            time.sleep(0.5)


def show_countdown(alarm):
    remaining = max(0, int((alarm - datetime.now()).total_seconds()))
    h, rest = divmod(remaining, 3600)
    m, s = divmod(rest, 60)
    print(f"\rNext alarm {alarm.strftime('%H:%M')} in {h:02}:{m:02}:{s:02}   ",
          end="", flush=True)


def main():
    try:
        alarms = setup_alarms()
        print("\nAlarms set:", ", ".join(a.strftime("%H:%M") for a in alarms))
        print("Press Ctrl+C to cancel.\n")

        while alarms:
            nxt = alarms[0]
            if datetime.now() >= nxt:
                alarms.pop(0)
                ring(nxt)
                choice = input(f"Snooze for {SNOOZE_MINUTES} min? (y/n): ").strip().lower()
                if choice == "y":
                    snooze_time = datetime.now() + timedelta(minutes=SNOOZE_MINUTES)
                    alarms.append(snooze_time)
                    alarms.sort()
                    print(f"Snoozed until {snooze_time.strftime('%H:%M')}")
                continue
            show_countdown(nxt)
            time.sleep(1)
        print("\nAll alarms finished. Goodbye!")
    except KeyboardInterrupt:
        print("\nAlarm cancelled.")


if __name__ == "__main__":
    main()
