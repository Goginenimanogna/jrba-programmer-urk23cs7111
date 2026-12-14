
import math
import re


# AI-assisted (ChatGPT), checked by me.

class InvalidStatusError(Exception):
    """Raised when an invalid parcel status change is attempted."""
    pass


class Parcel:

    def __init__(self, parcel_id, sender, destination, weight_kg):

        if not isinstance(parcel_id, str) or not re.fullmatch(r"VPS\d{4}", parcel_id):
            raise ValueError("Parcel ID must be VPS followed by exactly 4 digits")

        if not isinstance(sender, str) or not sender.strip():
            raise ValueError("Sender cannot be empty")

        if not isinstance(destination, str) or not destination.strip():
            raise ValueError("Destination cannot be empty")

        if isinstance(weight_kg, bool) or not isinstance(weight_kg, (int, float)):
            raise ValueError("Weight must be a number")

        if weight_kg <= 0 or weight_kg > 30:
            raise ValueError("Weight must be more than 0 and at most 30 kg")

        self.parcel_id = parcel_id
        self.sender = sender.strip()
        self.destination = destination.strip()
        self.weight_kg = weight_kg

        self.status = "BOOKED"
        self.history = ["BOOKED"]

    def billable_kg(self):
        return max(1, math.ceil(self.weight_kg))

    def advance(self):

        transitions = {
            "BOOKED": "IN_TRANSIT",
            "IN_TRANSIT": "OUT_FOR_DELIVERY",
            "OUT_FOR_DELIVERY": "DELIVERED"
        }

        if self.status not in transitions:
            raise InvalidStatusError("Cannot advance parcel from current status")

        self.status = transitions[self.status]
        self.history.append(self.status)

    def mark_returned(self):

        if self.status not in ["IN_TRANSIT", "OUT_FOR_DELIVERY"]:
            raise InvalidStatusError("Parcel cannot be returned from current status")

        self.status = "RETURNED"
        self.history.append(self.status)

    def to_dict(self):
        return {
            "parcel_id": self.parcel_id,
            "sender": self.sender,
            "destination": self.destination,
            "service": self.service,
            "weight_kg": self.weight_kg,
            "charge": self.charge()
        }

    def __repr__(self):
        return (
            f"{self.__class__.__name__}("
            f"'{self.parcel_id}', '{self.destination}', "
            f"{self.weight_kg} kg, {self.status})"
        )

# AI-assisted (ChatGPT), checked by me.

class StandardParcel(Parcel):
    service = "standard"

    def charge(self):
        return 40 + (20 * self.billable_kg())


class ExpressParcel(Parcel):
    service = "express"

    def charge(self):
        return 60 + (30 * self.billable_kg())


class FragileParcel(StandardParcel):
    service = "fragile"

    def charge(self):
        return super().charge() + 25

# AI-assisted (ChatGPT), checked by me.

def make_parcel(parcel_id, sender, destination, weight_kg, service):

    parcel_classes = {
        "standard": StandardParcel,
        "express": ExpressParcel,
        "fragile": FragileParcel
    }

    service_name = service.strip().lower() if isinstance(service, str) else str(service)

    if service_name not in parcel_classes:
        raise ValueError(f"Unknown service: {service}")

    parcel_class = parcel_classes[service_name]

    return parcel_class(parcel_id, sender, destination, weight_kg)

# AI-assisted (ChatGPT), checked by me.

class Hub:

    def __init__(self, name):
        self.name = name
        self.parcels = {}

    def add(self, parcel):
        if parcel.parcel_id in self.parcels:
            raise ValueError(f"Duplicate parcel id: {parcel.parcel_id}")

        self.parcels[parcel.parcel_id] = parcel

    def find(self, parcel_id):
        return self.parcels.get(parcel_id)

    def parcels_for(self, destination):
        result = []

        for parcel in self.parcels.values():
            if parcel.destination == destination:
                result.append(parcel)

        return result

    def count_by_status(self):
        counts = {}

        for parcel in self.parcels.values():
            if parcel.status not in counts:
                counts[parcel.status] = 0

            counts[parcel.status] += 1

        return counts

    def total_revenue(self):
        total = 0

        for parcel in self.parcels.values():
            if parcel.status != "RETURNED":
                total += parcel.charge()

        return total

    def __len__(self):
        return len(self.parcels)

    def __iter__(self):
        return iter(self.parcels.values())
