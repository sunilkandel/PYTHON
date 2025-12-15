
# Open file in write mode
f= open("StudentInfo.txt","w")

for i in range (5):
    stdName = input("Enter the name of student : ")
    age =int(input("Enter the age of student : "))
    phone =input("Enter the phone number of student : ")

    # Write the ages to the file
    f.write(stdName + "\n")
    f.write(str(age)+"\n")
    f.write(phone+"\n") 
f.close()
print("Data Added Successfully")