string_to_check = ("Hello Hello! This is python programming class" +
                   " and we are learning string functions")

#1: Print length of the string
length_of_string = len(string_to_check)
print("length of the string: ", length_of_string)

print("\n\n")

#2: Replace a word in string
updated_string = string_to_check.replace("Hello ", "")
print("Updated string is: ", updated_string)

#3: Accessing characters
print("\n\n")
copy_string = string_to_check
firstChar = copy_string[0]
lastChar = copy_string[-1]
last_index = len(copy_string) - 1
lastCharUsingLength = copy_string[last_index]
print("first char: ", firstChar)
print("last char: ", lastChar)
print("last index: ", last_index)
print("last charUsingLength: ", lastCharUsingLength)

#4: slicing
slice_copy_string = string_to_check
substring = slice_copy_string[7:last_index]
print("Original string is: ", string_to_check)
print("Substring is: ", substring)
print("\n\n")

#string casing, strip, replace
uppercase_string = string_to_check.upper()
print("Uppercase is: ", uppercase_string)

title_case_string = string_to_check.title()
print("TitleCase is: ", title_case_string)

lowercase_string = string_to_check.lower()
print("Lowercase is: ", lowercase_string)

updated_string_with_leading_space = string_to_check.replace("Hello", "", 1)
length_of_string_with_leading_space = len(updated_string_with_leading_space)
updated_string_without_leading_space = updated_string_with_leading_space.strip()
length_of_string_without_leading_space = len(updated_string_without_leading_space)
print("Updated string with leading space: ", updated_string_with_leading_space)
print("Length of string with leading space: ", length_of_string_with_leading_space)

print("Updated string without leading space: ", updated_string_without_leading_space)
print("Length of string without leading space: ", length_of_string_without_leading_space)

#6 string split
print("\n\n")
string_to_operate = string_to_check
print("Original string is: ", string_to_operate)
print("Split is: ", string_to_operate.split(" "))
print("\n\n")

#7 string find
string_to_operate = string_to_check
print("Original string is: ", string_to_operate)
print("Find is: ", string_to_operate.find("programming"))

