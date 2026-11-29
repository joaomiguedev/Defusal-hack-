def on(fuses1,fuses2,fuses3,fuses4):
    def val(fuses):
        if fuses == 'No Wire':
            return '0'
        elif fuses == 'Red':
            return '1'
        elif fuses == 'yellow':
            return '2'
        elif fuses == 'green':
            return '3'
        elif fuses == 'blue':
            return '4'

    return val(fuses1)+val(fuses2)+val(fuses3)+val(fuses4)