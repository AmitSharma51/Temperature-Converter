from operation import celcius_to_kelvin, celcius_to_fehrenheit, kelvin_to_celsius, fahrenheit_to_celcius, fahrenheit_to_kelvin, kelvin_to_fahrenite
from userinput import user_number

def main():
    print("==Temperature Converter===")
    count = 0
    while True:
        
        
        
        
        print("Choose one input unit/scale:\n1. Celcius\n2. Fahrenite\n3. Kelvin ")
        option = input("Choose Number among 1, 2 , 3:").lower()

        if option == "q":
            print("Exiting.....")
            break

        if option not in ("1","2","3"):
            print("Invalid Input. Please type\n")
            continue


            # Only after valid input, increment count
        count += 1

        # Calculate suffix
        if count % 100 in (11, 12, 13):
            suffix = "th"
        elif count % 10 in (1, 2, 3):
            suffix = ["st", "nd", "rd"][(count % 10) - 1]
        else:
            suffix = "th"

        print(f"Hello! This is your {count}{suffix} conversion.")
        print("Enter a number for conversion")

        

        #asking for input from user
        input_value = user_number("Enter a desired value for conversion")


        # now selecting each scale input

        if option == "1":
            print(f"Converting the {input_value} into fahrenite and kelvin \nIn kelvin: {celcius_to_kelvin(input_value):.2f}, In Fahrenite: {celcius_to_fehrenheit(input_value):.2f}\n")

        elif option == "2":
            print(f"Converting the {input_value} into celcius and kelvin \nIn celcius: {fahrenheit_to_celcius(input_value):.2f}, In Kelvin: {fahrenheit_to_kelvin(input_value):.2f}\n")
        
        elif option == "3":
            print(f"Converting the {input_value} into celcius and fahrenheit \nIn celcius: {kelvin_to_celsius(input_value):.2f}, In fahrenheit: {kelvin_to_fahrenite(input_value):.2f}\n")


if __name__ == "__main__":
    main()