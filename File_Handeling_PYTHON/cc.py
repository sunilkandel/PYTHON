with open("demo.txt","r") as f:
    print(f.read())
    
with open("demo.txt","a") as f:
    f.write("\n new data")
    # print(f.read())