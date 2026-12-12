"""OOP Assignment 02 - Smart Delivery Management System
NAME: Osama Ahmed Mahmoud | ID: 25020053"""
def fmt(v): return f"{v:.2f}".rstrip("0").rstrip(".")
def text(v, n):
    if v is None or not str(v).strip(): raise ValueError(f"{n} cannot be empty.")
    return str(v).strip()
def num(v, n, zero_ok=False):
    if v < 0 or (v == 0 and not zero_ok): raise ValueError(f"{n} is invalid.")
    return v

class DeliveryAddress:
    def __init__(self, city, street, building):
        self.city, self.street, self.building_number = text(city, "City"), text(street, "Street"), building
    def get_full_address(self): return f"{self.building_number} {self.street}, {self.city}"

class Shipment:
    EXTRA_COST_PER_KG, TITLE = 5, "Shipment"
    def __init__(self, code, desc, weight, fee, dest):
        self.__code, self.__fee = code, num(fee, "Delivery fee")
        self.description, self.weight, self.destination = desc, weight, dest
    tracking_code = property(lambda s: s.__code)
    delivery_fee = property(lambda s: s.__fee)
    @property
    def description(self): return self.__desc
    @description.setter
    def description(self, v): self.__desc = text(v, "Description")
    @property
    def weight(self): return self.__w
    @weight.setter
    def weight(self, v): self.__w = num(v, "Weight")
    @property
    def destination(self): return self.__dest
    @destination.setter
    def destination(self, v):
        if v is None: raise ValueError("Destination cannot be empty.")
        self.__dest = v
    @property
    def estimated_cost(self): return self.delivery_fee + self.weight * Shipment.EXTRA_COST_PER_KG
    def update_delivery_fee(self, fee):
        if fee > 0: self.__fee = fee
        return fee > 0
    def _extra(self): return []
    def print_shipment(self):
        rows = [("Tracking Code", self.tracking_code), ("Description", self.description), ("Weight", fmt(self.weight) + " KG"),
                ("Delivery Fee", fmt(self.delivery_fee) + " EGP"), ("Destination", self.destination.get_full_address()),
                *self._extra(), ("Estimated Cost", fmt(self.estimated_cost) + " EGP")]
        print(f"{self.TITLE}\n")
        for k, v in rows: print(f"{k:<20}: {v}")
        print("\n" + "-" * 42)

class StandardShipment(Shipment): TITLE = "Standard Shipment"

class ExpressShipment(Shipment):
    TITLE = "Express Shipment"
    def __init__(self, *a, extra_fee):
        super().__init__(*a)
        self.extra_fee = num(extra_fee, "Extra fee", True)
    estimated_cost = property(lambda s: Shipment.estimated_cost.fget(s) + s.extra_fee)
    def _extra(self): return [("Extra Fee", fmt(self.extra_fee) + " EGP")]

class InternationalShipment(Shipment):
    TITLE = "International Shipment"
    def __init__(self, *a, country, customs_fee):
        super().__init__(*a)
        self.destination_country, self.customs_fee = text(country, "Country"), num(customs_fee, "Customs fee", True)
    estimated_cost = property(lambda s: Shipment.estimated_cost.fget(s) + s.customs_fee)
    def _extra(self): return [("Destination Country", self.destination_country), ("Customs Fee", fmt(self.customs_fee) + " EGP")]

class DeliveryCenter:
    CAPACITY = 20
    def __init__(self, name): self.center_name, self.__items = name, [None] * self.CAPACITY
    def __getitem__(self, i): return self.__items[i] if 0 <= i < self.CAPACITY else None
    def __setitem__(self, i, s):
        if 0 <= i < self.CAPACITY: self.__items[i] = s
    def __find(self, code): return next((i for i, s in enumerate(self.__items) if s and s.tracking_code == code), -1)
    def add_shipment(self, s):
        if None not in self.__items: return False
        self.__items[self.__items.index(None)] = s
        return True
    def find_shipment(self, code): return self[self.__find(code)]
    def remove_shipment(self, code):
        i = self.__find(code)
        if i >= 0: self.__items[i] = None
        return i >= 0
    def print_all_shipments(self):
        print(f"\n{'=' * 42}\nDelivery Center : {self.center_name}\n{'=' * 42}")
        items = [s for s in self.__items if s]
        for s in items: s.print_shipment()
        if not items: print("No shipments in the center.")

def ask(prompt, kind=str, zero_ok=False):
    while True:
        try: v = kind(input(prompt).strip())
        except ValueError: print("Please enter a valid value."); continue
        if (kind is str and not v) or (kind is float and not (v > 0 or (zero_ok and v == 0))): print("Invalid value.")
        else: return v

def common():
    c, d, w, f = ask("Tracking code: "), ask("Description: "), ask("Weight (KG): ", float), ask("Delivery fee (EGP): ", float)
    return c, d, w, f, DeliveryAddress(ask("City: "), ask("Street: "), ask("Building number: ", int))

def main():
    center = DeliveryCenter(ask("Enter Delivery Center Name:\n"))
    print("\n--- Standard Shipment ---"); s1 = StandardShipment(*common())
    print("\n--- Express Shipment ---"); s2 = ExpressShipment(*common(), extra_fee=ask("Extra fee (EGP): ", float, True))
    print("\n--- International Shipment ---")
    s3 = InternationalShipment(*common(), country=ask("Destination country: "), customs_fee=ask("Customs fee (EGP): ", float, True))
    print()
    for s in (s1, s2, s3): print("Shipment Added Successfully." if center.add_shipment(s) else "Delivery center is full!")
    center.print_all_shipments()
    found = center.find_shipment(ask("\nEnter a tracking code to search: "))
    if found: print(); found.print_shipment()
    else: print("Shipment not found.")
    print("Shipment Removed Successfully." if center.remove_shipment(ask("\nEnter a tracking code to remove: ")) else "Shipment not found.")
    center.print_all_shipments()

if __name__ == "__main__": main()
