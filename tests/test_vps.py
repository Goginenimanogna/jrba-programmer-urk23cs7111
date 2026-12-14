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