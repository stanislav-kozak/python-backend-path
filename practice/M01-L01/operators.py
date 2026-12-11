print(7 / 2)  # 3.5: / always returns a float
print(7 // 2)  # 3: floor division
print(-7 // 2)  # -4: floors toward minus infinity, not toward zero
print(7 % 3)  # 1
print(2**10)  # 1024: power (JS: 2 ** 10 too)

age = 25
print(18 <= age < 65)  # True: chained comparison
print(age > 18 and age < 65)  # same thing, the long way

name = ""
print(name or "anonymous")  # anonymous: `or` returns an operand, like JS ||
print(not name)  # True: empty string is falsy