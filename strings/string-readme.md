ppe-ccne-zts
Pranit Gupte
10:31 AM
Homework : 
check if the given string is palindrome
Pranit Gupte
10:33 AM
aString = 'madam'

length = len(aString)

lastIndex = length-1

index = 0

while index <= lastIndex:
    print(aString[index], end='')
    index += 1

print("\n\n")
while lastIndex >= 0 :
    print(aString[lastIndex], end='')
    lastIndex -= 1
Pranit Gupte
10:37 AM
greeting = "Hello"+ " " + "World"

print(greeting)

firstName = input("Enter your first name: ")
lastName = input("Enter your last name: ")

fullName = firstName + " " + lastName

print(fullName)
print(len(fullName))
Pranit Gupte
11:08 AM
text = 'Hello World'

i = text.find('World')
print(i)
wordLength = len('World')
print(wordLength)

wordToReplace = text[i:len(text)]
print(wordToReplace)

wordToReplaceWith = input("Enter word to replace with")

newString = text.replace(wordToReplace, wordToReplaceWith)
print(newString)
Pranit Gupte
11:09 AM
text = 'Hello World'

i = text.find('World')
print(i)
wordLength = len('World')
print(wordLength)

wordToReplace = text[i:len(text)]
print(wordToReplace)

wordToReplaceWith = input("Enter word to replace with")

newString = text.replace(wordToReplace, wordToReplaceWith)
print(newString)
Pranit Gupte
11:18 AM
## STRING METHODS ##

# There are many methods that work on string data type.

my_string = "Hello, World!"

# Accessing characters by index (0-based indexing)

# access characters in a string using their index within square brackets.

first_char = my_string[0]  # Output: 'H'
last_char = my_string[-1]  # Output: '!'

print('first char : ', first_char)
print('last char : ' + last_char)

length = len(my_string)
index_lastchar = length - 1

print('string length = ', length)
print(index_lastchar)
print('last char : ' + my_string[index_lastchar])



## SLICING ##

# extract a substring from a string using slicing.
# Slicing uses a colon (':') -
# to specify the start and end index of the substring.

substring = my_string[7:12]  # Output: 'World'

print('substring : ', substring)


## EXAMPLE CODE ##

'''
CODE FOR PALINDROME STRING

aString = 'madam'
anotherString = ""
length = len(aString)

lastIndex = length-1

while lastIndex >= 0 :
    anotherString = str(anotherString) + aString[lastIndex] # concatenation
    print(anotherString)
    lastIndex = lastIndex - 1
s
if anotherString == aString :
    print(anotherString)
    print('string is palindrome')
else :
    print('something is wrong')
'''

# CONCATENATING STRINGS (using the + operator) ##

# It is a process of adding(appending) one string at the end of another string.

# The + operator is used to concatenate (join) multiple strings into a -
# single string.

greeting = "Hello" + " " + "World" # Hello World

firstName = 'Pranit'
lastName = "Gupte"

fullName = firstName + " " + lastName

print('concatenated string : ', fullName)


## len() METHOD ##

# The len() method returns the length of a string (the number of characters -
# in the string).

string_length = len(my_string)  # Output: 13

print("length of string : ", string_length)

text = "Hello, World"


## upper() METHOD ##

# The upper() method converts all characters in a string to uppercase.

uppercase_string = text.upper()  # Output: 'HELLO, WORLD!'

print(uppercase_string)


## lower() METHOD ## 

# The lower() method converts all characters in a string to lowercase.

# Useful when you want to compare text without worrying
# about uppercase/lowercase

text = 'hELLO, wORLD'

lowercase_string = text.lower()  # Output: 'hello, world!'

print(lowercase_string)


text = 'hello, world my name is pranit'

## title() METHOD ##

# Converts the first letter of every word to uppercase.

titlecase_string = text.title()

print('Titile Case String = ',titlecase_string) # Output: 'Hello, World My Name is Pranit'

## capitalize() METHOD ##

# Converts the first character to uppercase and the
# remaining characters to lowercase.

text = "hello WORLD"
print(text.capitalize())


## strip() METHOD ##

# The strip() method removes leading and trailing whitespaces -
# (spaces, tabs, newlines) from a string.

# It does not remove spaces between words.

string_with_spaces = "  Hello, World!  "

stripped_string = string_with_spaces.strip()  # Output: 'Hello, World!'

print('string with white space =',string_with_spaces)

print('string without white space =',stripped_string,sep="")


## replace() METHOD ##

# The replace() method replaces all occurrences of a substring with -
# another substring in a string.

text = 'Hello, Hello hello Hello ,World !!!'

replaced_string = text.replace("Hello", "Hi")  # Output:

