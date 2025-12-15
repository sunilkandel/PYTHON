#Time Countdown Function using python
import time

my_time = int(input("Enter your time in seconds: "))

# for i in range (my_time, 0, -1 ):
#     print(i)
#     time.sleep(1)
    
# print("Times Up!!")

for i in reversed(range (0,my_time)):
    sec = i % 60
    print(f"00:00:{sec:02}") #:02 means adding 0 padding in one digit number like if there is 9 then it will be 09
    time.sleep(1)
    
print("Times Up!!")



sec = 1 % 60
print(f"00:00:{sec:02}") 