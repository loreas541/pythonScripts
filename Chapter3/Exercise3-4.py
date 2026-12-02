a = [2,28,11,7,40,15]
print("Before: None")
print("-"*20)

for i in range(len(a)):
    print(f"Loop:\t{a[i]}\t{max(a[:i+1])}")
print("-"*20)
print(f"Largest: {max(a)}")

print("\n"*3)
values = []
print("Enter integers to calculate sum and average.\n input 0 to exit.\n")
while True:
    tmp = int(input())
    if tmp == 0:
        break
    values.append(tmp)

print("Calculating sum and average for the above numbers: ")
print(f"Sum = {sum(values):.2f}")
print(f"Count = {len(values)}")
print(f"Average = {sum(values)/len(values)}")
