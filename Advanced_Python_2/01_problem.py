# take input from student about their name , marks, ph.No and print using format
name = input("Enter your name : ")
marks= int(input("Enter your Marks : "))
Phone_Number= int(input("Enter your Phone Number : "))

stu_detail = "My name is {}. I got {} marks in Maths. My phone Number is {}".format(name,marks,Phone_Number)

print(stu_detail)