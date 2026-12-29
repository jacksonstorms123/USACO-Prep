list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

list_one = set(list1)
list_two = set(list2)

duplicates = 0

common = list_one & list_two

print (len(common))