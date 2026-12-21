from pathlib import Path
from project import (
    get_booked_slots,
    is_slot_available,
    save_booking,
    validate_booking_input,
)

def test_validate_booking_input():
    assert validate_booking_input("Kofi", "Pedicure", "2027-01-01 14:00") is True
    assert validate_booking_input(" ", "Pedicure", "2027-01-01 14:00") is False
    assert validate_booking_input("Kofi|Bad", "Pedicure", "2027-01-01 14:00") is False


def test_is_slot_available():
    booked = ["2027-01-01 14:00"]
    assert is_slot_available("2027-01-01 15:00", booked) is True
    assert is_slot_available(" 2027-01-01 14:00 ", booked) is False
    assert is_slot_available("2027-01-01 14:00", [" 2027-01-01 14:00 "]) is False

def test_get_booked_slots_missing_and_populated(tmp_path: Path):
    missing = tmp_path / "booking.psv"
    assert get_booked_slots(str(missing)) == []

    booked_file = tmp_path / "booking.psv"
    booked_file.write_text(
        "Name | Service | Slot\n\nkofi | pedicure | 1st Jan, 2027: 2pm\n\nkwame | marketing | 2nd Oct, 2027: 3pm\n",
        encoding="utf-8",
    )
    assert get_booked_slots(str(booked_file)) == [
        "1st jan, 2027: 2pm",
        "2nd oct, 2027: 3pm",
    ]

def test_save_booking_appends_and_handles_missing_newline(tmp_path: Path):
    file_path = tmp_path / "booking.psv"
    file_path.write_text("kofi | pedicure | 2pm", encoding="utf-8")

    save_booking(" ama ", " hair ", " 4pm ", filename=str(file_path))
    assert file_path.read_text(encoding="utf-8") == (
        "kofi | pedicure | 2pm\nama | hair | 4pm\n"
    )