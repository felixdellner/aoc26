from collections import Counter

file = open("inputday1.txt")


lines = file.read().splitlines()

print(Counter(lines))


file.close()