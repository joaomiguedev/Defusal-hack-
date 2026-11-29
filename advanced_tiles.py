
from decimal import Decimal, ROUND_HALF_UP


PATHS = {
    "red": {
        "blue": ("-", {"red": 6, "green": 12, "blue": 7, "yellow": 11}),
        "yellow": ("*", {"red": 4, "green": 1, "blue": 14, "yellow": 16}),
        "green": ("+", {"red": 6, "green": 9, "blue": 9, "yellow": 5}),
        "red": ("/", {"red": 1, "green": 2, "blue": 3, "yellow": 4})
    },
    "green": {
        "red": ("/", {"red": 4, "green": 1, "blue": 2, "yellow": 3}),
        "blue": ("*", {"red": 5, "green": 7, "blue": 13, "yellow": 15}),
        "green": ("-", {"red": 5, "green": 8, "blue": 6, "yellow": 10}),
        "yellow": ("+", {"red": 7, "green": 6, "blue": 10, "yellow": 6})
    },
    "blue": {
        "red": ("-", {"red": 1, "green": 2, "blue": 8, "yellow": 9}),
        "green": ("*", {"red": 3, "green": 5, "blue": 15, "yellow": 13}),
        "blue": ("/", {"red": 8, "green": 4, "blue": 1, "yellow": 2}),
        "yellow": ("+", {"red": 8, "green": 10, "blue": 12, "yellow": 7})
    },
    "yellow": {
        "red": ("*", {"red": 7, "green": 6, "blue": 16, "yellow": 14}),
        "green": ("/", {"red": 2, "green": 3, "blue": 4, "yellow": 1}),
        "blue": ("+", {"red": 8, "green": 10, "blue": 5, "yellow": 12}),
        "yellow": ("-", {"red": 2, "green": 3, "blue": 4, "yellow": 11})
    }
}


def on(serial, colors):
    colors = [c.lower() for c in colors]

    if len(colors) != 3:
        raise ValueError("Enter exactly 3 colors.")

    if any(c not in PATHS for c in colors):
        raise ValueError("Invalid color.")

    digits = [int(c) for c in serial if c.isdigit()]

    if len(digits) < 3:
        raise ValueError("Serial needs at least 3 digits.")

    start_color, middle_color, right_color = colors

    if start_color == "yellow":
        start = sum(digits)
    else:
        start = digits[["red", "green", "blue"].index(start_color)]

    operator, numbers = PATHS[start_color][middle_color]
    number = numbers[right_color]

    a = Decimal(start)
    b = Decimal(number)

    if operator == "+":
        result = a + b
    elif operator == "-":
        result = a - b
    elif operator == "*":
        result = a * b
    elif operator == "/":
        result = a / b

    return int(result.quantize(
        Decimal("1"),
        rounding=ROUND_HALF_UP
    ))

serial='3G2J1K'
left='red'
middle = 'blue'
right= 'red'

#print(on(serial, [left, middle, right]))