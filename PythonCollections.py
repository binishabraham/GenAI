# Testing collections

from collections import Counter

list_one = [1,2,3,1,2,3,4,5]
print(Counter(list_one))

data_sizes = [0, 1000, 10000, 100000, 1000000]
for size in data_sizes:
    data = [(i,) for i in range(size)]
    print(data)