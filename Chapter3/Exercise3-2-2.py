num1 = 1
num2 = 1

print(f"0 {num1} {num2}", end=" ")

while num1 + num2 < 50:
    tmp = num2
    num2 = num1 + num2
    num1 = tmp
    print(num2, end=" ")
print("\n")