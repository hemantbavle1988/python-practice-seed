# LIST IN PYTHON

# A list is a fundamental data structure used to store an ordered -
# collection of values (also called as elements).

# The value that you store in a collection is called an element.

# List holds multiple elements based on index that starts from 0 and
# we can access each element individually using the index.


## Creating Lists: ##

# We can create a list using square brackets [] and enclosing the
# elements separated by commas.

# list can hold elements of similar or different DTs.

lst = [12, "hello", 3.4, [10,20,30],True,None] # this list holds elements of different DTs.

students = [] # a blank list

## Printing List ##

print('Entire List : ', lst)

## Accessing Elements: ##

# Lists are ordered, meaning each element has a specific position or index.

# Indexing starts from 0, so the first element is at index 0, -
# the second at index 1, and so on.

# If there are 'n' elements in the list the index of Nth element will 'n-1'.


## to access elements in list : ##

    # syntax : variable[index]

first_item = lst[0]  # first_item will be 12

print('first element in list = ', first_item)

second_item = lst[1] # "hello"

third_item = lst[2] # 3.4

fourth_item = lst[3] # [10,20,30] to get 3 from nested list

#"variable[index][index of sublist]"

print('fourth element in list = ', fourth_item)
print('first element in nested list = ', list[3][0])
print('second element in nested list = ', list[3][1])

# also fourth_item[2] will be answer = 30

## Modify Elements in List : ##

# to modify elements in list syntax :  variable[index] = new value
lst[3][0] = 24

list[1] = 'Hello World'

print("updated list = ", list)

# You can use the len(list) function to find the number of elements in the list.

length = len(list)

print("length of list = ", length)

# using while loop on list :

counter = 0

while counter <= length-1 : # counter < length

    #print('element at index',counter, " = ", my_list[counter])
    print(f'element at index {counter} = {list[counter]}')
    #print('element at index {} = {}'.format(counter,my_list[counter]))
    counter = counter + 1



# using for loop on list :

lst = [12, "hello", 3.4, [10,20,30]]

'''
Syntax :
            for aValue in collection :

                excute your code where you can use this aValue
    
'''

for eachElement in lst :
    #print("each Element in list = ",eachElement)
    print(f"each Element in list = {eachElement}")
"""

for variable in list_name:
  # Your code to be executed for each element

"""

# for: This keyword introduces the for loop.

# variable: This is a temporary variable that will hold each item of
# the list during each iteration. You can choose any valid variable name here.

# list_name: This is the name of the list you want to iterate through.

# Your code to be executed for each element: This indented block -
# represents the code that will be executed for each item in the list.

# You can access the current element using the temporary variable (element)
# within this block.


number_list = [1,2,3,4,5]

for a_number in number_list :

    # my code adds 2 to each element of the list
    
    result = a_number + 2
    print('before : ', a_number, 'after : ', result)


# The loop iterates through each element in the list, not the indices.
# If you need the index, you can use the enumerate() function this function -
# provides index and the value at that index.

for index, a_number in enumerate(number_list) :

    print(f'the index is {index} and the element value is {a_number}')










"""

for i,x in enumerate(my_list) :

    if(str(type(x)) == "<class 'int'>") :

        print("index :",i,"& Element :",x*2)

    elif(str(type(x)) == "<class 'str'>") :

        print("index :",i,"& Element :",x.upper())

    else :

        print(x)
"""
