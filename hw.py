
a = int(input("enter first value"))
b = int(input("enter second value"))
c = int(input("enter third value"))

print("before swapping")
print("a =", a, "b =", b, "c =", c)
a, b, c = c, a, b
print("after swapping")
print("a =", a, "b =", b, "c =", c)