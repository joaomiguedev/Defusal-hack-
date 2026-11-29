def on(letters,color1,color2,color3,color4,color5):
    def valcolor(color):
        if color == 'red':
            return 0
        elif color == 'green':
            return 0
        elif color == 'blue':
            return 1
        elif color == 'yellow':
            return 2
        elif color == 'white':
            return 3

    num1 = valcolor(color1) + valcolor(color2) + valcolor(color3) + valcolor(color4) + valcolor(color5)
    mapping = {'R': 1, 'G': 3, 'B': 2, 'Y': 3, 'W': 4}
    num2 = int(mapping[letters[0]] + mapping[letters[1]] + mapping[letters[2]] + mapping[letters[3]]+ mapping[letters[4]])
    return num2 - num1

#letters = 'WWWRB'
   
#print(on(letters,'blue','blue','blue','white','blue'))