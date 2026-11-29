def on(numero):
    list_button = []

    colors = [
        ('red', 'orange'),
        ('yellow', 'green'),
        ('blue', 'purple')
    ]

    # First 3 buttons
    for i in range(3):
        if int(numero[i]) < 6:
            list_button.append(colors[i][0])
        else:
            list_button.append(colors[i][1])

    # Determine the remaining buttons
    remaining = [
        colors[0][1] if list_button[0] == 'red' else colors[0][0],
        colors[1][1] if list_button[1] == 'yellow' else colors[1][0],
        colors[2][1] if list_button[2] == 'blue' else colors[2][0]
    ]

    # Determine column order
    if int(numero[3]) < 7:
        order = [1, 2, 0]
    elif int(numero[4]) < 7:
        order = [2, 1, 0]
    elif int(numero[5]) > 5:
        order = [0, 1, 2]
    else:
        order = [0, 2, 1]

    # Add remaining buttons
    for i in order:
        list_button.append(remaining[i])

    return list_button


#print(on('141226'))