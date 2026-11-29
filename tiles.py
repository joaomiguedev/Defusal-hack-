def on(color,color2):
    def valcolor(color):
        if color == "red":
            return 3
        elif color == "green":
            return 5
        elif color == "blue":
            return 2
        elif color == "yellow":
            return 8
        elif color == "pink":
            return 4
        elif color == "white":
            return 1
    return valcolor(color)+valcolor(color2)