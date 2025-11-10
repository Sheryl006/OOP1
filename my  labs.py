student_id = {112, 114, 116, 118, 115}
print('Student ID:', student_id)

vowel_letters = {'a', 'e', 'i' 'o', 'u'}
print('Vowel Letters:', vowel_letters)

country_capitals = {
    "Germany": "Berlin",
    "Nigeria": "Abuja",
    "Kenya": "Nairobi"
}
country_capitals["Italy"] = "Rome"

def greet():
    print('Hello World')
#call fun
greet()
greet()
greet()

print('Outside function')

def greet(name):
    print("Hello", name)
greet("John")

def add_numbers(num1, num2):
    sum(num1 + num2)
    print("The Sum is:", sum)

    add_numbers(5, 4)
