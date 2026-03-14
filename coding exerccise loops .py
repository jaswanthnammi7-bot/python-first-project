numbers = input("enter list of numbers: ")
#34 46 35 45 -3 89
numbers_list=numbers.split()
count=0
for number in numbers_list:
    count +=1
    print(f"the length of the list is : {count}")

for i in range(count): #0 1 2 3 4 5
    numbers_list[i]=int(numbers_list[i])
maximum_number = numbers_list[0]#45
for number in numbers_list:#34 46 35 45 -3 89
    if number > maximum_number:#12 > 45
        maximum_number=number
print(f"the maximum number is : {maximum_number} ")