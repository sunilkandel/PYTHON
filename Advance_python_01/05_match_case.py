


def match_case_example():
    value= int(input("Enter something: "))
    match value:
        
        case 1:
            return "One"
        case 2:
            return "Two"
        case 3:
            return "Three"
        case _:
            return "Unknown"
        

print(match_case_example())
# The above code uses the match-case statement to check the value of the input and return a corresponding string.