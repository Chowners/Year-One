def thirtyone():
    print(" ",month)
    print("  Mo  Tu  We  Th  Fr  Sa  Su")
    print("  ",end="")
    for i in range(1,8):
        print(i,end="   ")
    print("")
    print("  ",end="")
    for o in range(8,10):
        print(o,end="   ")
    print("",end="") 
    for p in range(10,15):
        print(p,end="  ")
    print("")
    print("  ",end="")
    for a in range(15,22):
        print(a,end="  ")
    print("")
    print("  ",end="")
    for s in range(22,29):
        print(s,end="  ")    
    print("")
    print("  ",end="")
    for d in range(29,32):
        print(d,end="  ")   
    print("")
    print("")
def feb():
    print(" ",month)
    print("  Mo  Tu  We  Th  Fr  Sa  Su")
    print("  ",end="")
    for i in range(1,8):
        print(i,end="   ") 
    print("")
    print("  ",end="")
    for i in range(8,10):
        print(i,end="   ") 
    for i in range(10,15):
        print(i,end="  ") 
    print("")
    print("  ",end="")
    for i in range(15,22):
        print(i,end="  ")
    print("")
    print("  ",end="")
    for i in range(22,29):
        print(i,end="  ") 
def thirty():
    print(" ",month)
    print("  Mo  Tu  We  Th  Fr  Sa  Su")
    print("  ",end="")
    for i in range(1,8):
        print(i,end="   ")
    print("")
    print("  ",end="")
    for o in range(8,10):
        print(o,end="   ")
    print("",end="") 
    for p in range(10,15):
        print(p,end="  ")
    print("")
    print("  ",end="")
    for a in range(15,22):
        print(a,end="  ")
    print("")
    print("  ",end="")
    for s in range(22,29):
        print(s,end="  ")    
    print("")
    print("  ",end="")
    for d in range(29,31):
        print(d,end="  ")   
    print("")
    print("")
month = input("Enter month: ")
if month in ["March","May","July","August","October","December","January"]:
    thirtyone()
elif month in ["April","June","September","November"]:
    thirty()
elif month == "February" or month == "f":
    feb()