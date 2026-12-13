# AI-assisted (ChatGPT), checked by me
import math


class InvalidStatusError(Exception):
    """Raised when a parcel status transition is not allowed."""


class Parcel:
    service = None

    def __init__(self, parcel_id, sender, destination, weight_kg):
        if not isinstance(parcel_id, str) or len(parcel_id) != 7 or not parcel_id.startswith("VPS") or not parcel_id[3:].isdigit():
            raise ValueError("parcel_id must be VPS followed by exactly 4 digits")
        if not isinstance(sender, str) or not sender.strip():
            raise ValueError("sender must not be empty")
        if not isinstance(destination, str) or not destination.strip():
            raise ValueError("destination must not be empty")
        if isinstance(weight_kg, bool) or not isinstance(weight_kg, (int, float)):
            raise ValueError("weight_kg must be a number")
        if not math.isfinite(weight_kg) or not 0 < weight_kg <= 30:
            raise ValueError("weight_kg must be more than 0 and at most 30")
        self.parcel_id = parcel_id
        self.sender = sender.strip()
        self.destination = destination.strip()
        self.weight_kg = weight_kg
        self.status = "BOOKED"
        self.history = ["BOOKED"]

    def billable_kg(self):
        return max(1, math.ceil(self.weight_kg))

    def charge(self):
        raise NotImplementedError("Subclasses must implement charge()")

    def advance(self):
        transitions = {
            "BOOKED": "IN_TRANSIT",
            "IN_TRANSIT": "OUT_FOR_DELIVERY",
            "OUT_FOR_DELIVERY": "DELIVERED",
        }
        if self.status not in transitions:
            raise InvalidStatusError(f"Cannot advance parcel from {self.status}")
        self.status = transitions[self.status]
        self.history.append(self.status)

    def mark_returned(self):
        if self.status not in ("IN_TRANSIT", "OUT_FOR_DELIVERY"):
            raise InvalidStatusError(f"Cannot return parcel from {self.status}")
        self.status = "RETURNED"
        self.history.append(self.status)

    def to_dict(self):
        return {
            "parcel_id": self.parcel_id,
            "sender": self.sender,
            "destination": self.destination,
            "service": self.service,
            "weight_kg": self.weight_kg,
            "charge": self.charge(),
        }

    def __repr__(self):
        return f"{type(self).__name__}('{self.parcel_id}', '{self.destination}', {self.weight_kg} kg, {self.status})"


class StandardParcel(Parcel):
    service = "standard"

    def charge(self):
        return 40 + 20 * self.billable_kg()


class ExpressParcel(Parcel):
    service = "express"

    def charge(self):
        return 60 + 30 * self.billable_kg()


class FragileParcel(StandardParcel):
    service = "fragile"

    def charge(self):
        return super().charge() + 25


# AI-assisted (ChatGPT), checked by me
def make_parcel(parcel_id, sender, destination, weight_kg, service):
    """Create the parcel subclass matching the normalized service name."""
    service_name = str(service).strip().lower()
    classes = {
        "standard": StandardParcel,
        "express": ExpressParcel,
        "fragile": FragileParcel,
    }
    if service_name not in classes:
        raise ValueError(f"Unknown service: {service}")
    return classes[service_name](parcel_id, sender, destination, weight_kg)


class Hub:
    def __init__(self, name):
        self.name = name
        self._parcels = {}

    def add(self, parcel):
        if parcel.parcel_id in self._parcels:
            raise ValueError(f"Duplicate parcel id: {parcel.parcel_id}")
        self._parcels[parcel.parcel_id] = parcel

    def find(self, parcel_id):
        return self._parcels.get(parcel_id)

    def parcels_for(self, destination):
        return [p for p in self._parcels.values() if p.destination == destination]

    def count_by_status(self):
        counts = {}
        for parcel in self._parcels.values():
            counts[parcel.status] = counts.get(parcel.status, 0) + 1
        return counts

    def total_revenue(self):
        return sum(p.charge() for p in self._parcels.values() if p.status != "RETURNED")

    def __len__(self):
        return len(self._parcels)

    def __iter__(self):
        return iter(self._parcels.values())
