MAX_RETRIES = 3  # a constant by convention only

x, y = 1, 2
x, y = y, x  # swap without a temp variable
print(x, y)  # 2 1

first, *rest = [10, 20, 30]
print(first, rest)  # 10 [20, 30]

total = 0
total += 5  # there is no total++ in Python
total *= MAX_RETRIES
print(total)  # 15

a = b = 0  # chained assignment: both names -> the same 0
print(a, b)  # 0 0