# A python script that calculates and displays the summation of numbers 1 to n(1 and n inclusive)
n = int(input("Enter a number N:"))

number = 1
sum = 0

while number <= n:
    sum += number
    number = number + 1
    print(sum)