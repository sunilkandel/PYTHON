
with (
    open("file1.txt", "w") as file1,
    open("file2.txt", "w") as file2,
    open("file3.txt", "w") as file3,
):
    # Writing to multiple files
    file1.write("This is file 1 ok htr.\n")
    file2.write("This is file  oier2.\n")
    file3.write("This is file roetgwoj3.\n")

with open("file1.txt", "r") as file1:
    # Reading from file1
    content = file1.read()
    print(content)  # This will print the content of file1
