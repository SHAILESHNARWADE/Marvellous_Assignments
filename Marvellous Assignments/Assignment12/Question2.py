# Write a program which accepts one number and prints it's factors

No = int(input("Enter a number: "))

print("Factors of", No, "are:")

for i in range(1, No + 1):
    if No % i == 0:
        print(i)
