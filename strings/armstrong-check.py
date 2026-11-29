input_number = int(input("Enter a number: "))
input_number_string = str(input_number)

power = len(input_number_string)
sumOfDigitsWithPower = 0
for digit in input_number_string:
    sumOfDigitsWithPower +=  pow(int(digit), power)

print("Actual number ", input_number_string)
print("Sum of digits ", sumOfDigitsWithPower)

if(sumOfDigitsWithPower == input_number):
    print("YES, it's an armstrong number.")
else:
    print("NO, it's not an armstrong number")



