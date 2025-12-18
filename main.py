# from data import pizza_price
import data

print("Welcome to Pizza Deliveries!")

size = (input("What size pizza do you want? L, M, or S: ")).lower
pepperoni = (input("Do you want pepperoni? Y or N: ")).lower
extra_cheese = (input("Do you want extra cheese? Y or N: ")).lower

bill = 0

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

print(f"Your final bill is: ${bill}")