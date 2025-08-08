def compute_hcf(x,y):
    """
    Computes the Highest Common Factor (HCF) of two numbers.
    Parameters:
        x (int) = First Number 
        y (int) = Second Number
    
    Returns:
        int = HCF of x and y
    """
    # Ensure x is the largest number
    if y > x:
        x, y = y, x # Swap if y is larger

    # Apply Euclidean Algorithm
    while y != 0:
        x, y = y, x % y # Update x to y, and y to remainder of x/y


    return x # When y becomes 0, x is the HCF

#Function to compute LCM using HCF
def compute_lcm(x, y):
    """

    Computes the Least Common Multiple (LCM) of two numbers.

    Parameters:
    x (int): First Number
    y (int): Second Number

    Returns:
    int: LCM of x and y
    """
    hcf = compute_hcf(x,y)
    lcm = (x * y) // hcf # Using integer division to avoid float

    return lcm

# Main Program
print("HCF and LCM Calculate")
print("-" * 16)

x = int(input('Enter the 1st number: '))
y = int(input("Enter the 2nd number: "))

print(f"The HCF of {x} and {y} is {compute_hcf(x,y)} and The LCM of {x} and {y} is {compute_lcm(x,y)}")