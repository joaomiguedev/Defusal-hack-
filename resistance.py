def on(band_1,band_2,band_3):
    def colorval(band):
        if band == 'black':
            return 0
        elif band == 'brown':
            return 1
        elif band == 'red':
            return 2
        elif band == 'cyan':
            return 3
        elif band == 'yellow':
            return 4
        elif band == 'green':
            return 5
        elif band == 'blue':
            return 6
        elif band == 'purple':
            return 7
        elif band == 'grey':
            return 8
        elif band == 'white':
            return 9
    def colorvalMult(band):
        if band == 'black':
            return 1
        elif band == 'brown':
            return 10
        elif band == 'red':
            return 100
        elif band == 'cyan':
            return 1000
        elif band == 'yellow':
            return 10000
        elif band == 'green':
            return 100000
        elif band == 'blue':
            return 1000000
        elif band == 'purple':
            return 10000000
    band_1=colorval(band_1)
    band_2=colorval(band_2)
    band_3=colorvalMult(band_3)
    val=str(band_1)+str(band_2)
    val=int(val)
    return val*band_3