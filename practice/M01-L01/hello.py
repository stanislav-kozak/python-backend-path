# A comment starts with #. There are no /* block comments */.
name = "Ada"
age = 36

if age >= 18:
    print(f"{name} is an adult")  # f-string: like a JS template literal
else:
    print(f"{name} is a minor")

print("done")  # back at the left edge: outside the if/else

count: int = 0
count = "zero"  # Python runs this without complaint
print(count)  # zero