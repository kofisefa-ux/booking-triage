import re
import sys
from datetime import datetime
from pathlib import Path

def main():
    name = input("Name: ").strip()
    service = input("Service: ").strip()
    day = input("Day (e.g. January 5th, 2027): ").strip()
    time = input("Time (e.g. 2:00pm): ").strip()

    if not validate_booking_input(name, service):
        sys.exit("Error: Name and service allow only letters, numbers, spaces and '-'.")

    slot = parse_slot(day, time)
    if slot is None:
        sys.exit("Error: Use a date like January 5th, 2027 and a time like 2:00pm.")

    if not is_slot_available(slot, get_booked_slots()):
        sys.exit("Error: that time slot is already booked.")

    save_booking(name, service, slot)
    print("Saved booking.")

def has_only(text, symbols):
    has_content = any(c.isalnum() for c in text)
    all_allowed = all(c.isalnum() or c in symbols for c in text)
    return has_content and all_allowed


def validate_booking_input(name, service):
    return has_only(name.strip(), " -") and has_only(service.strip(), " -")


def parse_slot(day, time):
    """Turn a day and time into 'YYYY-MM-DD HH:MM', or None if invalid."""
    # "5th January, 2027" -> "5 January 2027"
    day = re.sub(r"(\d)(st|nd|rd|th)\b", r"\1", day, flags=re.IGNORECASE)
    day = " ".join(day.replace(",", " ").split())
    # "2:00 pm" -> "2:00pm"
    time = time.replace(" ", "")

    for day_format in ("%B %d %Y", "%d %B %Y"):
        for time_format in ("%I:%M%p", "%I%p"):
            try:
                moment = datetime.strptime(
                    f"{day} {time}", f"{day_format} {time_format}"
                )
            except ValueError:
                continue
            return moment.strftime("%Y-%m-%d %H:%M")
    return None


def is_slot_available(slot, booked_slots):
    clean_slot = slot.strip().lower()
    normalized_slots = {s.strip().lower() for s in booked_slots}
    return clean_slot not in normalized_slots


def get_booked_slots(filename="booking.psv"):
    booked_slots = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for i, line in enumerate(file):
                line = line.strip()
                if not line:
                    continue
                parts = [p.strip() for p in line.split("|")]
                if i == 0 and [p.lower() for p in parts] == ["name", "service", "slot"]:
                    continue
                if len(parts) == 3:
                    booked_slots.append(parts[2].lower())
    except FileNotFoundError:
        pass
    return booked_slots


def save_booking(name, service, slot, filename="booking.psv"):
    clean_name = name.strip()
    clean_service = service.strip()
    clean_slot = slot.strip()

    path = Path(filename)
    needs_leading_newline = False

    if path.exists() and path.stat().st_size > 0:
        with path.open("rb") as file:
            file.seek(-1, 2)
            needs_leading_newline = file.read(1) != b"\n"

    prefix = "\n" if needs_leading_newline else ""
    with path.open("a", encoding="utf-8") as file:
        file.write(f"{prefix}{clean_name} | {clean_service} | {clean_slot}\n")


if __name__ == "__main__":
    main()