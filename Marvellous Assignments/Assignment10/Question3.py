# Write a program which accepts one number and prints factorial of that numbers.  

No = int(input("Enter Number: "))

Factorial = 1
for i in range(1, No + 1):
    Factorial = Factorial * i  

print(Factorial)



