# booking-triage

> A lightweight Python CLI booking tracker that validates input, prevents double-booked time slots, persists records in a pipe-delimited file (`booking.psv`), and includes automated `pytest` coverage.

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/Tested%20with-pytest-0A9EDC?logo=pytest&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green.svg)

---

## Features

- **Input Validation:** Rejects empty or whitespace-only fields and blocks `|` characters to protect file delimiters.
- **Duplicate Slot Detection:** Checks existing bookings case-insensitively and ignores surrounding whitespace before saving.
- **Safe File Persistence:** Appends new entries to `booking.psv` and automatically detects missing trailing newlines so rows never merge.
- **Header & Blank-Line Tolerant:** Cleanly skips empty lines and an optional `Name | Service | Slot` header row when reading.
- **Unit Tested:** Core logic is separated into pure, testable helper functions verified with `pytest` and `tmp_path` (leaving real bookings untouched).

---

## Project Structure

```text
booking-triage/
├── project.py        # CLI entry point and booking helper functions
├── test_project.py   # pytest unit tests using isolated temp files
├── booking.psv       # Pipe-delimited persistent booking storage
└── README.md         # Project documentation