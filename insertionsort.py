import random

# the initial list
mylist = []

# create the list
for m in range(1,50):
    mylist.append(random.randint(1,5000))

def sort_insertion(asendordecend):
    # loops for every item in the list
    for i in range(0,len(mylist) - 1):

        if asendordecend == "descend":

            for i in range(0,len(mylist) - 1):
                if mylist[i] < mylist[i+1]:
                    # swaps two of the list items
                    #  in descending order
                    a = mylist[i]
                    b = mylist[i+1]
                    mylist[i] = b
                    mylist[i+1] = a

                    # give diagnostics
                    print("swapped",b,"and",a)


        elif asendordecend == "ascend":

            for i in range(0,len(mylist) - 1):
                if mylist[i] > mylist[i+1]:
                    # swaps two of the list items
                    #  in ascending order
                    a = mylist[i]
                    b = mylist[i+1]
                    mylist[i] = b
                    mylist[i+1] = a
                    
                    # give diagnostics
                    print("swapped",b,"and",a)

                
        else:
            print("No pass needed.")
           

asendordecend = input("ascending or descending: ")
sort_insertion(asendordecend)
print(mylist)