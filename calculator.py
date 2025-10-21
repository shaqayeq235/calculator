def show_calculator():
 print ("-"*30)
 print ("-{:^28}-".format("calculator"))
 print ("-"*30)
   
number1 = float(input("Enter the first number:"))
op = input("Enter an poerator:")
number2 =  float(input("Enter the first number:"))

if op == "+":
 print(number1 + number2)
if op == "-":
 print(number1 - number2)
if op == "*":
 print(number1 * number2)
if op == "/" :
 print(number1 / number2)

else :
 print ("invalid operator")

   
show_calculator()