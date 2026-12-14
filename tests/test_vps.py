import pytest
import algorithms
import billing
import models
import vps
from vps import load_bookings

hub, rejected = load_bookings("data/bookings.csv")

print("Valid bookings:", len(hub))
print("Rejected rows:", len(rejected))

print("\nRejected details:")

for row in rejected:
    print(row)
# AI-assisted (ChatGPT), checked by me.
def test_round_up_kg_rounds_up():
    assert billing.round_up_kg(2.3) == 3
    assert billing.round_up_kg(0.2) == 1
    assert billing.round_up_kg(4) == 4
# AI-assisted (ChatGPT), checked by me.
def test_chargeable_weight_uses_higher_weight():
    assert billing.chargeable_weight(2, 40, 30, 20) == 5
    assert billing.chargeable_weight(7.2, 10, 10, 10) == 8

# AI-assisted (ChatGPT), checked by me.
def test_parse_amount_with_comma():
    assert billing.parse_amount("Rs 1,250") == 1250
    assert billing.parse_amount(" 980 ") == 980

# AI-assisted (ChatGPT), checked by me.
def test_discount_percent_boundaries():
    assert billing.discount_percent(4999) == 0
    assert billing.discount_percent(5000) == 5
    assert billing.discount_percent(19999) == 5
    assert billing.discount_percent(20000) == 10

# AI-assisted (ChatGPT), checked by me.
def test_add_line_uses_separate_lists():
    first = billing.add_line("Parcel VPS1001", 100)
    second = billing.add_line("Parcel VPS1002", 90)

    assert len(first) == 1
    assert len(second) == 1
    assert second[0]["description"] == "Parcel VPS1002"
