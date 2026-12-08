"""
Day 1 - Python Fundamentals (20 exercises)
Plain-script version of day1.ipynb.

Each exercise is its own function so it can be run on its own. Running this
file directly shows a menu: pick a number (1-20) to run that exercise, or
'all' to run every exercise one after another.
"""
import random


def exercise_1():
    """Rectangle Area & Perimeter."""
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    area = length * width
    perimeter = 2 * (length + width)
    print(f"Area: {area:.2f}, Perimeter: {perimeter:.2f}")


def exercise_2():
    """Celsius to Fahrenheit."""
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"{celsius}°C = {fahrenheit:.2f}°F")


def exercise_3():
    """Swap Two Variables (no third variable)."""
    a = input("Enter a: ")
    b = input("Enter b: ")
    a, b = b, a
    print(f"After swap -> a: {a}, b: {b}")


def exercise_4():
    """Formatted Profile Summary."""
    name = "Harish"
    age = 21
    height = 1.65
    is_student = True
    print(f"Name: {name}, Age: {age}, Height: {height}m, Student: {is_student}")


def exercise_5():
    """Even or Odd Checker."""
    num = int(input("Enter an integer: "))
    if num % 2 == 0:
        print(f"{num} is Even")
    else:
        print(f"{num} is Odd")


def exercise_6():
    """Grade Calculator."""
    score = float(input("Enter score (0-100): "))
    if score < 0 or score > 100:
        print("Invalid score")
    elif score >= 90:
        print("Grade: A")
    elif score >= 80:
        print("Grade: B")
    elif score >= 70:
        print("Grade: C")
    elif score >= 60:
        print("Grade: D")
    else:
        print("Grade: F")


def exercise_7():
    """Largest of Three Numbers."""
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    c = float(input("Enter third number: "))

    if a >= b and a >= c:
        print(f"Largest: {a}")
    elif b >= a and b >= c:
        print(f"Largest: {b}")
    else:
        print(f"Largest: {c}")


def exercise_8():
    """Leap Year Checker."""
    year = int(input("Enter a year: "))
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(f"{year} is a Leap Year")
    else:
        print(f"{year} is Not a Leap Year")


def exercise_9():
    """Simple Two-Number Calculator."""
    num1 = float(input("Enter first number: "))
    op = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    if op == "+":
        print(f"Result: {num1 + num2}")
    elif op == "-":
        print(f"Result: {num1 - num2}")
    elif op == "*":
        print(f"Result: {num1 * num2}")
    elif op == "/":
        if num2 == 0:
            print("Error: Division by zero")
        else:
            print(f"Result: {num1 / num2}")
    else:
        print("Invalid operator")


def exercise_10():
    """Ticket Pricing Tier."""
    age = int(input("Enter age: "))
    if age < 5:
        print("Ticket Price: Free")
    elif age <= 17:
        print("Ticket Price: ₹100")
    elif age <= 59:
        print("Ticket Price: ₹200")
    else:
        print("Ticket Price: ₹120")


def exercise_11():
    """FizzBuzz (1 to 50)."""
    for i in range(1, 51):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)


def exercise_12():
    """Sum of Even Numbers from 1 to N."""
    n = int(input("Enter N: "))
    total = 0
    for i in range(2, n + 1, 2):
        total += i
    print(f"Sum of even numbers up to {n}: {total}")


def exercise_13():
    """Multiplication Table (1 to 10)."""
    n = int(input("Enter a number: "))
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")


def exercise_14():
    """Vowel and Consonant Counter."""
    text = input("Enter text: ").lower()
    vowels = "aeiou"
    v_count = 0
    c_count = 0

    for ch in text:
        if ch.isalpha():
            if ch in vowels:
                v_count += 1
            else:
                c_count += 1

    print(f"Vowels: {v_count}, Consonants: {c_count}")


def exercise_15():
    """Factorial Calculator."""
    n = int(input("Enter a non-negative integer: "))
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    print(f"{n}! = {fact}")


def exercise_16():
    """Reverse a String (using a loop)."""
    text = input("Enter a string: ")
    reversed_text = ""
    for ch in text:
        reversed_text = ch + reversed_text
    print(f"Reversed: {reversed_text}")


def exercise_17():
    """Palindrome Checker (case-insensitive)."""
    word = input("Enter a word: ").strip().lower()
    rev = ""
    for ch in word:
        rev = ch + rev

    if word == rev:
        print("Palindrome")
    else:
        print("Not a palindrome")


def exercise_18():
    """Simple Number Guessing Game (1-50)."""
    secret = random.randint(1, 50)
    attempts = 0

    while True:
        guess = int(input("Guess a number (1-50): "))
        attempts += 1
        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"Correct! Guessed in {attempts} attempts.")
            break


def exercise_19():
    """Running Total & Average (until 'done')."""
    total = 0.0
    count = 0

    while True:
        entry = input("Enter a number (or 'done'): ").strip().lower()
        if entry == "done":
            break
        total += float(entry)
        count += 1

    if count > 0:
        print(f"Count: {count}, Sum: {total}, Average: {total / count:.2f}")
    else:
        print("No numbers entered.")


def exercise_20():
    """Right-Angled Number Triangle."""
    n = int(input("Enter number of rows: "))
    for row in range(1, n + 1):
        for col in range(1, row + 1):
            print(col, end=" ")
        print()


EXERCISES = {
    1: exercise_1, 2: exercise_2, 3: exercise_3, 4: exercise_4,
    5: exercise_5, 6: exercise_6, 7: exercise_7, 8: exercise_8,
    9: exercise_9, 10: exercise_10, 11: exercise_11, 12: exercise_12,
    13: exercise_13, 14: exercise_14, 15: exercise_15, 16: exercise_16,
    17: exercise_17, 18: exercise_18, 19: exercise_19, 20: exercise_20,
}


def main():
    print("Day 1 - Python Fundamentals")
    print("-" * 40)
    for num, func in EXERCISES.items():
        print(f"{num}. {func.__doc__}")
    print("-" * 40)

    choice = input("Run which exercise? (1-20, or 'all'): ").strip().lower()

    if choice == "all":
        for num, func in EXERCISES.items():
            print(f"\n--- Exercise {num}: {func.__doc__} ---")
            func()
        return

    try:
        num = int(choice)
        func = EXERCISES[num]
    except (ValueError, KeyError):
        print("Invalid choice.")
        return

    print(f"\n--- Exercise {num}: {func.__doc__} ---")
    func()


if __name__ == "__main__":
    main()
