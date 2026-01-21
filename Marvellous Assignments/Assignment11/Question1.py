# Write a program which accepets one number and checks weather it is prime or not.

No = int(input("Enter a number: "))

if No <= 1:
    print(No, "is not a prime number")
else:
    for i in range(2, int(No**0.5) + 1):
        if No % i == 0:
            print(No, "is not a prime number")
            break
    else:
        print(No, "is a prime number")

