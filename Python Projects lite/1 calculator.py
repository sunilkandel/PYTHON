
def Math_Basic_Operator():
    while True:
        Operator = input("Enter the operator you need (/ * - +): ")
        
        if Operator not in ["+","/","*","-"]:
            print("Please Enter the Correct Operator: \nDivision'/' \nMultiplication'*' \nAddition'+' \nDifference'-' \n")
            

        
        try:
            num1 = float(input("Enter First Number:"))
            num2 = float(input("Enter Second Number:"))
            
        except ValueError:
            print("Please enter valid number! ")
            continue


        if Operator == "/":
            if num2 == 0:
                print("Cannot be divided by zero")
                continue
            
            print(f"Division of {num1} by {num2} is {round((num1/num2),2)}")
                
        elif Operator == "*":
            print(f"Multiplication of {num1} and {num2} is {round((num2 * num1),2)}")
            
        elif Operator == "+":
            print(f"Addition of {num1} and {num2} is {round((num2 + num1),2)}")
            
        elif Operator == "-":
            print(f"Difference of {num1} and {num2} is {round((num2 - num1),2)}")
            
            
Math_Basic_Operator()


