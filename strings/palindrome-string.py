input_string = input("Please enter a string: ")

length = len(input_string)
lastIndex = length - 1
index = lastIndex

reversedString = ""
print("Length of the string is: ", length)
print("Last Index of the string is: ", lastIndex)
print("Loop start index of the string is: ", index)

while index >= 0:
    reversedString += input_string[index]
    index -= 1

print("Input String ", input_string)
print("Reversed String ", reversedString)

if(input_string == reversedString):
    print("Yes, string is palindrome")
else:
    print("No, string is not palindrome")

