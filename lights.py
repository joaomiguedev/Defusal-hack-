def on(color,serial_numeber):
    def valcolor(color):
        if color == "red":
            return 5
        elif color == "yellow":
            return 10
        elif color == "blue":
            return 7
        elif color == "green":
            return 4
        elif color == "white":
            return 6
    val=valcolor(color)
    val=val*serial_numeber
    if val <= 9:
        return "red"
    elif val <= 19:
        return "blue"
    elif val <= 29:
        return "yellow"
    elif val <= 39:
        return "green"
    elif val <= 49:
        return "white"
    elif val <= 59:
        return "pink"
    elif val <= 69:
        return "purple"
    elif val <= 79:
        return "brown"
    elif val <= 90:
        return "starting color"