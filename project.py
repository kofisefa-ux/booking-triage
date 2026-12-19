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


    print("Saved booking.")


if __name__ == "__main__":
    main()