word = input("")

vowels = 0

for i in range (len(word)):
    if word.lower()[i] in "aeiou":
        vowels += 1

print (vowels)