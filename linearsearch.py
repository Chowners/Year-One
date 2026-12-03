tosearch = []

def create():
    for i in range(0,10):
        tosearch.append(i)

def search():
    for i in range(0,10):
        isit = tosearch[i]
        if isit == desired:
            print("success!",i)
            break
        else:
            print("unsuccessful..",i)

desired = int(input("Enter the number you need to find: "))

create()
search()