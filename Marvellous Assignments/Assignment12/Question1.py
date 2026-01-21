# Write a program which accepts one character and checks whether it is vowel or consonant.

No = input("Enter a character: ").lower()

if No in 'aeiou':
    print(No, "is a vowel")
else:
    print(No, "is a consonant")
