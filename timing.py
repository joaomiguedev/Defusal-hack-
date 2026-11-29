def solve(numbers, letters):
    letter_values = {'A': 2,'B': 3,'C': 7,'D': 6,'E': 4}

    # Split numbers into individual digits
    number_sum = sum(int(digit)for number in numbers for digit in str(number))

    # Split combined letters
    letter_sum = sum(letter_values[letter] for group in letters for letter in group.upper())

    result = number_sum * letter_sum

    if result <= 9:
        color = "Blue"
    elif result <= 19:
        color = "Red"
    elif result <= 29:
        color = "Yellow"
    elif result <= 39:
        color = "Red"
    elif result <= 49:
        color = "Blue"
    elif result <= 59:
        color = "Yellow"
    elif result <= 99:
        color = "Green"
    else:
        color = "Blue"

    #print("Number sum:", number_sum)
    #print("Letter sum:", letter_sum)
    #print("Result:", result)
    return "wait for " + color

#não solve([5, 0], ["C", "A"])
#sim solve([50], ["CA"])