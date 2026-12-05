def calculate_total(a, b, c):
    return a+b+c

def find_largest(a,b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c

print ("Total Production:", calculate_total(120, 85, 150))
print ("Largest Field:", find_largest(120, 85, 150))