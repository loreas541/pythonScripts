import math

unit = "cm"
a=18
b=12
c=10

s = (a+b+c)/2
area = math.sqrt(s*(s-a)*(s-b)*(s-c))

print(f"Triangle has semiperimeter {s} {unit} and area {area:.2f} {unit}²")

