def on(text, serial):
    digits = [int(ch) for ch in serial if ch.isdigit()]
    offset = sum(digits) % 26

    result = ""

    for ch in text.lower():
        if 'a' <= ch <= 'z':
            position = ord(ch) - ord('a')
            new_position = (position - offset) % 26
            result += chr(new_position + ord('a'))
        else:
            result += ch

    return result

#serial='890'
#text = 'erdv'
#print(on(text,serial))