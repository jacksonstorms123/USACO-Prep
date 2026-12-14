characters = input()

frequency = {}

for character in characters:
    if character in frequency:
        frequency[character] =+ 1
    else:
        frequency[character] = 1

print (frequency)