
num = int(input("Enter a number: "))

a, b = 0, 1 

print("Fibonacci series up to", num, "is:")

for _ in range(num):
    if a > num:
        break
    print(a, end=" ")
    a, b = b, a + b
