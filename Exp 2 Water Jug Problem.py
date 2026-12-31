a = int(input("Enter first jug capacity: "))
b = int(input("Enter second jug capacity: "))
target = int(input("Enter target: "))

x = 0
y = 0

while x != target:
    if x == 0:
        x = a
    elif y == b:
        y = 0
    else:
        t = min(x, b-y)
        x -= t
        y += t
    print(x, y)
