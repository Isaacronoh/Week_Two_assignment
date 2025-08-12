# create my_list
my_list=[]

# Append
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print("After appending", my_list)

# insert
my_list.insert(1,15)
print("after inserting",my_list)

# Extend
New_list=[50, 60, 70]
my_list.extend(New_list)
print("after extending",my_list)

# Deleting the last element

del my_list[-1]
print("after deletion",my_list)

# Sort
my_list.sort()
print("after Sorting",my_list)

# index 30
my_list.index(30)
print("index 30 is ",my_list.index(30))