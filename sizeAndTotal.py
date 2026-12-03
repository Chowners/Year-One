numbers = []

def total(numbers):
    tot = 0
    for i in range(0,len(numbers)):
        tot += numbers[i]
    return tot

def largest(numbers):
    tot = numbers[1]
    for i in range(0,len(numbers)):
        if tot < numbers[i]:
            tot = numbers[i]
    return tot

def smallest(numbers):
    tot = numbers[1]
    for i in range(0,len(numbers)):
        if tot > numbers[i]:
            tot = numbers[i]
    return tot
    

num1 = int(input("Enter number: "))
numbers.append(num1)
num2 = int(input("Enter number: "))
numbers.append(num2)
num3 = int(input("Enter number: "))
numbers.append(num3)

print("Largest: ",largest(numbers))
print("Smallest: ",smallest(numbers))
print("Total: ",total(numbers))