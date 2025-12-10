######  Exercise 1

def add_two_numbers(a, b):
    return a + b


##### Exercise 2

def greet(name):
    print(f"Hello, {name}")


##### Exercise 3

def check_even_odd(num):
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")


##### Exercise 4

def sum_list(lst):
    for num in lst:
        print(num)


##### Exercise 5

def print_days():
    days_of_the_week = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday",
                        "Friday", "Saturday"]
    for day in days_of_the_week:
        print(day)


##### Exercise 6

def check_sign(number):
    if number > 0:
        print("Positive")
    elif number < 0:
        print("Negative")
    else:
        print("Zero")


##### Exercise 6

def repeat_word(word, repeat_time):
    for i in range(repeat_time):
        print(word)

