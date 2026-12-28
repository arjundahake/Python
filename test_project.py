from datetime import date
import pytest
from project import clean_title, parse_due, make_task, task_status

def test_clean_title(): assert clean_title("  Review   loops  ") == "Review loops"; pytest.raises(ValueError, clean_title, "  ")

def test_parse_due(): assert parse_due("") is None; assert parse_due("2026-12-30") == "2026-12-30"; pytest.raises(ValueError, parse_due, "not a date")

def test_make_task(): assert make_task("  Practice  ", "") == {"title": "Practice", "due": None, "done": False}

def test_task_status(): task = make_task("Review", "2026-12-01"); assert task_status(task, date(2026, 12, 2)) == "overdue"; task["done"] = True; assert task_status(task, date(2026, 12, 2)) == "done"