text = input("Enter a text: ")

for character in text:
    if character.isdigit():
        continue
    print(character, end="")
