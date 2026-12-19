def main():
    name = input("Name: ").strip()
    service = input("Service: ").strip()
    slot = input("Time slot (e.g. 2026-12-22 14:00): ").strip()

    if name == "" or service == "" or slot == "":
        print("Error: all fields are required.")
        return

    with open("booking.txt", "a") as file:
        file.write(f"{name} | {service} | {slot}\n")


    print("Saved booking.")


if __name__ == "__main__":
    main()