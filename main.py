# from fastapi import FastAPI

app = FastAPI();

@app.get("/lucky")
def nikhil():
   return {
     "message": "lucky"
   }
 

from fastapi import FastAPI

app = FastAPI()

@app.get("/student")
def student():
    return {
        "name": "balu",
        "course": "java",
        "age": 35
    }


@app.get("/about me")
def my():
    return {
        "name": "nikhil",
        "age": "21",
        "technology": "fastapi",
        "city": "sircilla"
    }



from unittest import result

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "Nikhil", "course": "Python"},
    {"id": 2, "name": "Rahul", "course": "Java"},
    {"id": 3, "name": "Arun", "course": "Python"},
    {"id": 4, "name": "Sricharan", "course": "Java"},
    {"id": 5, "name": "Kiran", "course": "SQL"}
]

@app.get("/students")
def get_students():
    return students


# 1. Get Student Details
@app.get("/student")
def get_student(name: str):
    return {
        "message": "Student details retrieved successfully",
        "name": name
    }


# 2. Get Employee Details
@app.get("/employee/{employee_id}")
def get_employee(employee_id: int):
    return {
        "employee_id": employee_id,
        "name": "John",
        "department": "IT"
    }


# 3. Calculate Square
@app.get("/square/{number}")
def calculate_square(number: int):
    square = number ** 2

    return {
        "number": number,
        "square": square
    }


# 4. Calculate Area of Rectangle
@app.get("/rectangle/{length}/{width}")
def calculate_area_of_rectangle(length: int, width: int):
    area = length * width

    return {
        "length": length,
        "width": width,
        "area": area
    }



# 5. Check Even or Odd
@app.get("/even-odd/{number}")
def check_even_odd(number: int):

    if number % 2 == 0:
        result = "Even Number"
    else:
        result = "Odd Number"

    return {
        "number": number,
        "result": result
    }
    

# 6. Generate Fibonacci Series
@app.get("/fibonacci/{n}")
def fibonacci(n: int):

    series = []
    a = 0
    b = 1

    for i in range(n):
        series.append(a)

        a, b = b, a + b

    return {
        "terms": n,
        "fibonacci_series": series
    }



# 7. Check Prime Number
@app.get("/prime/{number}")
def check_prime(number: int):

    if number <= 1:
        result = "Not a Prime Number"

    else:
        for i in range(2, number):
            if number % i == 0:
                result = "Not a Prime Number"
                break
        else:
            result = "Prime Number"

    return {
        "number": number,
        "result": result
    }



# 8. Check Palindrome
@app.get("/palindrome/{number}")
def check_palindrome(number: int):

    original = str(number)
    reversed_number = original[::-1]

    if original == reversed_number:
        result = "Palindrome"
    else:
        result = "Not a Palindrome"

    return {
        "number": number,
        "result": result
    }



# 9. Reverse Number
@app.get("/reverse/{number}")
def reverse_number(number: int):

    reversed_number = int(str(number)[::-1])

    return {
        "number": number,
        "reversed_number": reversed_number
    }


# 10. Count Digits
@app.get("/count-digits/{number}")
def count_digits(number: int):

    digit_count = len(str(abs(number)))

    return {
        "number": number,
        "digit_count": digit_count
    }


# 11. Calculate Factorial
@app.get("/factorial/{number}")
def calculate_factorial(number: int):

    factorial = 1

    for i in range(1, number + 1):
        factorial = factorial * i

    return {
        "number": number,
        "factorial": factorial
    }


# 12. Find Largest Number
@app.get("/largest")
def find_largest(number1: int, number2: int, number3: int):

    largest = max(number1, number2, number3)

    return {
        "number1": number1,
        "number2": number2,
        "number3": number3,
        "largest": largest
    }



    # 13. Calculate Addition
@app.get("/add")
def calculate_addition(number1: int, number2: int):
    total = number1 + number2
    return {
        "number1": number1,
        "number2": number2,
        "sum": total
    }