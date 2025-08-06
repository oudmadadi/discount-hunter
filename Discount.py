a = int(input("Enter the price:"))
if (50000 <= a):
    b = 0.2
elif (20000 <= a < 50000):
    b = 0.1
else:
    b = 0
c = a * (1 - b)
print (int(c))
