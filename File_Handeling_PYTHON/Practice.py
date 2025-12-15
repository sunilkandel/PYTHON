
            # Create a new file and add different data in next line

# with open("practice.txt", "w") as f:
#     f.write(" Sunil Kandel \n Video Editor")
#     f.write("\n Coder Python \n Python no 1")





            #Replace "python" to "Java "

# with open("practice.txt", "r") as f:
#     data = f.read()
    
# replace=data.replace("Python", "Java")
# print(replace)

# with open("practice.txt", "w") as f:
#     f.write(replace)





            #Search if the word "Video" exit in the file or not and in which line that word exist


def check_for_line():
    word = input("Enput a word : ")
    # word = "Java"


    with open("practice.txt", "r") as f:
        data = f.read()
        if(data.find(word) != -1):
            print("Found")
        else:
            print("Not Found")
     
            
    data = True
    line_no = 1
    with open("practice.txt", "r") as f:
        while data:
            data= f.readline()
            if word in data:
                print("The",word,"Exist in", line_no, "line")
            line_no += 1
    return -1
check_for_line()
