from pathlib import Path


def validate_booking_input(name, service, slot):
    clean_name = name.strip()
    clean_service = service.strip()
    clean_slot = slot.strip()
    if clean_name == "" or clean_service == "" or clean_slot == "":
        return False

    if "|" in clean_name or "|" in clean_service or "|" in clean_slot:
        return False
    return True

def main():
    name = input("Name: ").strip()
    service = input("Service: ").strip()
    slot = input("Time slot (e.g. 2026-12-22 14:00): ").strip()

    if not validate_booking_input(name, service, slot):
        print("Error: Fields cannot be empty or contain '|'. Please try again.")
        return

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
                if i == 0 and parts == ["name", "service", "slot"]:
                    continue
                if len(parts) == 3:
                    booked_slots.append(parts[2].lower())
    except FileNotFoundError:
        pass
    return booked_slots

def save_booking(name, service, slot, filename="booking.psv"):
    clean_name = name.strip().capitalize()
    clean_service = service.strip().capitalize()
    clean_slot = slot.strip().capitalize()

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