def on(text,color):
    click_Button=0
    if text == "Nothing":
        click_Button+=1
    elif color == "red":
        click_Button+=2
    elif text == " ":
        click_Button+=3
    elif color == "white":
        click_Button+=4
    elif text == "No Text":
        click_Button+=5
    elif color == "green":
        click_Button+=6
    else:
        click_Button=0

    if click_Button <= 3:
        click='down arrow'
    else:
        click='up arrow'

    cal=[click,click_Button]
    
    return cal

color='red'
text='No t'
print(on(text,color))