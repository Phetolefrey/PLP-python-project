my_list = []

#Appending the elements 10,20,30,40 to my_list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(my_list)

#Where inserted the value 15 at second position
my_list.insert(1, 15)

#Extending my_list using values 50,60,70
my_list.extend([50,60,70])
print(my_list)

#removing last element using pop() method and printing to see results of change
my_list.pop()
print(my_list)

#sorting it out in ascending order and printing to see changes
my_list.sort()
print(my_list)

#Finding and printing index of value 30
indeX_30 = my_list.index(30)
print(indeX_30)