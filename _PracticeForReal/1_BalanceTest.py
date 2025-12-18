

evenCount = 0
oddCount = 0
isRunning = True;
while isRunning:
    num = int(input("Enter a number (0 to quit): "))

    if num == 0:
        isRunning = False
        break

    if num % 2 == 0:
        evenCount += 1
    else :
        oddCount += 1


print("The number count:")
print("Even number:", evenCount)
print("Odd number:", oddCount)
