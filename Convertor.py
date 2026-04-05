while True:
    print("==== UNIT CONVERTER ====")
    print("1. Weight Converter")
    print("2. Temperature Converter")

    choice = input("Choose an option (1/2): ")

    if choice == "1":
        weight = float(input("enter your weight: "))
        unit = input("Kilograms or pounds? (K or L): ").upper()

        if unit == "K":
           weight = weight * 2.205
           unit = "Lbs."
           print(f"Your weight is {round(weight,1)} {unit}")
        elif unit == "L":
           weight = weight / 2.205
           unit = "Kgs."
           print(f"Your weight is {round(weight,1)} {unit}")
        else:
           print(f"{unit} is invalid")

    elif choice =="2":

       unit = input("Is this temperature in celsius or fahrenheit? (C or F): ").upper()
       temp = float(input("Enter your Temperature: "))

       if unit == "C":
         temp = round((temp * 9) / 5 + 32,1)
         print (f"Your temperature in fahrenheit is {temp}°F")
       elif unit == "F":
         temp = round((temp - 32) * 5/9,1)
         print (f"Your temperature in celsius is {temp}°C")
       else:
         print(f"{unit} is invalid unit of measurement")

    else:
        print("Invalid choice!")

    again=input("Do you want to continue (y/n)? ").lower()
    if again != "y":
        break


