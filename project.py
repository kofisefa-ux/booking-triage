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

    booked_slots = []
    try:
        with open("booking.psv", "r", encoding="utf-8") as file:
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

    if slot.lower() in booked_slots:
        print("Error: that time slot is already booked.")
        return

    with open("booking.psv", "a", encoding="utf-8") as file:
        file.write(f"{name}|{service}|{slot}\n")

    print("Saved booking.")



if __name__ == "__main__":
    main()