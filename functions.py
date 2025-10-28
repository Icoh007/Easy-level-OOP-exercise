import random
from datetime import date

options_storage = [
    "Keep refrigerated",
    "Keep warm",
    "Keep in a humid place"
]

feb = 2
months_thirty = [4, 6, 9, 11]
months_thirty_one = [1, 3, 5, 7, 8, 10, 12]

today = date.today()
today_formated = today.strftime("%d/%m/%Y")

print(f"Today's date: \033[1m{today_formated}\033[0m")

current_day = today.day
current_month = today.month
current_year = today.year


class Product:
    def __init__(self, name, price, manu):
        self.name = name
        self.price = price
        self.manu = manu

    def disp_info(self):
        print(f"\033[1mProduct's name: {self.name}.\033[0m\n")
        print(f"Product's price: {self.price}.")
        print(f"Product manufacturer: {self.manu}.\n")

        print


class Electronic(Product):
    def __init__(self, name, price, manu, warranty):
        super().__init__(name, price, manu)

        volts = f"{random.choice([110, 220])} V"
        watts = f"{random.randint(100, 2500)} W"

        self.volts = volts
        self.watts = watts
        self.warranty = warranty
        self.is_on = False

    def power_on(self):

        if self.is_on == True:
            print("\nIt was already on.\n")
        else:

            try:
                is_it_on = input(
                    "Do you wanna power on this electronic product?\n\n>> ").title()

                if is_it_on in ["Y", "Yes"]:
                    self.is_on = True
                    print(f"Now  your {self.name} is on.")

                elif is_it_on in ["N", "No"]:
                    self.is_on = False

                else:
                    print("\nINVALID ENTER.\n")

            except ValueError:
                print("\nINVALID ENTER!\n")

    def power_off(self):

        if self.is_on == False:
            print("\nIt was already off.\n")
        else:

            try:
                is_it_on = input(
                    "Do u wanna power off this electronic product?\n\n>> ").title()

                if is_it_on in ["Y", "Yes"]:
                    self.is_on = False
                    print(f"Now your {self.name} is off.")

                elif is_it_on in ["N", "No"]:
                    self.is_on = True

                else:
                    print("\nINVALID ENTER!\n")

            except ValueError:
                print("\nINVALID ENTER!\n")

    def disp_info(self):
        print(f"\n\033[1mProduct's name: {self.name}.\033[0m\n")
        print(f"Product's price: {self.price}.")
        print(f"Product manufacturer: {self.manu}.")
        print(f"Warranty period: {self.warranty}.")

        print("\n====================================================================================================\n")


class Food(Product):
    def __init__(self, name, price, manu, manu_date_day, manu_date_month, manu_date_year):
        super().__init__(name, price, manu)

        self.manu_date_day = manu_date_day
        self.manu_date_month = manu_date_month
        self.manu_date_year = manu_date_year

        self.validity_month = random.randint(1, 12)
        self.validity_year = random.randint(2025, 2028)

        if self.validity_year == 2028:
            if self.validity_month in months_thirty:
                self.validity_day = random.randint(1, 30)

            elif self.validity_month in months_thirty_one:
                self.validity_day = random.randint(1, 31)

            else:
                self.validity_day = random.randint(1, 29)

        if self.validity_year in (2025, 2026, 2027):
            if self.validity_month in months_thirty:
                self.validity_day = random.randint(1, 30)

            elif self.validity_month in months_thirty_one:
                self.validity_day = random.randint(1, 31)

            else:
                self.validity_day = random.randint(1, 28)

    def check_validity(self):
        is_not_expired = f"Product \033[1m{self.name}\033[0m is still within its expiration date."
        is_expired = f"Product \033[1m{self.name}\033[0m is expired."

        if current_year < self.validity_year:
            print(is_not_expired)

        elif current_year == self.validity_year and current_month < self.validity_month:
            print(is_not_expired)

        elif current_year == self.validity_year and current_month == self.validity_month and current_day < self.validity_day:
            print(is_not_expired)

        else:
            print(is_expired)

    def disp_info(self):
        print(f"\n\033[1mProduct's name: {self.name}.\033[0m\n")

        print(f"Product's price: {self.price}.")
        print(f"Product manufacturer: {self.manu}.")
        print(
            f"Manufacturing date: {self.manu_date_day}/{self.manu_date_month}/{self.manu_date_year}")
        print(
            f"Expiration date: {self.validity_day}/{self.validity_month}/{self.validity_year}\n")

        self.check_validity()

        print("\n====================================================================================================\n")
