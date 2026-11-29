number_list = [10, 20, 30, 40, 50]
print("List of numbers ", number_list)
print("\n")


string_list = ["Hemant", "is", "Learning", "Python", "for" ,"AI"]
print("List of strings ", string_list)
print("\n")

mixed_list = number_list + string_list
print("Mixed list ", mixed_list)
print("\n")


for i, item in enumerate(mixed_list):
    if type(item) == int:
        print("Item is a number ", item)
    elif type(item) == str:
        print("Item is a string ", item)
    else:
        print("Item is neither a string nor a number ", item)