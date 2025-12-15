#Credit card validator


sum_odd_digit = 0
sum_even_digit = 0
total = 0


# step 1: Remove any spaces and "-" from card number input
card_number = input("Enter your credit card #: ")
card_number = card_number.replace(" ", "")
card_number = card_number.replace("-", "")
card_number = card_number[::-1]


# if len(card_number) <= 13 and len(card_number) > 20:
#     print("Invalid")
    
# step 2: Add all digits in odd places from right to left 
for num in card_number[::2]:
    print(num)
    sum_odd_digit += int(num)



# step 3: Double every second digit from right to left
#       (If result is a two-digit number,
#       add the two-digit number together to get single digit.)
for num in card_number[1::2]:
    num = int(num) * 2
    print(num)
    if num >= 10:
        sum_even_digit += (1 + (num % 10))
        
    else:
        sum_even_digit += num

# step 4: Sum the total of all step-3 and step-4
total = sum_even_digit + sum_odd_digit


# step 5: Check if card number is valid or not (If sum is divisible by 10, the credit card # is valid)
if total % 10 == 0:
    print("VALID CARD NUMBER.")
else:
    print("INVALID CARD NUMBER.")
