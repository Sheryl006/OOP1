# define a class
# class Bike:
#     name = ""
#     gear = 0
#
#
# # create object of class
# bike1 = Bike()
#
# # access attributes and assign new values
# bike1.gear = 11
# bike1.name = "Mountain bike"
#
# print(f"Name:{bike1.name}, Gears:{bike1.gear} ")
#

# define a class
class Employee:
    # define a property
    employeeID = 0


# create two objects of the Employee class
employee1 = Employee()
employee2 = Employee()

# access property using employee1
employee1.employeeID = 1001
print(f"Employee ID: {employee1.employeeID}")

# access properties using employee2
employee2.employeeID = 1002
print(f"Employee ID: {employee2.employeeID}")


# Example 3
class Room:
    def __init__(self):
        self.breadth = 0.0
        self.length = 0.0

    def calculate_area(self):
        print("Area of room:", self.length * self.breadth)


study_room = Room()

study_room.length = 40.6
study_room.breadth = 32.8

study_room.calculate_area()


# Example 4
class Student:
    def __init__(self,jina,usajili):
        self.__regno = usajili
        self.__name = jina
    def viewStudent(self):
        print("Name: ", self.__name, "Regno: ", self.__regno)

s = Student("Joel", 100)
s.viewStudent()
#print(s.__name)

