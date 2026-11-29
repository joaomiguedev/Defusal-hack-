def on(shapes_list,light_list):
    def shapesval(shapes):
        if shapes == 'Square':
            return -1
        elif shapes == 'Circle':
            return 1
        elif shapes == 'Triangle':
            return 0
    def lightval(light):
        if light == 'Blue':
            return 1
        elif light == 'Yellow':
            return 2
        elif light == 'Red':
            return 3
        elif light == 'Off':
            return 4
    x=0
    y=1
    z=100
    for i in shapes_list:
        x+=shapesval(i)
    for i in light_list:
        y*=lightval(i)
    z+=x*y
    return z


#print(on(['Square','Square','Circle'],['Off','Blue']))