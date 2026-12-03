#promps user to input the three numbers
num1 = int(input("Enter your 1st num: "))
num2= int(input("Enter your 2nd num: "))
num3 = int(input("Enter your 3rd num: "))
#finds the average
average = (num1 + num2 + num3) / 3
if num1 > num2:
    num1, num2 = num2, num1
if num1 > num3:
    num1, num3 = num3, num1
if num2 > num3:
    num2, num3 = num3, num2
print(num1)
print(num2)
print(num3)
print(average)