# assignment 
# ======================
# FUNCTIONS & SCOPE TASKS
# ======================

# 1
def task1_sum_of_two_numbers(a, b):
    
    total = a + b
    return f"The Sum of {a} and {b} is: {total}"
    
print(task1_sum_of_two_numbers(2, 8))



# 2
def task2_square_number(n):
    square = n ** 2
    return square

print(task2_square_number(5))



# 3
def task3_greet_user(name):
    return f"Hello {name}"

print(task3_greet_user("John"))


# 4
def task4_area_of_rectangle(length, width):
    area = length * width
    return f"Area of {length} and {width} is: {area}"

print(task4_area_of_rectangle(5, 15))



# 5
def task5_perimeter_of_square(side):
    parameter = 4 * side
    return f"Parameter of {side} side is: {parameter}"

print(task5_perimeter_of_square(4))



# 6
def task6_celsius_to_fahrenheit(celsius):
    fah = (celsius * 9/5) + 32
    return f"{fah}F"

print(task6_celsius_to_fahrenheit(10))



# 7
def task7_find_max(a, b, c):
    largest = 0
    numbers = [a, b, c]
    for number in numbers:
	    if number > largest:
		    largest = number
    return f"The Largest number between {a}, {b}, {c} is: {largest}"

print(task7_find_max(2, 10, 19))




