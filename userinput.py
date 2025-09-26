def user_number(prompt ="Enter a value"):
    while True:
        try:
            user_number = float(input(""))
            return user_number

        except ValueError:
            print("Invalid Input. Please insert valid input")
            continue
