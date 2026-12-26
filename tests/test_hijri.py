# -*- coding: utf-8 -*-

from datetime import date, datetime, timedelta
from pyIslam.hijri import HijriDate


def test_hijri():
    hijri_date = HijriDate(1442, 8, 25)
    tomorrow = hijri_date.next_date()
    gregorian = hijri_date.to_gregorian()
    hijri_from_gregorian = hijri_date.get_hijri(date(2021, 4, 9))
    hijri_from_julian = hijri_date.from_julian(2459313)

    assert hijri_date.format() == "25-08-1442"
    # FIXME according to https://www.islamicfinder.org/islamic-calendar/
    # it should be 27 Shaban 1442
    assert hijri_date.format(2) == "25 Shaban 1442"
    assert tomorrow.format() == "26-08-1442"
    assert tomorrow.format(2) == "26 Shaban 1442"

    # The same day as get_hijri(date(2021, 4, 9)) below
    assert gregorian == date(2021, 4, 9)

    assert hijri_from_gregorian.format(2) == "25 Shaban 1442"
    assert hijri_from_julian.format(2) == "25 Shaban 1442"


def test_hijri_to_gregorian_round_trip():
    for i in range(0, 60000, 11):
        day = date(1900, 1, 1) + timedelta(i)
        assert HijriDate.get_hijri(day).to_gregorian() == day


def test_hijri_invalid_day_raises():
    import pytest

    for bad_day in (0, -1, 31, 99):
        with pytest.raises(ValueError):
            HijriDate(1445, 1, bad_day)
