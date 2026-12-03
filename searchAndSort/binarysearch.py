sortedlist = [0,1,2,3,4,5,6,7,8,9]

def binarysearch(sortedlist,tofind):
    found = False
    while found != True and len(sortedlist) > 0:
        print(sortedlist,"full")

        length = len(sortedlist)
        diver = int(length / 2)

        mid = sortedlist[diver]

        if mid > tofind:
            for i in range(diver, length):
                sortedlist.pop()

        if mid < tofind:
            for i in range(0, diver + 1):
                sortedlist.pop(0)

        if mid == tofind:
            found = True
            print(sortedlist)
            print("found!")
            return

    print("Not found")

tofind = int(input("What to find: "))
binarysearch(sortedlist,tofind)

