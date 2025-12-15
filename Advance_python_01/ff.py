# # # for i in range(1,5,1):
# # #     for j in range(i):
# # #         print("*", end=" ")
# # #     print( )
    
# # # print( )    
# # # for i in range(5,0,-1):
# # #     for j in range(i):
# # #         print(i,end=" ")
# # #     print( )    
    
   

# # # for i in range(1, n+1):
# # #     space = " " * (n-i)
# # #     stars = "1"* i
# # #     print(space + stars)



# # # for i in range(1,n+1):
# # #     for j in range (1, n+1):
# # #         space = " " * (n-1)
# # #         print(space + j) 
# # #     print( )    
        
        
        
# # for i in range(1,6,1):
# #     for j in range (i):
# #         space= " " * (j+i)
# #         print(space,end="")
# #         print(i)
# #     print()    
        
# # #      1
# # #     12
# # #    123
# # #   1234
      
# # n=int(input("Enter A Number: "))
      
# # for i in range(1, n+1):
# #     space = " " * (n-i)
    
# #     stars = "1"* i
# #     print()


# # n= int(input("Ebter a number:"))

# # if n%2 != 0:
# #     print("Weird")

# # elif n%2 ==0 and n<5 and n>2:
# #     print("Not weird")
    
# # elif n%2 ==0 and n>6 and n<20:
# #     print("Weird")
    
# # else:
# #     print("Not Weird")


# n = int(input())
# if n%2 != 0:
#     print("Weird")

# elif n%2 ==0 and n<=5 and n>=2:
#     print("Not weird")
    
# elif n%2 ==0 and n<=20 and n>=6:
#     print("Weird")
    
# elif n>20:
#     print("Not Weird")

def is_leap(year):
    leap = False
    
    # Write your logic here
    if year%4==0:
        leap= True
    else:
        leap
    return leap

year = int(input())
print(is_leap(year))