# Write a Program which contains one function chkGreater() that accept two numbers and prints the greater number.

def chkGreater(a,b):

  if(No1 > No2):
    print(No1,"is greater number")

  elif(No2 > No1): 
    print(No2,"is greater number")
    
  else:
    print("Both are same")  

No1 = int(input("Enter First Number:"))
No2 = int(input("Enter Second Number:"))
  
chkGreater(No1,No2)