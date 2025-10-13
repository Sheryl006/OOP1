year = int(input("Key in your year of study, 1 for 1st etc"))

match year:
    case 1:
        print("Fresher")
    case 2:
        print("Sophomore")
    case 3:
        print("Continuing Student")
    case 4:
        print("Finalist")
    case _:
        print("Invalid, Key in numbers between 1 and 4")