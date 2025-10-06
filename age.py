age = int(input("Enter your age:"))
score = int(input("Enter your score:"))

if age <0 and age >=120 and score<0 or score>100:
    print("INVALID")

elif age>=1 and age<=18 and score<70:
    print("AVERAGE CHILD")
elif age>=1 and age<=18 and score>=70:
    print("GENIUS CHILD")

elif age>=19 and age<=35 and score<70:
    print("AVERAGE YOUTH")
elif age>=19 and age<=35 and score>=70:
    print("GENIUS YOUTH")

elif age>=36 and age<=55 and score<70:
    print("AVERAGE ADULT")
elif age>=36 and age<=55 and score>=70:
    print("GENIUS ADULT")

elif age>=56 and age<=70 and score<70:
    print("AVERAGE OLD")
elif age>=56 and age<=70 and score>=70:
    print("GENIUS OLD")

elif age>=71 and age<=120 and score<70:
    print("AVERAGE SENIOR CITIZEN")
elif age>=71 and age<=120 and score>=70:
    print("GENIUS SENIOR CITIZEN")




