import datetime

location = ["United States", "Canada", "Mexico"]
propertyName = [["Chalet in Skykomish, Washington", "Cabin in Hancock, New York", "Cottage in Big Bear Lake, California", "Villa in Miami, Florida", "Penthouse in New York City, New York"],
                ["Cabin in Nelson", "Cottage in Tofino", "Villa in Whistler", "Penthouse in Toronto", "Chalet in Banff"],
                ["Tiny home in Puerto Escondido", "Cottage in San Miguel de Allende", "Villa in Tulum", "Penthouse in Mexico City", "Chalet in Valle de Bravo"]]
NumberOfBedrooms = [[3, 2, 3, 2, 1],
                    [2, 3, 1, 2, 3],
                    [1, 2, 3, 2, 3]]
PricePerNight = [[250, 200, 300, 400, 500],
                 [220, 280, 350, 450, 600],
                 [150, 180, 320, 400, 550]]
ReviewScore = [[4.5, 4.0, 4.8, 4.7, 4.9],
               [4.3, 4.6, 4.9, 4.8, 4.7],
               [4.2, 4.4, 4.6, 4.5, 4.8]]
AvailableDates = [[["2023-10-01", "2023-10-15"], ["2023-11-01", "2023-11-10"], ["2023-12-01", "2023-12-20"], ["2024-01-05", "2024-01-25"], ["2024-02-10", "2024-02-28"]],
                  [["2023-10-05", "2023-10-20"], ["2023-11-15", "2023-11-30"], ["2023-12-10", "2023-12-25"], ["2024-01-10", "2024-01-30"], ["2024-02-15", "2024-02-28"]],
                  [["2023-10-10", "2023-10-25"], ["2023-11-20", "2023-11-30"], ["2023-12-15", "2023-12-30"], ["2024-01-15", "2024-01-31"], ["2024-02-20", "2024-02-28"]]]

while True:
    print("\nWelcome to the Vacation Rental Booking System!")
    print("Please select a location:")
    for i, loc in enumerate(location):
        print(f"{i + 1}. {loc}")
    loc_choice = int(input("Enter the number corresponding to your choice: ")) - 1

    if loc_choice < 0 or loc_choice >= len(location):
        print("Invalid choice. Please try again.")
        continue

    print(f"\nYou selected {location[loc_choice]}. Here are the available properties:")
    for i, prop in enumerate(propertyName[loc_choice]):
        print(f"{i + 1}. {prop} - {NumberOfBedrooms[loc_choice][i]} bedrooms - ${PricePerNight[loc_choice][i]} per night - Review Score: {ReviewScore[loc_choice][i]}")

    prop_choice = int(input("Enter the number of the property you want to book: ")) - 1

    if prop_choice < 0 or prop_choice >= len(propertyName[loc_choice]):
        print("Invalid choice. Please try again.")
        continue

    print(f"\nYou selected {propertyName[loc_choice][prop_choice]}. Available dates are:")
    print("From", AvailableDates[loc_choice][prop_choice][0], "to", AvailableDates[loc_choice][prop_choice][1])

    while True:
        start_date_str = input("Enter your desired start date (YYYY-MM-DD): ")
        end_date_str = input("Enter your desired end date (YYYY-MM-DD): ")
        try:
            start_date = datetime.datetime.strptime(start_date_str, "%Y-%m-%d").date()
            end_date = datetime.datetime.strptime(end_date_str, "%Y-%m-%d").date()
            if end_date <= start_date:
                print("End date must be after start date. Please try again.")
                continue
            validdate = (start_date >= datetime.datetime.strptime(AvailableDates[loc_choice][prop_choice][0], "%Y-%m-%d").date() and end_date <= datetime.datetime.strptime(AvailableDates[loc_choice][prop_choice][1], "%Y-%m-%d").date())
            if not validdate:
                print("Selected dates are not available. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")
            continue

    nights = (end_date - start_date).days
    total_cost = nights * PricePerNight[loc_choice][prop_choice]
    print(f"\nYour booking from {start_date_str} to {end_date_str} is available!")
    print(f"Total cost for {nights} nights: ${total_cost}")
    confirm = input("Do you want to confirm the booking? (yes/no): ").strip().lower()
    if confirm == 'yes':
        print("Booking confirmed! Thank you for using our service.\n")
    else:
        print("Booking cancelled.")
    confirm = input("Do you want to add new booking? (yes/no): ").strip().lower()
    if confirm != 'yes':
        exit()