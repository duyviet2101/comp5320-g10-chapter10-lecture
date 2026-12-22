from src.price_list import read_price_list
from src.receipt import day_total, receipt_line


def test_receipt_line():
    assert receipt_line({"name": "Linh", "job": {"pages": 20, "copies": 1}}) == "Linh: 1.30 USD"


def test_day_total():
    job = {"pages": 20, "copies": 1}
    assert day_total([{"name": "Linh", "job": job}, {"name": "Sam", "job": job}]) == 2.60


def test_price_list():
    assert read_price_list("# 2026\nA4;5.00;ream") == {"a4": 0.01}
