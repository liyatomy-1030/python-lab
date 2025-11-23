list1 = [int(x) for x in input("List1 (space-separated): ").split()]
list2 = [int(x) for x in input("List2 (space-separated): ").split()]
combined = list1 + list2
evens = sorted([x for x in combined if x % 2 == 0])
odds = sorted([x for x in combined if x % 2 != 0])
result = evens + odds
print(result)
