# Function to return the n-th Fibonacci number
num=int(input("Enter a number : "))
def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

# Function to print Fibonacci series up to the n-th term

def print_fibonacci_series(n):
    
    for i in range(n):
        print(fibonacci(i), end=" ")

print_fibonacci_series(num)

