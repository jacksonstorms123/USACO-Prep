scores = [90, 95, 100]

average = sum(scores) / 3

if average >= 95:
    print ("FULL")
elif average >= 85:
    print ("PARTIAL")
elif average >= 70:
    print ("MINIMAL")
else:
    print ("NONE")