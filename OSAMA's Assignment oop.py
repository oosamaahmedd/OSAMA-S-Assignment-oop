"""
OOP Assignment 01 - Smart Delivery Management System
NAME: Osama Ahmed Mahmoud
ID: 25020053

Solution in Python: DeliveryAddress, Shipment and DeliveryCenter classes
with a console application in main.
"""

import copy


# ---------------------------------------------------------------
# 1) DeliveryAddress
# ---------------------------------------------------------------
class DeliveryAddress:
    def __init__(self, city: str, street: str, building_number: int):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self) -> str:
        return f"{self.building_number} {self.street}, {self.city}"


# ---------------------------------------------------------------
# 2) Shipment
# ---------------------------------------------------------------
class Shipment:
    EXTRA_COST_PER_KG = 5

    def __init__(self, tracking_code: str, description: str, weight: float,
                 delivery_fee: float, destination: DeliveryAddress):
        # private fields
        self.__tracking_code = tracking_code
        self.__description = ""
        self.__weight = 0.0
        self.__delivery_fee = 0.0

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

    # Destination: public read/write
    @property
    def destination(self) -> DeliveryAddress:
        return self.__destination

    @destination.setter
    def destination(self, value: DeliveryAddress):
        self.__destination = value

    # EstimatedCost: calculated property
    @property
    def estimated_cost(self) -> float:
        return self.delivery_fee + (self.weight * Shipment.EXTRA_COST_PER_KG)

    # Methods
    def update_delivery_fee(self, new_fee: float) -> bool:
        if new_fee > 0:
            self.__delivery_fee = new_fee
            return True
        return False

    def print_shipment(self):
        print(f"Tracking Code : {self.tracking_code}")
        print(f"Description : {self.description}")
        print(f"Weight : {self.weight} kg")
        print(f"Delivery Fee : {self.delivery_fee}")
        print(f"Destination : {self.destination.get_full_address()}")
        print(f"Estimated Cost : {self.estimated_cost}")
        print("-" * 40)


# ---------------------------------------------------------------
# 3) DeliveryCenter
# ---------------------------------------------------------------
class DeliveryCenter:
    CAPACITY = 10

    def __init__(self):
        self.__shipments = [None] * DeliveryCenter.CAPACITY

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


# ---------------------------------------------------------------
# Helpers for reading input
# ---------------------------------------------------------------
def read_shipment(number: int) -> Shipment:
    print(f"\n--- Enter data for shipment {number} ---")
    while True:
        try:
            tracking_code = input("Tracking code: ").strip()
            description = input("Description: ")
            weight = float(input("Weight (kg): "))
            delivery_fee = float(input("Delivery fee: "))
            city = input("City: ")
            street = input("Street: ")
            building_number = int(input("Building number: "))

            destination = DeliveryAddress(city, street, building_number)
            return Shipment(tracking_code, description, weight,
                            delivery_fee, destination)
        except ValueError as error:
            print(f"Invalid input ({error}). Please enter this shipment again.\n")


# ---------------------------------------------------------------
# main
# ---------------------------------------------------------------
def main():
    # Console Application Code

    # a. Create a DeliveryCenter
    center = DeliveryCenter()

    # b + c. Read three shipments and add them
    for i in range(1, 4):
        shipment = read_shipment(i)
        if not center.add_shipment(shipment):
            print("Delivery center is full!")

    # d. Print the three shipments using the indexer
    print("\n===== All Shipments =====")
    for i in range(3):
        shipment = center[i]
        if shipment is not None:
            shipment.print_shipment()

    # e. Ask for a tracking code
    code = input("\nEnter a tracking code to search: ").strip()

    # f. Search using the indexer
    found = None
    for i in range(DeliveryCenter.CAPACITY):
        shipment = center[i]
        if shipment is not None and shipment.tracking_code == code:
            found = shipment
            break

    if found is not None:
        found.print_shipment()
    else:
        print("Shipment not found.")

    # g. Demonstrate DeliveryAddress copy behavior
    print("\n===== DeliveryAddress Copy Behavior =====")
    address1 = DeliveryAddress("Cairo", "Tahrir Street", 12)
    address2 = copy.copy(address1)  # independent copy (like a struct)
    address2.city = "Giza"
    address2.street = "Pyramids Street"
    address2.building_number = 99

    print("Original:", address1.get_full_address())
    print("Copy :", address2.get_full_address())


if __name__ == "__main__":
    main()
