# Write a program which accepts one number and prints binary equivalent.

No = int(input("Enter a number: "))

if No == 0:
    print("Binary equivalent of 0 is: 0")
else:
    binary = ""
    temp = No

    while temp > 0:
        remainder = temp % 2     
        binary = str(remainder) + binary  
        temp = temp // 2          

    print("Binary equivalent of", No, "is:", binary)

