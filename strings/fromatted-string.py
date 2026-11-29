input_firstName = input("Enter your first name: ")
input_lastName = input("Enter your last name: ")

print("Printing using +(concatenation)")
print("Your first name is " + input_firstName)
print("Your last name is " + input_lastName)
print("\n")

print("Printing using formatted string")
print(f"Your first name is {input_firstName}")
print(f"Your last name is {input_lastName}")
print("\n")

print("Printing using formatted string(legacy)")
print("Your first name is {0} and last name is {1}".format(input_firstName, input_lastName))
print("\n")