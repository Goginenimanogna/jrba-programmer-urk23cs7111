
from models import (
    Parcel,
    make_parcel,
    InvalidStatusError,
    Hub
)

# Test 1: Invalid parcel inputs
print("TEST 1: Invalid inputs")

invalid_weights = [0, 30.5, -2, True, "5"]

for weight in invalid_weights:
    try:
        Parcel("VPS1001", "A", "B", weight)
    except ValueError:
        print("Invalid weight rejected:", repr(weight))


# Test 2: Parcel status changes
print("\nTEST 2: Status changes")

p = make_parcel("VPS1001", "A", "B", 2.5, "standard")

p.advance()
p.advance()
p.advance()

print("History:", p.history)

try:
    p.advance()
except InvalidStatusError:
    print("Cannot advance delivered parcel: Correct")


# Test 3: Returning a booked parcel
print("\nTEST 3: Invalid return")

p2 = make_parcel("VPS1002", "A", "B", 2, "express")

try:
    p2.mark_returned()
except InvalidStatusError:
    print("Cannot return booked parcel: Correct")


# Test 4: Duplicate parcel ID
print("\nTEST 4: Duplicate ID")

hub = Hub("Tiruchirappalli")
hub.add(p)

try:
    hub.add(p)
except ValueError as error:
    print(error)
