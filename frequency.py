
list1 = [12, 44, 55, 2, 5, 32, 2, 44]
freq = {}

for i in list1:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

print(freq)