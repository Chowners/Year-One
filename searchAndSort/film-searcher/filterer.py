# filters the user's input and returns the thing to filter by
def picker(filterby):
    if filterby == 0:
        return "genre"
    elif filterby == 1:
        return "date"
    elif filterby == 2:
        return "rating"
    elif filterby == 3:
        return "length"
    else:
        print("Input invalid!")

# checks each file and using the parameters it checks each line to see if it contains exactly what
# the user wanted. if it finds it then it will print it
def picker2(file,userput,index):
    for line in file:
        line = line.strip()
        parts = line.split(",")    
        party = parts[index]

        if party == userput:
            print(line,"\n")


# prompts user to enter their filter as a number before it is assigned its value throught the filter function
filterby = int(input("filter by genre(0), date (1), rating(2), or length(3): "))
# filter fuction
filter = picker(filterby)
# file variable is the text file
file = open("films.txt","r")

# uses if statements to decide what parameters to pass into picker2 function
if filter == "genre":
    userput = input("Action, Animation, Comedy, Crime, Fantasy: ")
    print("")

    picker2(file,userput,5)

elif filter == "date":
    userput = input("enter date: ")
    print("")

    picker2(file,userput,2)

elif filter == "rating":
    userput = input("enter rating (PG, R, G): ")
    print("")

    picker2(file,userput,3)

elif filter == "length":
    userput = input("enter length: ")
    print("")

    picker2(file,userput,4)

# closes the file
file.close()
