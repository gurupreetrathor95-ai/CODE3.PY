a=int(input("enter your number:"))
b=int(input("enter your number:"))
c=int(input("enter your number:"))

if a >= b and a >= c:
    print("Largest is:", a)
elif b >= a and b >= c:
    print("Largest is:", b)
else:
    print("Largest is:", c)