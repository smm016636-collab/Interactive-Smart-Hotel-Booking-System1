from abc import ABC, abstractmethod


class BookableItem(ABC):

    def __init__(self, item_id, name, base_price):
        self.__item_id = item_id
        self.__name = name
        self.set_base_price(base_price)

    def get_item_id(self):
        return self.__item_id

    def get_name(self):
        return self.__name

    def get_base_price(self):
        return self.__base_price

    def set_base_price(self, price):

        if isinstance(price, (int, float)) and price > 0:
            self.__base_price = price

        else:
            raise ValueError("Price must be positive.")

    @abstractmethod
    def calculate_item_cost(self):
        pass

    @abstractmethod
    def display_details(self):
        pass


class HotelRoom(BookableItem):

    CITY_TAX = 0.15

    def __init__(
        self,
        item_id,
        name,
        base_price,
        bed_size,
        smoking_allowed
    ):

        super().__init__(
            item_id,
            name,
            base_price
        )

        self.__bed_size = bed_size
        self.__smoking_allowed = smoking_allowed

    def get_bed_size(self):
        return self.__bed_size

    def is_smoking_allowed(self):
        return self.__smoking_allowed

    def calculate_item_cost(self):

        return self.get_base_price() * (
            1 + HotelRoom.CITY_TAX
        )

    def display_details(self):

        smoking = (
            "Yes"
            if self.__smoking_allowed
            else "No"
        )

        print(f"""
================================
Type: Hotel Room
ID: {self.get_item_id()}
Name: {self.get_name()}
Bed Size: {self.__bed_size}
Smoking Allowed: {smoking}
Nightly Rate: ${self.get_base_price():.2f}
================================
""")


class SpaService(BookableItem):

    GRATUITY = 0.20

    def __init__(
        self,
        item_id,
        name,
        base_price,
        duration_minutes
    ):

        super().__init__(
            item_id,
            name,
            base_price
        )

        self.__duration_minutes = duration_minutes

    def get_duration_minutes(self):
        return self.__duration_minutes

    def calculate_item_cost(self):

        return self.get_base_price() * (
            1 + SpaService.GRATUITY
        )

    def display_details(self):

        print(f"""
================================
Type: Spa Service
ID: {self.get_item_id()}
Name: {self.get_name()}
Duration: {self.__duration_minutes} Minutes
Service Fee: ${self.get_base_price():.2f}
================================
""")


class CustomerReservation:

    def __init__(self):

        self.__reserved_items = []

    def add_item(self, item):

        self.__reserved_items.append(item)

        print(
            f"\n'{item.get_name()}' added successfully.\n"
        )

    def view_reservation(self):

        if not self.__reserved_items:

            print(
                "\nReservation is currently empty.\n"
            )

            return

        print(
            "\n========== CURRENT RESERVATION =========="
        )

        for item in self.__reserved_items:

            item.display_details()

    def print_final_folio(self):

        if not self.__reserved_items:

            print(
                "\nNo items found in reservation.\n"
            )

            return

        print("""
========================================
         GRAND PALACE HOTEL
             FINAL FOLIO
========================================
""")

        total = 0

        for item in self.__reserved_items:

            item_total = (
                item.calculate_item_cost()
            )

            print(
                f"{item.get_name():25} "
                f"${item_total:.2f}"
            )

            total += item_total

        print("----------------------------------------")

        print(
            f"TOTAL AMOUNT DUE: "
            f"${total:.2f}"
        )

        print("""
========================================
Thank You For Staying With Us!
========================================
""")


def display_menu():

    print("""
========================================
     SMART HOTEL BOOKING SYSTEM
========================================

1. View Hotel Offerings
2. Add Item To Reservation
3. View Reservation
4. Print Final Folio
5. Exit

========================================
""")


def display_all_offerings(offerings):

    print(
        "\n========== AVAILABLE OFFERINGS =========="
    )

    for item in offerings:

        item.display_details()


def add_item_to_reservation(
    offerings,
    reservation
):

    try:

        item_id = int(
            input("Enter Item ID: ")
        )

        for item in offerings:

            if item.get_item_id() == item_id:

                reservation.add_item(item)

                return

        print("\nInvalid Item ID.\n")

    except ValueError:

        print(
            "\nPlease enter numbers only.\n"
        )


def main():

    offerings = [

        HotelRoom(
            1,
            "Deluxe King Room",
            180,
            "King",
            False
        ),

        HotelRoom(
            2,
            "Executive Twin Room",
            140,
            "Twin",
            True
        ),

        SpaService(
            3,
            "Relaxing Massage",
            75,
            60
        ),

        SpaService(
            4,
            "Luxury Spa Package",
            120,
            120
        )
    ]

    reservation = CustomerReservation()

    while True:

        display_menu()

        try:

            choice = int(
                input("Choose Option: ")
            )

            if choice == 1:

                display_all_offerings(
                    offerings
                )

            elif choice == 2:

                add_item_to_reservation(
                    offerings,
                    reservation
                )

            elif choice == 3:

                reservation.view_reservation()

            elif choice == 4:

                reservation.print_final_folio()

            elif choice == 5:

                print(
                    "\nSystem Closed Successfully.\n"
                )

                break

            else:

                print(
                    "\nPlease choose a valid option.\n"
                )

        except ValueError:

            print(
                "\nInvalid input. Numbers only.\n"
            )


main()