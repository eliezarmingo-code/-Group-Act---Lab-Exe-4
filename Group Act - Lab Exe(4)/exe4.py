# Integer variables 
print("Integer variables:")
a = 5
b = 10
print()

#Integer Operations
print("Integer operations:")
print("Integer Addition:", a + b)
print("Integer Subtraction:", a - b)
print("Integer Multiplication:", a * b)
print("Integer Division:", a / b)
print("Integer Modulus:", a % b)
print("Integer Exponent:", a ** b)
print()

# Float variables
print("Float variables:")
a = 5.5
b = 10.2
print()

# Float operations
print("Float operations:")
print("\nFloat Addition:", a + b)
print("Float Subtraction:", a - b)
print("Float Multiplication:", a * b)
print("Float Division:", a / b)
print("Float Modulus:", a % b)
print("Float Exponent:", a ** b)
print() 

#Complex variables
print("Complex variables:")
a = 2 + 3j
b = 1 + 4j
print()

# Complex operations
print("Complex Operations:")
print("\nComplex Addition:", a + b)
print("Complex Subtraction:", a - b)
print("Complex Multiplication:", a * b)
print("Complex Division:", a / b)
# Modulus doesn’t apply directly to complex numbers
print(f"Exponent:     {a} * {b} = {a * b}")
print()

#Create two Variables
print("Variable with underscores:")
num1 = 25_000_000
print(num1)
print("variable without underscores:")
num2 = 25000000
print(num2)
print()

#Create a variables with differnt types
print("Variables with different types:")
int = 25
float = 25.0
complex = 25 + 0j
print(int, type(int))
print(float, type(float))
print(complex, type(complex))