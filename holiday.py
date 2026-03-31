""" Let's be a holiday travel agent and create some code to help us. """

""" holiday detinations from Canberra, including the flight costs, return: """
adelaide_flight_cost = 1000
melbourne_flight_cost = 450
perth_flight_cost = 1250

""" Hilton Hotel options for each city, per nights stay #"""
adelaide_hotel_cost = 350
melbourne_hotel_cost = 500
perth_hotel_cost = 450

print("Welcome to the holiday travel agent! Here are some of our holiday destinations from Canberra: ")
print("1. Adelaide - Flight cost:   $", adelaide_flight_cost,
      "Hotel cost per night: $", adelaide_hotel_cost)
print("2. Melbourne - Flight cost:   $", melbourne_flight_cost, "Hotel cost per night: $", melbourne_hotel_cost)
print("3. Perth - Flight cost:   $", perth_flight_cost, "Hotel cost per night: $", perth_hotel_cost)


""" ask the user to choose a destination"""
city_flight = input("Please enter the number for your desired destination: ")
if city_flight == "1":
    print("You have chosen to fly to Adelaide.")
elif city_flight == "2":
    print("You have chosen to fly to Melbourne.")
elif city_flight == "3":
    print("You have chosen to fly to Perth.")
else:
    print("Invalid choice. Please select a valid destination.")


""" ask the user for the number of nights they want to stay"""
num_nights = int(input("How many nights do you want to stay? "))

""" The tourist may want to rent a car to travel around, & so we will also ask
    the user for the number of nights they want to rent a car for.
"""
rental_days = int(input("How many days do you want to rent a car for? "))


def car_rental(rental_days):
    return 500 * rental_days  # Assuming $500 per day for rental car


"""Now we need to work out the total cost of the hotel,
based on the number of nights staying in that city
"""


def hotel_cost(num_nights):
    if city_flight == "1":
        return adelaide_hotel_cost * num_nights
    elif city_flight == "2":
        return melbourne_hotel_cost * num_nights
    elif city_flight == "3":
        return perth_hotel_cost * num_nights
    else:

        return 0


"""The same with plane costs...
"""


def plane_cost(city_flight):
    if city_flight == "1":
        return adelaide_flight_cost
    elif city_flight == "2":
        return melbourne_flight_cost
    elif city_flight == "3":
        return perth_flight_cost
    else:
        return 0


"""Calculating the total cost of the holiday """


def holiday_cost(num_nights, city_flight, rental_days):
    return hotel_cost(num_nights) + plane_cost(city_flight) + car_rental(rental_days)


print("The total cost of your holiday is: $",
      holiday_cost(num_nights, city_flight, rental_days))


"""With a cost break down to understand the sume of the three
separate costs
"""

print("With a cost breakdown of: ")
print("- Hotel cost: $", hotel_cost(num_nights))
print("- Plane cost: $", plane_cost(city_flight))
print("- Car rental cost: $", car_rental(rental_days))

""" Thank you to Ronny and Liezl for warmly
and expertly giving me tips to better my code :)
"""