# 8
def task8_even_or_odd(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"
 
print(task8_even_or_odd(1))




# 9
def task9_count_vowels(word):
     number_vowels = 0
     vowels = ["a", "e", "i", "o", "u"]
     for char in word:
         if char in vowels:
             number_vowels += 1
     return f"The number of vowel in '{word}' is: {number_vowels}"

print(task9_count_vowels("apple"))



# 10
def task10_multiply_list(numbers):
    total_num = 1
    for number in numbers:
	    total_num *= number
    return f"The prodect of {numbers} is {total_num}"

print(task10_multiply_list([1, 2, 3, 4, ]))





# 11
def task11_reverse_string(text):
    return f"The reverse of '{text}' is {text[::-1]}"

print(task11_reverse_string("hello"))





# 12
def task12_is_prime(n):
    is_prime = None
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
        else:
            return True
   # return f"Is prime is: {is_prime}"

print(task12_is_prime(10))





variable = "This is a global variable"
# 13
def task13_scope_demo():
    variable = "This is a local variable"

print (variable)
print(variable)




# 14
def task14_sum_list(numbers):
    total = 0
    for number in numbers:
        total += number
    return f"The sum of {numbers} is: {total}"

print(task14_sum_list([1, 2, 3, 4]))



# 15
def task15_average_of_list(numbers):
    length_numbers = len(numbers)
    sum_numbers = 0
    average = 0
    for number in numbers:
        sum_numbers += number

    average = sum_numbers / length_numbers
    return f"The average of {numbers} is: {average}"


print(task15_average_of_list([1, 2, 3, 4]))


# 16
def task16_factorial(n):
    total = 1
    for i in range(1, n + 1):
        total *= i
    return f"The factorial of {n} is {total}"

print(task16_factorial(5))



# 17
def task17_palindrome_check(word):
    """
    Task 17:
    Write a function that checks if a word is a palindrome.
    A palindrome reads the same forwards and backwards.
    Example: palindrome_check("madam") → True
    """
    is_palindrome = word.lower() == word.lower()[::-1]
    return is_palindrome

print(task17_palindrome_check("madam"))





# 18
def task18_convert_minutes_to_hours(minutes):
    """
    Task 18:
    Write a function that accepts minutes as input
    and converts it into hours and minutes.
    Example: 130 minutes → "2 hour(s) 10 minute(s)"
    """
    hour = minutes // 60
    mins = minutes %60
    return f"{hour} hour(s) {mins} minutes(s)"

print(task18_convert_minutes_to_hours(130))




# 19
def task19_find_min(numbers):
    """
    Task 19:
    Write a function that accepts a list of numbers
    and returns the smallest number.
    Do not use Python's built-in min() function.
    """
    smallest = numbers[0]
    if len(numbers) != 0:
        for number in numbers:
            if number < smallest:
                smallest = number
        return f"The smallest number in {numbers} is: {smallest}"
    return "The list is empty!"

print(task19_find_min([10, 4, 6, 2]))

# 20
def task20_simple_interest(principal, rate, time):
    """
    Task 20:
    Write a function that calculates simple interest.
    Formula: (principal * rate * time) / 100
    """
    return (principal * rate * time) / 100

print(task20_simple_interest(2000, 2, 20))

# 21
def task21_calculator(a, b, operation):
    """
    Task 21:
    Write a function that works like a simple calculator.
    It should accept two numbers and an operation (+, -, *, /)
    and return the result.
    Example: calculator(4, 2, "+") → 6
    """
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
	#return a / b 
        if b != 0: 
            return a / b
        else:
            "Error: Division by zero"
    else:
        return "Invalid operation"

print(task21_calculator(4, 2, "+"))




# 22
def task22_string_length(text):
    """
    Task 22:
    Write a function that accepts a string
    and returns its length without using len().
    """
    count = 0
    for _ in text:
        count += 1
    return count

print(task22_string_length("text"))




# 23
def task23_grade_student(score):
    """
    Task 23:
    Write a function that accepts a score (0–100)
    and returns the grade based on this scale:
    A: 70–100
    B: 60–69
    C: 50–59
    D: 40–49
    E: 30–39
    F: 0–29
    """
    if 70 <= score <= 100:
        return "A"
    elif 60 <= score <= 69:
        return "B"
    elif 50 <= score <= 59:
        return "C"
    elif 40 <= score <= 49:
        return "D"
    elif 30 <= score <= 39:
        return "E"
    elif 0 <= score <= 29:
        return "F"
    else:
        return "Invalid score"

print(task23_grade_student(70))




# 24
def task24_swap_values(a, b):
    """
    Task 24:
    Write a function that accepts two values
    and returns them swapped.
    Example: swap_values(3, 7) → (7, 3)
    """
    return b, a

print(task24_swap_values(2, 7))



# 25
counter = 0
def task25_scope_counter():
    """
    Task 25:
    Create a counter function that uses a global variable.
    Each time the function is called, it should increase
    the counter by 1 and print the current count.
    This demonstrates modifying global variables inside functions.
    """
    global counter
    counter += 1
    print("Current count:", counter)

task25_scope_counter()

# ================================
# ADDITIONAL 25 FUNCTION TASKS
# ================================

# 26
def task26_calculate_bmi(weight, height):
    """
    Task 26:
    Write a function that accepts weight (kg) and height (m),
    and returns the Body Mass Index (BMI).
    Formula: BMI = weight / (height^2)
    Round the result to 2 decimal places.
    """
    bmi = weight / (height ** 2)
    return round(bmi, 2)

print(task26_calculate_bmi(10, 5))






# 27
def task27_discounted_price(price, discount_percent):
    """
    Task 27:
    Write a function that accepts an item's price and discount percentage,
    and returns the final price after discount.
    Example: discounted_price(1000, 20) → 800
    """
    discount = (price * discount_percent) / 100
    return price - discount

print(task27_discounted_price(1000, 20))



# 28
def task28_movie_ticket_price(age):
    """
    Task 28:
    Write a function that determines ticket price based on age:
    - Age < 12: 500
    - 12 <= Age < 18: 700
    - 18 <= Age < 60: 1000
    - Age >= 60: 600
    Return the ticket price.
    """
    if age < 12:
        return 500
    elif age < 18:
        return 700
    elif age < 60:
        return 1000
    else:
        return 600

print(task28_movie_ticket_price(23))


# 29
def task29_shopping_total(prices):
    """
    Task 29:
    Write a function that accepts a list of item prices
    and returns the total cost of all items.
    """
    total = 0
    for p in prices:
        total += p
    return f"The sum of {prices} is: {total}"

print(task29_shopping_total([1000, 2000, 100]))



# 30
def task30_convert_to_seconds(hours, minutes, seconds):
    """
    Task 30:
    Write a function that accepts hours, minutes, and seconds
    and converts the entire time to total seconds.
    Example: 1h 1m 1s → 3661 seconds
    """
    
    return (hours * 3600) + (minutes * 60) + seconds

print(task30_convert_to_seconds(1, 1, 1))



# 31
def task31_find_median(numbers):
    """
    Task 31:
    Write a function that accepts a list of numbers
    and returns the median value.
    (Hint: Sort the list first, then handle odd/even length cases.)
    """
    numbers = sorted(numbers)
    n = len(numbers)
    if n == 0:
        return None
    mid = n // 2
    if n % 2 == 0:
        return (numbers[mid - 1] + numbers[mid]) / 2
    else:
        return numbers[mid]

print(task31_find_median([2, 4, 1, 5, 7]))



# 32
def task32_parking_fee(hours):
    """
    Task 32:
    Write a function that calculates parking fees:
    - First 2 hours: 200 Naira flat
    - Every additional hour: 100 Naira
    Example: parking_fee(5) → 200 + 3*100 = 500
    """
    if hours <= 2:
        return 200
    else:
        return 200 + (hours - 2) * 100

print(task32_parking_fee(5))


# 33
def task33_word_count(sentence):
    """
    Task 33:
    Write a function that accepts a sentence
    and returns the number of words in it.
    Example: "I love Python" → 3
    """
    words = sentence.split()
    return len(words)

print(task33_word_count("I love python"))


# 34
def task34_capitalize_names(names):
    """
    Task 34:
    Write a function that accepts a list of names in lowercase
    and returns a new list with each name capitalized.
    Example: ["john", "mary"] → ["John", "Mary"]
    """
    return [name.capitalize() for name in names]

print(task34_capitalize_names(["john", "mary"]))



# 35
def task35_student_pass_fail(score):
    """
    Task 35:
    Write a function that accepts a student's score
    and returns "Pass" if score >= 50, otherwise "Fail".
    """
    return "Pass" if score >= 50 else "Fail"

print(task35_student_pass_fail(50))




# 36
def task36_calculate_fine(days_late):
    """
    Task 36:
    Write a function that calculates library book fine:
    - First 5 days: 20 per day
    - 6–10 days: 50 per day
    - Beyond 10 days: 100 per day
    Example: calculate_fine(7) → 5*20 + 2*50 = 200
    """
    fine = 0
    if days_late <= 5:
        fine = days_late * 20
    elif days_late <= 10:
        fine = (5 * 20) + (days_late - 5) * 50
    else:
        fine = (5 * 20) + (5 * 50) + (days_late - 10) * 100
    return fine

print(task36_calculate_fine(7))

# 37
def task37_convert_currency(amount, rate):
    """
    Task 37:
    Write a function that converts money from one currency to another
    using a given conversion rate.
    Example: convert_currency(100, 1500) → 150000
    """
    return amount * rate

print(task37_convert_currency(100, 1500))



# 38
def task38_gas_station_bill(liters, price_per_liter):
    """
    Task 38:
    Write a function that accepts the number of liters purchased
    and the price per liter, then returns the total cost.
    """
    return liters * price_per_liter


print(task38_gas_station_bill(1, 980))
# 39
def task39_is_leap_year(year):
    """
    Task 39:
    Write a function that accepts a year and returns True if it is a leap year,
    otherwise False.
    Rule: Year divisible by 4 → leap year, but divisible by 100 → not leap,
    unless divisible by 400.
    """
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False

    return year


print(task39_is_leap_year(100))



# 40
def task40_password_strength(password):
    """
    Task 40:
    Write a function that checks password strength:
    - Length >= 8
    - Contains at least one digit
    - Contains at least one uppercase letter
    Return "Strong" if all conditions are met, otherwise "Weak".
    """
    has_digit = any(ch.isdigit() for ch in password)
    has_upper = any(ch.isupper() for ch in password)
    if len(password) >= 8 and has_digit and has_upper:
        return "Strong"
    else:
        return "Weak"


# 41
def task41_shirt_order(quantity, price_per_shirt, discount_threshold=10, discount_rate=0.1):
    """
    Task 41:
    Write a function to calculate the total price of a shirt order.
    - If quantity >= discount_threshold, apply discount_rate.
    Example: shirt_order(12, 2000) → discounted price
    """
    total = quantity * price_per_shirt
    if quantity >= discount_threshold:
        total -= total * discount_rate
    return total

    
print(task41_shirt_order(12, 2000, discount_threshold=10, discount_rate=0.1))



# 42
def task42_find_mode(numbers):
    """
    Task 42:
    Write a function that finds the mode (most frequent number) in a list.
    If there are multiple modes, return any one of them.
    """
    freq = {}
    for n in numbers:
        freq[n] = freq.get(n, 0) + 1
    max_count = max(freq.values())
    for num, count in freq.items():
        if count == max_count:
            return num

print(task42_find_mode([2, 7, 1, 20, 3]))



# 43
def task43_student_average(scores):
    """
    Task 43:
    Write a function that accepts a dictionary of subject:score
    and returns the student's average score.
    Example: {"math": 80, "english": 70} → 75.0
    """
    total = 0
    count = 0
    for score in scores.values():
        total += score
        count += 1
    return total / count if count > 0 else 0

print(task43_student_average({"math": 80, "english": 70}))


# 44
def task44_calculate_age(current_year, birth_year):
    """
    Task 44:
    Write a function that accepts current year and birth year,
    and returns the age.
    Example: calculate_age(2025, 2000) → 25
    """
    return current_year - birth_year

print(task44_calculate_age(2025, 2000))


# 45
def task45_salary_after_tax(salary, tax_rate=0.15):
    """
    Task 45:
    Write a function that calculates net salary after deducting tax.
    Example: salary_after_tax(100000) → 85000
    """
    return salary - (salary * tax_rate)


print(task45_salary_after_tax(100000, tax_rate=0.15))



# 46
def task46_water_bill(units):
    """
    Task 46:
    Write a function to calculate water bill based on units:
    - First 30 units → 50 per unit
    - Next 20 units → 75 per unit
    - Beyond 50 units → 100 per unit
    """
    bill = 0
    if units <= 30:
        bill = units * 50
    elif units <= 50:
        bill = (30 * 50) + (units - 30) * 75
    else:
        bill = (30 * 50) + (20 * 75) + (units - 50) * 100
    return bill

print(task46_water_bill(30))


# 47
def task47_find_longest_word(sentence):
    """
    Task 47:
    Write a function that accepts a sentence
    and returns the longest word in it.
    Example: "I love programming" → "programming"
    """
    words = sentence.split()
    longest = words[0] if words else ""
    for word in words:
        if len(word) > len(longest):
            longest = word
    return longest

print(task47_find_longest_word("i love programming"))
# 48



def task48_banking_withdraw(balance, withdraw_amount):
    """
    Task 48:
    Write a function to simulate ATM withdrawal.
    - If withdraw_amount <= balance, return new balance
    - Otherwise return "Insufficient funds"
    """
    if withdraw_amount <= balance:
        return balance - withdraw_amount
    else:
        return "Insufficient funds"

print(task48_banking_withdraw(1000, 500))



# 49
def task49_calculate_grade_point(score):
    """
    Task 49:
    Write a function that converts score (0–100) into grade points:
    - 70–100 → 5
    - 60–69 → 4
    - 50–59 → 3
    - 45–49 → 2
    - 40–44 → 1
    - <40 → 0
    """
    if 70 <= score <= 100:
        return 5
    elif 60 <= score <= 69:
        return 4
    elif 50 <= score <= 59:
        return 3
    elif 45 <= score <= 49:
        return 2
    elif 40 <= score <= 44:
        return 1
    elif 0 <= score < 40:
        return 0
    else:
        return "Invalid score"

print(task49_calculate_grade_point(20))


# 50
def task50_weather_advice(temperature, raining):
    """
    Task 50:
    Write a function that gives advice based on weather:
    - If raining → "Take an umbrella"
    - Else if temperature > 30 → "Wear light clothes"
    - Else if temperature < 15 → "Wear a jacket"
    - Else → "Weather is fine"
    """
    if raining:
        return "Take an umbrella"
    elif temperature > 30:
        return "Wear light clothes"
    elif temperature < 15:
        return "Wear a jacket"
    else:
        pass 
    return "Weather is fine"

print(task50_weather_advice(1000, 30))
