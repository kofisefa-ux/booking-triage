def main():
    name = input("Name: ").strip()
    service = input("Service: ").strip()
    slot = input("Time slot (e.g. 2026-12-22 14:00): ").strip()

    if name == "" or service == "" or slot == "":
        print("Error: all fields are required.")
        return

    booked_slots = []
    with open("booking.txt") as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
        parts = line.split(" | ")
        if len(parts) == 3:
            booked_slots.append(parts[2].strip().lower())
    if slot.lower() in booked_slots:
        print("Error: that time slot is already booked.")
        return

    with open("booking.txt", "a") as file:
        file.write(f"{name} | {service} | {slot}\n")

    if not validate_booking_input(name, service, slot):
        print("Error: Fields cannot be empty or contain '|'. Please try again.")

    print("Saved booking.")


def validate_booking_input(name, service,slot):
    clean_name = name.strip()
    clean_service = service.strip()
    clean_slot = slot.strip()
    if clean_name == "" or clean_service == "" or clean_slot == "":
        return False

    if "|" in clean_name or "|" in clean_service or "|" in clean_slot:
        return False
    return True



if __name__ == "__main__":
    main()