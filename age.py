age = int(input("Enter your age:"))

if age <0 and age >=120:
    print("INVALID")

elif age>=1 and age<=18:
    print("CHILD")

elif age>=19 and age<=35:
    print("YOUTH")

elif age>=36 and age<=55:
    print("ADULT")

elif age>=56 and age<=70:
    print("OLD")

elif age>=71 and age<=120:
    print("SENIOR CITIZEN")


