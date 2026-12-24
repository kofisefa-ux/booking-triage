from pathlib import Path
import sys


def has_only(text, symbols):
    has_content = any(c.isalnum() for c in text)
    all_allowed = all(c.isalnum() or c in symbols for c in text)
    return has_content and all_allowed


def validate_booking_input(name, service, slot):
    return (
        has_only(name.strip(), " -")
        and has_only(service.strip(), " -")
        and has_only(slot.strip(), " -:,.")
    )


def main():
    name = input("Name: ").strip()
    service = input("Service: ").strip()
    slot = input("Time slot (e.g. January 5th, 2027. 2:00pm): ").strip()

    if not validate_booking_input(name, service, slot):
        sys.exit("Error: Fields cannot be empty. ENTER 'John doe, cleaning, 5th january, 2027. 2:00pm")

    booked_slots = get_booked_slots()

    if not is_slot_available(slot, booked_slots):
        print("Error: that time slot is already booked.")
        return

    save_booking(name, service, slot)
    print("Saved booking.")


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