def on(light1,light2,light3,light4,light5,light6,light7):
    list_light=[light1,light2,light3,light4,light5,light6,light7]
    def see_all_off(list_light):
        for i in list_light:
            if i == 'on':
                return False
        return True
    def all_on(list_light):
        x=0
        for i in list_light:
            if i == 'on':
                x+=1
        return x
    def all_off(list_light):
        x=0
        for i in list_light:
            if i == 'off':
                x+=1
        return x
    click_red=0
    if see_all_off(list_light):
        click_red+=1
    if light2 == 'on' and light7 == 'off':
        click_red+=2
    if light1 == light2 == 'on':
        click_red+=3
    if light1 == light7 == 'off':
        click_red+=4
    if light1 == light3 == 'on':
        click_red+=5
    if all_on(list_light) > 3:
        click_red+=6
    if all_off(list_light) > 4:
        click_red+=7



    return click_red

print(on('off','off','on','off','on','on','on'))