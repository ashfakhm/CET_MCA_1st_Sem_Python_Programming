"""Find the factorial of a number using a function."""


def factorial(number):
    if number <= 1:
        return 1
    return number * factorial(number - 1)


number = int(input("Enter a non-negative number: "))

if number < 0:
    print("Factorial is not defined for negative numbers.")
else:
    print(f"Factorial of {number} is {factorial(number)}")
