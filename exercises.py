def calculate_area_triangle(base, height):
    return (base * height) / 2

print('Exercise 1:', calculate_area_triangle(10, 5))


def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100

print('Exercise 2:', simple_interest(1000, 5, 2))


def apply_discount(price, percent):
    return price - (price * percent / 100)

print('Exercise 3:', apply_discount(100, 25))


def convert_temperature(temp, unit):
    u = unit.upper()
    if u == 'C':
        return (temp * 9/5) + 32
    if u == 'F':
        return (temp - 32) * 5/9

print('Exercise 4: Convert 0°C to Fahrenheit:', convert_temperature(0, 'C'))
print('Exercise 4: Convert 32°F to Celsius:', convert_temperature(32, 'F'))


def sum_to(n):
    return n * (n + 1) // 2

print('Exercise 5:', sum_to(6))


def largest(a, b, c):
    return max(a, b, c)

print('Exercise 6:', largest(1, 2, 3))


def calculate_tip(bill, percent):
    return bill * percent / 100

print('Exercise 7:', calculate_tip(50, 20))


def product(*nums):
    r = 1
    for x in nums:
        r *= x
    return r

print('Exercise 8:', product(2, 5, 5))


def basic_calculator(a, b, op):
    if op == 'add':
        return a + b
    if op == 'subtract':
        return a - b
    if op == 'multiply':
        return a * b
    if op == 'divide':
        return a / b

print('Exercise 9 Result:', basic_calculator(10, 5, "subtract"))
