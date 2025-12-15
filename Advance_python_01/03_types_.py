n: int = 4  #n should be an integer

name: str = "Sunil Kandel"   # name should be a string

age: float = 23.5  # age should be a float

# age: int = 23.5  # This will raise a type error if type checking is enabled
# age: str = 23.5  # This will raise a type error if type checking is enabled


def add(a: int, b: int) -> int:
    return a + b

a = add(1, 2)
# add("1", "2")  # This will raise a type error if type checking is enabled

print(a)