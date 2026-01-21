# Write a program which accepts one number and checks weather it is devisible by 3 and 5

No = int(input("Enter Number: "))

def CheckDivisible(No):
   
   if No % 3 == 0 and No % 5 == 0:
     print("it is Divisible by 3 and 5")

   else:
      print("It is not divisible by 3 and 5")  

Result = CheckDivisible(No)      


      

