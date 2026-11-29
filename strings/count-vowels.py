input_name = input("Please enter your name: ")

vowelCount = 0
consonantCount = 0
vowels = "aeiouAEIOU"
for char in input_name:
    print("Current char: " + char)
    if char in vowels:
        vowelCount += 1
    else:
        consonantCount += 1

print("Number of vowels: " + str(vowelCount))
print("Number of consonants: " + str(consonantCount))


