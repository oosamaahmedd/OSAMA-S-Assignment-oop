"""
OOP Assignment 02 - Smart Delivery Management System
NAME: Osama Ahmed Mahmoud
ID: 25020053

Refactored version of Assignment 01 using inheritance, access modifiers
and class relationships to support multiple shipment types.
"""


# ---------------------------------------------------------------
# Helper: show 95.0 as 95 and 95.5 as 95.5
# ---------------------------------------------------------------
def format_number(value: float) -> str:
    return f"{value:.2f}".rstrip("0").rstrip(".")


# ---------------------------------------------------------------
# 1) DeliveryAddress
# ---------------------------------------------------------------
class DeliveryAddress:
    def __init__(self, city: str, street: str, building_number: int):
        if city is None or city.strip() == "":
            raise ValueError("City cannot be empty.")
        if street is None or street.strip() == "":
            raise ValueError("Street cannot be empty.")
        self.city = city.strip()
        self.street = street.strip()
        self.building_number = building_number

    def get_full_address(self) -> str:
        return f"{self.building_number} {self.street}, {self.city}"


# ---------------------------------------------------------------
# 2) Shipment (base class)
# ---------------------------------------------------------------
class Shipment:
    EXTRA_COST_PER_KG = 5
    TITLE = "Shipment"

    def __init__(self, tracking_code: str, description: str, weight: float,
                 delivery_fee: float, destination: DeliveryAddress):
        # private fields
        self.__tracking_code = tracking_code
        self.__description = ""
        self.__weight = 0.0
        self.__delivery_fee = 0.0
        self.__destination = None

        # go through the properties so validation is applied
        self.description = description
        self.weight = weight
        self.__set_delivery_fee(delivery_fee)
        self.destination = destination

    # TrackingCode: read-only from outside
    @property
    def tracking_code(self) -> str:
        return self.__tracking_code

    # Description: read/write with validation
    @property
    def description(self) -> str:
        return self.__description

    @description.setter
    def description(self, value: str):
        if value is None or value.strip() == "":
            raise ValueError("Description cannot be empty.")
        self.__description = value.strip()

    # Weight: read/write with validation
    @property
    def weight(self) -> float:
        return self.__weight

    @weight.setter
    def weight(self, value: float):
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self.__weight = value

    # DeliveryFee: public getter, private setter
    @property
    def delivery_fee(self) -> float:
        return self.__delivery_fee

    def __set_delivery_fee(self, value: float):
        if value <= 0:
            raise ValueError("Delivery fee must be greater than 0.")
        self.__delivery_fee = value

    # Destination: public read/write with validation
    @property
    def destination(self) -> DeliveryAddress:
        return self.__destination

    @destination.setter
    def destination(self, value: DeliveryAddress):
        if value is None:
            raise ValueError("Destination cannot be empty.")
        self.__destination = value

    # EstimatedCost: calculated property (overridden in some subclasses)
    @property
    def estimated_cost(self) -> float:
        return self.delivery_fee + (self.weight * Shipment.EXTRA_COST_PER_KG)

    # Methods
    def update_delivery_fee(self, new_fee: float) -> bool:
        if new_fee > 0:
            self.__set_delivery_fee(new_fee)
            return True
        return False

    def _print_extra_details(self):
        """Protected: subclasses override it to print their own fields."""

    def print_shipment(self):
        print(f"{self.TITLE}\n")
        print(f"Tracking Code       : {self.tracking_code}")
        print(f"Description         : {self.description}")
        print(f"Weight              : {format_number(self.weight)} KG")
        print(f"Delivery Fee        : {format_number(self.delivery_fee)} EGP")
        print(f"Destination         : {self.destination.get_full_address()}")
        self._print_extra_details()
        print(f"Estimated Cost      : {format_number(self.estimated_cost)} EGP")
        print()
        print("-" * 42)


# ---------------------------------------------------------------
# 3) Shipment types
# ---------------------------------------------------------------
class StandardShipment(Shipment):
    TITLE = "Standard Shipment"


class ExpressShipment(Shipment):
    TITLE = "Express Shipment"

    def __init__(self, tracking_code: str, description: str, weight: float,
                 delivery_fee: float, destination: DeliveryAddress,
                 extra_fee: float):
        super().__init__(tracking_code, description, weight,
                         delivery_fee, destination)
        self.extra_fee = extra_fee

    @property
    def extra_fee(self) -> float:
        return self.__extra_fee

    @extra_fee.setter
    def extra_fee(self, value: float):
        if value < 0:
            raise ValueError("Extra fee cannot be negative.")
        self.__extra_fee = value

    @property
    def estimated_cost(self) -> float:
        return super().estimated_cost + self.extra_fee

    def _print_extra_details(self):
        print(f"Extra Fee           : {format_number(self.extra_fee)} EGP")


