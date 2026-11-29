def on(letters):
    mapping = {'A': 1, 'B': 3, 'C': 2, 'D': 4, 'E': 6,'F': 7, 'G': 5, 'H': 8, 'I': 0, 'J': 9}

    num1 = int(mapping[letters[0]] * 10 + mapping[letters[1]])
    num2 = int(mapping[letters[2]] * 10 + mapping[letters[3]])

    return num1 * num2