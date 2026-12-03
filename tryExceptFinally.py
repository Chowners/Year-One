try:
    a = int(input("Enter a number: "))
    divided = (1 / a) 
    print(divided)

except ZeroDivisionError:
    print("Attempted to divide by zero impossible")

except Exception:
    print("An error occured")

finally:
    print("this is final")