import data
import os

def clear_console():
    """Clear the console based on the operating system(for better readability)"""
    os.system('cls' if os.name == 'nt' else 'clear')


def pizza_order():
    #  starting the order process
    print("Welcome to Pizza Deliveries!")

    #User input
    size = (input("What size pizza do you want? L, M, or S: ")).lower()
    pepperoni = (input("Do you want pepperoni? Y or N: ")).lower()
    extra_cheese = (input("Do you want extra cheese? Y or N: ")).lower()

    bill = 0

    #Price calculation
    if size == "l":

        bill += data.pizza_price["Large"]

    elif size == "m":

        bill += data.pizza_price["Medium"]

    elif size == "s":

        bill += data.pizza_price["Small"]

    if pepperoni == "y":

        if size == "s":

            bill += data.pepperoni_price["Small"]

        else:

            bill += data.pepperoni_price["Large"]

    if extra_cheese == "y":

        bill += data.extra_cheese_price
        
    #Output final bill
    print(f"Your final bill is: ${bill}")


clear_console()
pizza_order()