import data
import os

def clear_console():
    """Clear the console based on the operating system(for better readability)"""
    os.system('cls' if os.name == 'nt' else 'clear')

def right_answer_string_options(user_question, list_of_options):
    """Prompts the user for a choice until a valid option is entered."""

    while True:
        user_choice = input(user_question).lower()
        
        if user_choice[0] in list_of_options:
            return user_choice[0]
        else:
            print("This option is not available. Please enter a suitable one.")



def pizza_order():
    #  starting the order process
    print("Welcome to Pizza Deliveries!")

    #User input
    size = right_answer_string_options("What size pizza do you want? Large, Medium, or Small:\n",["l", "m", "s"] ).lower()
    pepperoni = right_answer_string_options("Do you want pepperoni?\n", ["y", "n"]).lower()
    extra_cheese = right_answer_string_options("Do you want extra cheese?\n", ["y", "n"]).lower()

    bill = 0

    #Price calculation
    if size == "l":

        bill += data.pizza_price["Large"]

        if pepperoni == "y":

            bill += data.pepperoni_price["Large"]

    elif size == "m":

        bill += data.pizza_price["Medium"]

        if pepperoni == "y":

            bill += data.pepperoni_price["Medium"]

    elif size == "s":

        bill += data.pizza_price["Small"]
        
        if pepperoni == "y":

            bill += data.pepperoni_price["Small"]

    
    if extra_cheese == "y":

        bill += data.extra_cheese_price

    #Output final bill
    print(f"Your final bill is: ${bill}")


clear_console()
pizza_order()