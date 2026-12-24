#TEST IN TERMINAL WITH "pytest test_project.py"
from pathlib import Path

from project import (
    get_booked_slots,
    is_slot_available,
    parse_slot,
    save_booking,
    validate_booking_input,
)

def test_validate_booking_input():
    assert validate_booking_input("Kofi", "Pedicure") is True
    assert validate_booking_input("Ama-Serwaa", "Hair cut") is True
    assert validate_booking_input(" ", "Pedicure") is False
    assert validate_booking_input("Kofi|Bad", "Pedicure") is False
    assert validate_booking_input("Kofi", "Pedicure!") is False

def test_parse_slot():
    assert parse_slot("January 1st, 2027", "2:00pm") == "2027-01-01 14:00"
    assert parse_slot("1 january 2027", "2 PM") == "2027-01-01 14:00"
    assert parse_slot("February 30, 2027", "2:00pm") is None
    assert parse_slot("banana", "2:00pm") is None
    assert parse_slot("", "") is None

def test_is_slot_available():
    booked = ["2027-01-01 14:00"]
    assert is_slot_available("2027-01-01 15:00", booked) is True
    assert is_slot_available(" 2027-01-01 14:00 ", booked) is False
    assert is_slot_available("2027-01-01 14:00", [" 2027-01-01 14:00 "]) is False

def test_get_booked_slots_missing_and_populated(tmp_path: Path):
    booked_file = tmp_path / "booking.psv"
    assert get_booked_slots(str(booked_file)) == []

    booked_file.write_text(
        "Name | Service | Slot\n\n"
        "kofi | pedicure | 2027-01-01 14:00\n\n"
        "kwame | marketing | 2027-10-02 15:00\n",
        encoding="utf-8",
    )
    assert get_booked_slots(str(booked_file)) == [
        "2027-01-01 14:00",
        "2027-10-02 15:00",
    ]

def test_save_booking_appends_and_handles_missing_newline(tmp_path: Path):
    file_path = tmp_path / "booking.psv"
    file_path.write_text("kofi | pedicure | 2027-01-01 14:00", encoding="utf-8")

    save_booking(" ama ", " hair ", " 2027-01-01 16:00 ", filename=str(file_path))
    assert file_path.read_text(encoding="utf-8") == (
        "kofi | pedicure | 2027-01-01 14:00\n"
        "ama | hair | 2027-01-01 16:00\n"
    )