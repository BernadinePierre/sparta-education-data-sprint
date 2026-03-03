#Lists - ordered, mutable collections of values.

trainee_list = ["Bernadine", "Luis", "Kojo", "Deepa"]
print(trainee_list)

# Indexing
print(trainee_list[0]) # print first element
print(trainee_list[-1]) # print last element
print(trainee_list[:3]) # print up to third index (stop before hitting 3)
print(trainee_list[2:]) # print from the second index

# Check if specific value is in the list
print("Bernadine" in trainee_list) # Output is Bool (True or False)

# Change element of list
trainee_list[0] = "Abbas"
print(trainee_list[0])

trainee_list[2] = "Luke"
print(trainee_list)

# Length of list
print(len(trainee_list))

# List methods
num_list = [1, 5, 6, 3, 75, 2]
print(num_list)

# insrt 450 at the second element of the list
num_list.insert(2, 450)
print(num_list)

# remove last element of list - if arguments left blank
num_list.pop(0)
print(num_list)

# sort a list --> smallest to largest
num_list.sort()
print(num_list)

# add element to the end of a list
num_list.append(45)
print(num_list)

#Slicing - Slice returns a portion of a list from Initial to End at a step size of IndexStep

#Syntax for slicing --> List[Initial : End : IndexStep]
my_list = [10, 20, 30, 40, 50, 60, 70]

# Show entire list
#Start at 1st number, end at 2nd number and step by 3rd number
print(my_list[::])

print(my_list[-7::1]) #Index step of 1 = hit every step = every element is included
print(my_list[-7::2])
print(my_list[-7::3])