class InternationalShipment(Shipment):
    TITLE = "International Shipment"

    def __init__(self, tracking_code: str, description: str, weight: float,
                 delivery_fee: float, destination: DeliveryAddress,
                 destination_country: str, customs_fee: float):
        super().__init__(tracking_code, description, weight,
                         delivery_fee, destination)
        self.destination_country = destination_country
        self.customs_fee = customs_fee

    @property
    def destination_country(self) -> str:
        return self.__destination_country

    @destination_country.setter
    def destination_country(self, value: str):
        if value is None or value.strip() == "":
            raise ValueError("Destination country cannot be empty.")
        self.__destination_country = value.strip()

    @property
    def customs_fee(self) -> float:
        return self.__customs_fee

    @customs_fee.setter
    def customs_fee(self, value: float):
        if value < 0:
            raise ValueError("Customs fee cannot be negative.")
        self.__customs_fee = value

    @property
    def estimated_cost(self) -> float:
        return super().estimated_cost + self.customs_fee

    def _print_extra_details(self):
        print(f"Destination Country : {self.destination_country}")
        print(f"Customs Fee         : {format_number(self.customs_fee)} EGP")


# ---------------------------------------------------------------
# 4) DeliveryCenter
# ---------------------------------------------------------------
class DeliveryCenter:
    CAPACITY = 20

    def __init__(self, center_name: str):
        self.center_name = center_name
        self.__shipments = [None] * DeliveryCenter.CAPACITY  # private array

    def __is_valid_index(self, index: int) -> bool:
        return 0 <= index < DeliveryCenter.CAPACITY

    # Indexer: center[i]
    def __getitem__(self, index: int):
        if self.__is_valid_index(index):
            return self.__shipments[index]
        return None  # invalid index -> None

    def __setitem__(self, index: int, shipment: Shipment):
        if self.__is_valid_index(index):
            self.__shipments[index] = shipment
        # invalid index -> do nothing

    def add_shipment(self, shipment: Shipment) -> bool:
        for i in range(DeliveryCenter.CAPACITY):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False  # center is full

    def find_shipment(self, tracking_code: str):
        for shipment in self.__shipments:
            if shipment is not None and shipment.tracking_code == tracking_code:
                return shipment
        return None

    def remove_shipment(self, tracking_code: str) -> bool:
        for i, shipment in enumerate(self.__shipments):
            if shipment is not None and shipment.tracking_code == tracking_code:
                self.__shipments[i] = None
                return True
        return False

    def print_all_shipments(self):
        print("\n" + "=" * 42)
        print(f"Delivery Center : {self.center_name}")
        print("=" * 42)

        is_empty = True
        for shipment in self.__shipments:
            if shipment is not None:
                shipment.print_shipment()  # polymorphism
                is_empty = False

        if is_empty:
            print("No shipments in the center.")


# ---------------------------------------------------------------
# Helpers for reading input (ask again only for the wrong value)
# ---------------------------------------------------------------
def read_text(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This value cannot be empty.")


def read_number(prompt: str, allow_zero: bool = False) -> float:
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if value > 0 or (allow_zero and value == 0):
            return value
        limit = "0 or more" if allow_zero else "greater than 0"
        print(f"The value must be {limit}.")


def read_integer(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def read_common_data():
    """Reads the data shared by all shipment types."""
    tracking_code = read_text("Tracking code: ")
    description = read_text("Description: ")
    weight = read_number("Weight (KG): ")
    delivery_fee = read_number("Delivery fee (EGP): ")
    city = read_text("City: ")
    street = read_text("Street: ")
    building_number = read_integer("Building number: ")

    destination = DeliveryAddress(city, street, building_number)
    return tracking_code, description, weight, delivery_fee, destination


def read_standard_shipment() -> StandardShipment:
    print("\n--- Standard Shipment ---")
    return StandardShipment(*read_common_data())


def read_express_shipment() -> ExpressShipment:
    print("\n--- Express Shipment ---")
    common = read_common_data()
    extra_fee = read_number("Extra fee (EGP): ", allow_zero=True)
    return ExpressShipment(*common, extra_fee)


def read_international_shipment() -> InternationalShipment:
    print("\n--- International Shipment ---")
    common = read_common_data()
    country = read_text("Destination country: ")
    customs_fee = read_number("Customs fee (EGP): ", allow_zero=True)
    return InternationalShipment(*common, country, customs_fee)


# ---------------------------------------------------------------
# main
# ---------------------------------------------------------------
def main():
    # 1 + 2. Read the center name and create the center
    center = DeliveryCenter(read_text("Enter Delivery Center Name:\n"))

    # 3 - 6. Create the three shipments from user data
    shipments = [
        read_standard_shipment(),
        read_express_shipment(),
        read_international_shipment(),
    ]

    # 7. Add the shipments to the center
    print()
    for shipment in shipments:
        if center.add_shipment(shipment):
            print("Shipment Added Successfully.")
        else:
            print("Delivery center is full!")

    # 8. Print all shipments
    center.print_all_shipments()

    # 9. Search by tracking code
    code = read_text("\nEnter a tracking code to search: ")
    found = center.find_shipment(code)
    if found is not None:
        print()
        found.print_shipment()
    else:
        print("Shipment not found.")

    # 10. Remove a shipment by tracking code
    code = read_text("\nEnter a tracking code to remove: ")
    if center.remove_shipment(code):
        print("Shipment Removed Successfully.")
    else:
        print("Shipment not found.")

    # 11. Print the remaining shipments
    center.print_all_shipments()


if __name__ == "__main__":
    main()
