import random

# initial list unsorted
ids = []
for i in range (1,5000):
    ids.append(random.randint(1,5000))

order = input("ascend or descend? ").strip().lower()

# get list length
listlength = len(ids)

# loop condition
swapped = True

# continue loops until "swapped" is false
while swapped == True:
    swapped = False

    # compare two values in the list next to each other
    for i in range(0, listlength - 1):

        first = ids[i]
        second = ids[i + 1]

        # sort to asending
        if order == "ascend":
            if first > second:
                # swap them
                ids[i] = second
                ids[i + 1] = first
                swapped = True

        # sort to descending
        elif order == "descend":
            if first < second:
                # swap them
                ids[i] = second
                ids[i + 1] = first
                swapped = True

        else:
            print("enter a valid option!")

        # if it doesnt do any sorting, "swapped" wont
        # be changed back from false and the loop breaks

print(ids)