print('replaced string : ', replaced_string)

# Limiting replacements : specify how many replacements should happen:

print(my_string.replace("Hello", "Hi", 2))

## split() METHOD ##

# The split() method splits a string into a list of substrings based -
# on a delimiter (a separator).

#my_string = "Hello, World!"

words = text.split(" ")  # Output: ['Hello', ' World!']
#words[2] = 'hi'
print("Split = ",words)


text = 'Hello, Hello hello Hello ,World !!!'

## find() METHOD ##

# The find() method finds the index of the first occurrence of a
# substring within a string.

# It returns the index of the first character of the
# substring
priyanka gandham
11:19 AM
Hello Pranit, I need to drop of due to some urgent work. Thank You
Rahul Dound
11:22 AM
Hello sir can you paste the content again
Pranit Gupte
11:24 AM
## STRING METHODS ##

# There are many methods that work on string data type.

my_string = "Hello, World!"

# Accessing characters by index (0-based indexing)

# access characters in a string using their index within square brackets.

first_char = my_string[0]  # Output: 'H'
last_char = my_string[-1]  # Output: '!'

print('first char : ', first_char)
print('last char : ' + last_char)

length = len(my_string)
index_lastchar = length - 1

print('string length = ', length)
print(index_lastchar)
print('last char : ' + my_string[index_lastchar])



## SLICING ##

# extract a substring from a string using slicing.
# Slicing uses a colon (':') -
# to specify the start and end index of the substring.

substring = my_string[7:12]  # Output: 'World'

print('substring : ', substring)


## EXAMPLE CODE ##

'''
CODE FOR PALINDROME STRING

aString = 'madam'
anotherString = ""
length = len(aString)

lastIndex = length-1

while lastIndex >= 0 :
    anotherString = str(anotherString) + aString[lastIndex] # concatenation
    print(anotherString)
    lastIndex = lastIndex - 1
s
if anotherString == aString :
    print(anotherString)
    print('string is palindrome')
else :
    print('something is wrong')
'''

# CONCATENATING STRINGS (using the + operator) ##

# It is a process of adding(appending) one string at the end of another string.

# The + operator is used to concatenate (join) multiple strings into a -
# single string.

greeting = "Hello" + " " + "World" # Hello World

firstName = 'Pranit'
lastName = "Gupte"

fullName = firstName + " " + lastName

print('concatenated string : ', fullName)


## len() METHOD ##

# The len() method returns the length of a string (the number of characters -
# in the string).

string_length = len(my_string)  # Output: 13

print("length of string : ", string_length)

text = "Hello, World"


## upper() METHOD ##

# The upper() method converts all characters in a string to uppercase.

uppercase_string = text.upper()  # Output: 'HELLO, WORLD!'

print(uppercase_string)


## lower() METHOD ## 

# The lower() method converts all characters in a string to lowercase.

# Useful when you want to compare text without worrying
# about uppercase/lowercase

text = 'hELLO, wORLD'

lowercase_string = text.lower()  # Output: 'hello, world!'

print(lowercase_string)


text = 'hello, world my name is pranit'

## title() METHOD ##

# Converts the first letter of every word to uppercase.

titlecase_string = text.title()

print('Titile Case String = ',titlecase_string) # Output: 'Hello, World My Name is Pranit'

## capitalize() METHOD ##

# Converts the first character to uppercase and the
# remaining characters to lowercase.

text = "hello WORLD"
print(text.capitalize())


## strip() METHOD ##

# The strip() method removes leading and trailing whitespaces -
# (spaces, tabs, newlines) from a string.

# It does not remove spaces between words.

string_with_spaces = "  Hello, World!  "

stripped_string = string_with_spaces.strip()  # Output: 'Hello, World!'

print('string with white space =',string_with_spaces)

print('string without white space =',stripped_string,sep="")


## replace() METHOD ##

# The replace() method replaces all occurrences of a substring with -
# another substring in a string.

text = 'Hello, Hello hello Hello ,World !!!'

replaced_string = text.replace("Hello", "Hi")  # Output:

print('replaced string : ', replaced_string)

# Limiting replacements : specify how many replacements should happen:

print(my_string.replace("Hello", "Hi", 2))

## split() METHOD ##

# The split() method splits a string into a list of substrings based -
# on a delimiter (a separator).

#my_string = "Hello, World!"

words = text.split(" ")  # Output: ['Hello', ' World!']
#words[2] = 'hi'
print("Split = ",words)


text = 'Hello, Hello hello Hello ,World !!!'

## find() METHOD ##

# The find() method finds the index of the first occurrence of a
# substring within a string.

# It returns the index of the first character of the
# substring
11:35 AM
WIP, need 2-3 mins more

