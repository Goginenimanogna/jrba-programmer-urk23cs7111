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

# AI-assisted (ChatGPT), checked by me.
def test_invoice_total_includes_first_line():
    result = billing.invoice_total([
        {"description": "Parcel 1", "amount": 3000},
        {"description": "Parcel 2", "amount": 2500}
    ])

    assert result == {
        "subtotal": 5500,
        "discount": 275,
        "gst": 940,
        "total": 6165
    }

import algorithms

# AI-assisted (ChatGPT), checked by me.
def test_binary_search_finds_item():
    assert algorithms.binary_search([10, 20, 30, 40], 30) == 2


# AI-assisted (ChatGPT), checked by me.
def test_find_duplicates():
    assert algorithms.find_duplicates(["A", "B", "A", "C", "B"]) == ["A", "B"]


# AI-assisted (ChatGPT), checked by me.
def test_shortest_route_same_town():
    graph = algorithms.build_graph([
        {"from_town": "Chennai", "to_town": "Vellore", "km": 100}
    ])
    assert algorithms.shortest_route(graph, "Chennai", "Chennai") == (0, ["Chennai"])


# AI-assisted (ChatGPT), checked by me.
# AI-assisted (ChatGPT), checked by me.
def test_parcel_status_progression():
    parcel = models.make_parcel(
        "VPS2001", "Mano", "Madurai", 2.5, "standard"
    )

    assert parcel.status == "BOOKED"

    parcel.advance()
    assert parcel.status == "IN_TRANSIT"

    parcel.advance()
    assert parcel.status == "OUT_FOR_DELIVERY"

    parcel.advance()
    assert parcel.status == "DELIVERED"

# AI-assisted (ChatGPT), checked by me.
def test_parcel_rejects_invalid_weight():
    import pytest

    with pytest.raises(ValueError):
        models.make_parcel("VPS2002", "Mano", "Madurai", 0, "standard")

    with pytest.raises(ValueError):
        models.make_parcel("VPS2003", "Mano", "Madurai", -2, "standard")

    with pytest.raises(ValueError):
        models.make_parcel("VPS2004", "Mano", "Madurai", 31, "standard")

# AI-assisted (ChatGPT), checked by me.
def test_parcel_can_be_returned():
    import pytest

    parcel = models.make_parcel(
        "VPS2005", "Mano", "Madurai", 2.5, "standard"
    )

    parcel.advance()
    assert parcel.status == "IN_TRANSIT"

    parcel.mark_returned()
    assert parcel.status == "RETURNED"
    assert parcel.history[-1] == "RETURNED"

    with pytest.raises(models.InvalidStatusError):
        parcel.advance()

# AI-assisted (ChatGPT), checked by me.
def test_parcel_service_charges():
    standard = models.make_parcel(
        "VPS2006", "Mano", "Madurai", 2.5, "standard"
    )
    express = models.make_parcel(
        "VPS2007", "Mano", "Madurai", 5, "express"
    )
    fragile = models.make_parcel(
        "VPS2008", "Mano", "Madurai", 12, "fragile"
    )

    assert standard.charge() == 100
    assert express.charge() == 210
    assert fragile.charge() == 305

# AI-assisted (ChatGPT), checked by me.
def test_hub_rejects_duplicate_parcel():
    import pytest

    hub = models.Hub("Tiruchirappalli")

    parcel1 = models.make_parcel(
        "VPS2009", "Mano", "Madurai", 2.5, "standard"
    )
    parcel2 = models.make_parcel(
        "VPS2009", "Mano", "Chennai", 3, "express"
    )

    hub.add(parcel1)

    with pytest.raises(ValueError):
        hub.add(parcel2)

# AI-assisted (ChatGPT), checked by me.
def test_hub_rejects_duplicate_parcel():
    import pytest

    hub = models.Hub("Tiruchirappalli")

    parcel1 = models.make_parcel(
        "VPS2009", "Mano", "Madurai", 2.5, "standard"
    )
    parcel2 = models.make_parcel(
        "VPS2009", "Mano", "Chennai", 3, "express"
    )

    hub.add(parcel1)

    with pytest.raises(ValueError):
        hub.add(parcel2)

# AI-assisted (ChatGPT), checked by me.
def test_merge_sort_sorts_items():
    assert algorithms.merge_sort([5, 2, 4, 1, 3]) == [1, 2, 3, 4, 5]
