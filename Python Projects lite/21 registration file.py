from tkinter import *



root = Tk()
root.title("Registration")
root.geometry("600x547")
root.resizable(False, False)

def register():
    
    name= nameEntry.get()
    address= addressEntry.get()
    email= emailEntry.get()
    gender= genderEntry.get()
    phone= phoneEntry.get()
    
    print("Registered!")
    
    clearForm()

def clearForm():
    
    nameEntry.delete(0,END)
    emailEntry.delete(0,END)
    addressEntry.delete(0,END)
    phoneEntry.delete(0,END)
    genderEntry.delete(0,END)
    
    CheckValue.set(0)
    
    
def registeration(root):
    global nameEntry, addressEntry, CheckValue, phoneEntry, emailEntry, genderEntry
    Label(root, text="Python Registration Form", font= "Arial 25").pack(pady=50)

    Label(text="Name:", font=23).place(x=100, y=150)
    Label(text="Phone No.:", font=23).place(x=100, y=200)
    Label(text="Gender:", font=23).place(x=100, y=250)
    Label(text="Address::", font=23).place(x=100, y=300)
    Label(text="Email:", font=23).place(x=100, y=350)

    #Input
    nameValue = StringVar()
    phoneValue = StringVar()
    genderValue = StringVar()
    addressValue = StringVar()
    emailValue = StringVar()


    nameEntry = Entry(root, textvariable=nameValue, font=21, width=30, bd=3)
    phoneEntry = Entry(root, textvariable=phoneValue, font=21, width=30, bd=3)
    genderEntry = Entry(root, textvariable=genderValue, font=21, width=30, bd=3)
    addressEntry = Entry(root, textvariable=addressValue, font=21, width=30, bd=3)
    emailEntry = Entry(root, textvariable=emailValue, font=21, width=30, bd=3)

    nameEntry.place(x=230, y=150)
    phoneEntry.place(x=230, y=200)
    genderEntry.place(x=230, y=250)
    addressEntry.place(x=230, y=300)
    emailEntry.place(x=230, y=350)


    #Check button
    CheckValue = IntVar
    CheckBtn = Checkbutton(text="Remember me?", variable=CheckValue)
    CheckBtn.place(x=230, y=380)

Button(text="Register", font=24, width=11, height=2, command=register).place(x=280, y=440)
registeration(root)
root.mainloop()

