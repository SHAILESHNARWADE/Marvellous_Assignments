# Write a program which accepts one number and print multiplication table of that number.
No = int(input("enter Number:"))

def MultiplicationTable(No):
  result = []
  for i in range(1,11):
     result.append(No * i)
  return result   

print(MultiplicationTable(No))



