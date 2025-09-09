# Function to calculate the Least Common Multiple (LCM)
def lcm(a, b):
    # Find the larger of the two numbers
    if a > b:
        larger = a
    else:
        larger = b

    # Keep increasing the larger number until it is divisible by both a and b
    while True:
        if larger % a == 0 and larger % b == 0:
            return larger
        larger += 1

# Ask the user to input the two numbers
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

# Calculate the LCM
result = lcm(num1, num2)

# Display the result
print(f"The Least Common Multiple (LCM) of {num1} and {num2} is: {result}")

