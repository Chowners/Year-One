index_adjusted = 0
list = [9,0,1,2]
multiplied_list = []

for i in range(0,len(list)):
    index_adjusted += 1
    multiplied_value = list[i] * index_adjusted
    multiplied_list.append(multiplied_value)

sum_of_multiplied = sum(multiplied_list)

check_digit = sum_of_multiplied % 10
full_list = list
full_list.append(check_digit)

for i in range(0,len(full_list)):
    print(full_list[i],end="")