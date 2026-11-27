# List of car available, rental price and availability
cars = [
    {"name": "BYD", "price_per_day": 45.00, "available": True},
    {"name": "TATA", "price_per_day": 50.00, "available": True},
    {"name": "Ford", "price_per_day": 48.00, "available": True},
    {"name": "Tesla", "price_per_day": 65.00, "available": True},
    {"name": "Nissan", "price_per_day": 55.00, "available": True},
]


# prints the list of cars with their rental price and availability
def show_cars():
    print("\nCars available for rent:")
    for number, car in enumerate(cars, start=1):
        if car["available"]:
            status = "Available"
        else:
            status = "Rented"
        print(f"{number}. {car['name']} - ${car['price_per_day']:.2f} per day ({status})")


# Ask for the customer to choose a car from the list, and keep asking until they choose a valid option
def choose_car():
    while True:
        show_cars()
        choice = input("Enter the number of the car you want to rent: ").strip()

        try:
            car_number = int(choice)
        except ValueError:
            print("Please enter a valid number from the list.")
            continue

        if car_number < 1 or car_number > len(cars):
            print("That number is not on the list. Please try again.")
            continue

        selected_car = cars[car_number - 1]
        if not selected_car["available"]:
            print("That car has already been rented. Please choose an available car.")
            continue

        return selected_car


# Asking for the number of days to rent the car, and keep asking until they give a valid number
def ask_for_days():
    while True:
        answer = input("How many days would you like to rent the car for? ").strip()

        try:
            days = int(answer)
        except ValueError:
            print("Please enter the number of days as a whole number, such as 3.")
            continue

        if days <= 0:
            print("The rental must be for at least one day.")
            continue

        return days


# Asking for the customer's name, and keep asking until they give a valid name
def ask_for_name():
    while True:
        customer_name = input("Enter the customer's name: ").strip()
        if customer_name:
            return customer_name
        print("Please enter a name before continuing.")


# Printing the booking receipt with the customer's name, car name, price per day, number of days, and total price
def book_car(car):
    days = ask_for_days()
    customer_name = ask_for_name()
    total_price = car["price_per_day"] * days
    car["available"] = False

    print("\n--- Darshan RentalBooking Receipt ---")
    print(f"Customer: {customer_name}")
    print(f"Car: {car['name']}")
    print(f"Price per day: ${car['price_per_day']:.2f}")
    print(f"Number of days: {days}")
    print(f"Total price: ${total_price:.2f}")
    print("-----------------------")


# Custom main function to run the program or all cars are rented
def main():
    print("Welcome to the Car Rental Program!")

    while True:
        if not any(car["available"] for car in cars):
            print("\nAll cars have been rented. Thanks for visiting!")
            break

        selected_car = choose_car()
        book_car(selected_car)

        while True:
            answer = input("Would you like to rent another car? (y/n): ").strip().lower()
            if answer in ("y", "yes"):
                break
            if answer in ("n", "no"):
                print("Thanks for Booking with the Car Rental!")
                return
            print("Please enter y or n.")


# Run the main function if this script is executed directly
if __name__ == "__main__":
    main()


