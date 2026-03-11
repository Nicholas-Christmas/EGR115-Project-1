#SOLVEGPT's library is from lines 5-153
#NOTE: MAKE SURE YOU ARE IN PYTHON 3.13

import math #This imports the math functions into our calculator.
import matplotlib.pyplot as plt

#Animation code made by gpt for pursley cosmetic purposes
import time
import sys

def loading(message="Working", duration=2.0, speed=0.35):
    end = time.time() + duration

    while time.time() < end:
        for i in range(4):
            if time.time() >= end:
                break

            sys.stdout.write(f"\r\033[K{message}{'.'*i}")
            sys.stdout.flush()
            time.sleep(speed)

    sys.stdout.write("\r\033[K")
    sys.stdout.flush()


#Drawing the rectangle code
def graph_rectangle(length, width):
    x = [0, length, length, 0, 0]   # this tell the program where to start drawing from which is the origin
    y = [0, 0, width, width, 0]

    plt.plot(x, y)
    plt.title("Rectangle") # title name
    plt.xlabel("Length") # x axis name
    plt.ylabel("Width") # y axis name
    plt.axis("equal") # uses the same scale
    plt.grid(True) # a gird will appear
    plt.show() # present
    
# Shape: Rectangle
# Created by: Cesar

def solve_rectangle(): #User defined function for rectangle.
   """
   This function solves missing information for a rectangle.
   It can compute area, perimeter, or width depending on user input.
   """
   data_typer = input("Enter a data type: 'length / width', 'area', or 'perimeter': ")
   if data_typer.lower() == "length / width":
       length = float(input("Enter the length: "))
       width = float(input("Enter the width: "))
       area = length * width
       perimeter = 2 * (length + width)
       loading("Calculating")
       print(f"Length = {length}")
       print(f"Width = {width}")
       print(f"Area = {area}")
       print(f"Perimeter = {perimeter}")

       choice = input("Would you like to graph this shape? (yes/no): ")  # because this function uses the given ones respective it simply copy and paste to the next rectangle section
       if choice.lower() == "yes":
                graph_rectangle(length, width)

   elif data_typer.lower() == "area":
       length = float(input("Enter the length: "))
       area = float(input("Enter the area: "))
       width = area / length
       perimeter = 2 * (length + width)
       loading("Doing math")
       print(f"Width = {width}")
       print(f"Area = {area}")
       print(f"Perimeter = {perimeter}")

       choice = input("Would you like to graph this shape? (yes/no): ")
       if choice.lower() == "yes":
                graph_rectangle(length, width)

   elif data_typer.lower() == "perimeter":
       length = float(input("Enter the length: "))
       perimeter = float(input("Enter the perimeter: "))
       width = (perimeter / 2) - length
       area = length * width
       loading("Thinking")
       print(f"Width = {width}")
       print(f"Area = {area}")
       print(f"Perimeter = {perimeter}")

       choice = input("Would you like to graph this shape? (yes/no): ")
       if choice.lower() == "yes":
                graph_rectangle(length, width)
   else:
       loading("hmm")
       print("Invalid input.")

# Shape: Square
# Created by: Nicholas

#Drawing the square code
def graph_square(length):
    x = [0, length, length, 0, 0]
    y = [0, 0, length, length, 0]

    plt.plot(x, y)
    plt.title("Square")
    plt.xlabel("width")
    plt.ylabel("height")
    plt.axis("equal")
    plt.grid(True)
    plt.show()

def solve_square(): #User defined function for square.
    """
    This function solves missing information for a square.
    It can compute length, width, perimeter, and area.
    """
    data_types = input("Cool, please enter a data type: 'Length', 'area', or 'perimeter': ")
    if data_types.lower() == "length":
        length = float(input("Please enter the lengths dimension: "))
        loading("Mathing")
        print(f"Length and Width= {length}")
        area = length**2
        print(f"Area= {area}")
        perimeter = 4*length
        print(f"Perimeter= {perimeter}")
        choice = input("Would you like to graph this shape? (yes/no): ")
        if choice.lower() == "yes":
                graph_square(length)

    elif data_types.lower() == "area":
        area = float(input("Please enter the area's dimension: "))
        loading("Calculating")
        print(f"Area= {area}")
        length = math.sqrt(area)
        print(f"Length and Width= {length}")
        perimeter = 4*math.sqrt(area)
        print(f"Perimeter= {perimeter}")
        choice = input("Would you like to graph this shape? (yes/no): ")
        if choice.lower() == "yes":
                graph_square(length)

    elif data_types.lower() == "perimeter":
        perimeter = float(input("Please enter the perimeters dimension: "))
        loading("Solving")
        print(f"Perimeter= {perimeter}")
        length = perimeter/4
        print(f"Length and Width= {length}")
        area = (perimeter/4)**2
        print(f"Area= {area}")
        choice = input("Would you like to graph this shape? (yes/no): ")
        if choice.lower() == "yes":
                graph_square(length)

    else:
        loading("uhh")
        print("Ensure you have entered in the correct input type.")

# Shape: Triangle
# Created by: Chase


#Drawing the triangle code
def graph_triangle(base, height):
    x = [0, base, base, 0]
    y = [0, 0, height, 0]

    plt.plot(x, y)
    plt.title("Triangle")
    plt.xlabel("Base")
    plt.ylabel("Height")
    plt.axis("equal")
    plt.grid(True)
    plt.show()

def solve_triangle(): #User defined function for triangle.
    """
    This function solves missing information for a triangle.
    It can compute side lengths or angles.
    """
    data_typet = input("Cool, please enter what you would like to solve for (side, angle): ")
    if data_typet.lower() == "side":
        side1 = input("Enter the value of side 1 (if solving for this, enter 'solve'): ")
        side2 = input("Enter the value of side 2 (if solving for this, enter 'solve'): ")
        hypotenuse = input("Enter the value of the hypotenuse (if solving for this, enter 'solve'): ")

        loading("A squared plus B squared equals C squared so")
        if side1.lower() == "solve":
            a = math.sqrt(float(hypotenuse)**2 - float(side2)**2)
            print(f"Side 1 = {a:.3f}")
        
        elif side2.lower() == "solve":
            b = math.sqrt(float(hypotenuse)**2 - float(side1)**2)
            print(f"Side 2 = {b:.3f}")
        
        elif hypotenuse.lower() == "solve":
            b = math.sqrt(float(side2)**2 + float(side1)**2)
            print(f"Hypotenuse = {b:.3f}")
        else:
            loading("erm")
            print("Ensure you have entered in the correct input type.")

        choice = input("Would you like to graph this shape? (yes/no): ")
        if choice.lower() == "yes":
            graph_triangle(float(side1), float(side2))
            
    elif data_typet.lower() == "angle":
        angle1 = float(input("Enter the value of the first angle: "))
        angle2 = float(input("Enter the value of the second angle: "))
        angle3 = 180 - angle1 - angle2
        loading("Lets see")
        print(f"The value of the third angle is: {angle3:.3f}")
    else:
        print("Ensure you have entered in the correct input type.")

# Shape: Circle
# Created by: Nicholas

#Drawing the circle code from EGR presentation 19
import numpy as np

def graph_circle(radius):

    # Generate circle points
    angles = np.linspace(0, 2*np.pi, 100)

    x = radius * np.cos(angles)
    y = radius * np.sin(angles)

    # Plot circle
    plt.figure(figsize=(5,5))
    plt.plot(x, y, 'b-', linewidth=2)

    plt.title("Circle")
    plt.xlabel("x")
    plt.ylabel("y")

    plt.grid(True)
    plt.axis('equal')
    plt.show()


def solve_circle(): #User defined function for circle.
    """
    This function solves missing information for a circle.
    It can compute radius, circumference, area, and diameter.
    """
    data_type= (input("Cool, please enter a data type: 'diameter', 'radius', 'circumference', or 'area': "))
    if data_type.lower() == "radius":
        radius_info = float(input("Please enter the radius's dimension: "))
        radius_a = radius_info
        loading("Doing math")
        print(f"Radius= {radius_info}")
        circumference = 2*math.pi*radius_info
        print(f"Circumference= {circumference}")
        area_c = math.pi*radius_info**2
        print(f"Area= {area_c}")
        diameter = radius_info*2
        print(f"Diameter= {diameter}")
    elif data_type.lower() == "diameter":
        diameter_info = float(input("Please enter the diameters dimension: "))
        loading("Calculating")
        print(f"Diameter= {diameter_info}")
        circumference = math.pi*diameter_info
        print(f"Circumference= {circumference}")
        area_c = math.pi*(diameter_info/2)**2
        print(f"Area= {area_c}")
        radius_a = diameter_info/2
        print(f"Radius= {radius_a}")
    elif data_type.lower() == "area":
        area = float(input("Please enter the areas dimension: "))
        loading("Interesting")
        radius_a = math.sqrt(area/math.pi)
        print(f"Radius= {radius_a}")
        Diameter = radius_a*2
        print(f"Diameter= {Diameter}")
        circumference = 2*math.pi*radius_a
        print(f"Circumference= {circumference}")
        area_c = area
        print(f"Area= {area_c}")
    elif data_type.lower() == "circumference":
        circumference = float(input("Please enter the circumference's dimension: "))
        loading("Computing")
        radius_a = circumference/(2*math.pi)
        print(f"Radius= {radius_a}")
        Diameter = radius_a*2
        print(f"Diameter= {Diameter}")
        circumference = circumference
        print(f"Circumference= {circumference}")
        area_c = math.pi*radius_a**2
        print(f"Area= {area_c}")
        
    else:
        loading("hmm")
        print("Ensure you have entered in the correct input type.")

    choice = input("Would you like to graph this shape? (yes/no): ")
    if choice.lower() == "yes":
        graph_circle(radius_a)

#Shape: Parallelogrm
#created by: Shannon

def solve_parallelogram(): 
    """
    This function solves missing information for a parallelogram.
    It can compute area, perimeter, height, or side depending on user input.
    """
    data_typep = input("Cool, enter a data type: 'sides', 'area', or 'perimeter': ")
    if data_typep.lower() == "sides":
        base = float(input("Enter the base: "))
        side = float(input("Enter the side length: "))
        height = float(input("Enter the height: "))
        area = base * height
        perimeter = 2 * (base + side)
        loading("Calculating")
        print(f"Base = {base}")
        print(f"Side = {side}")
        print(f"Height = {height}")
        print(f"Area = {area}")
        print(f"Perimeter = {perimeter}")

    elif data_typep.lower() == "area":
        base = float(input("Enter the base: "))
        side = float(input("Enter the side length: "))
        area = float(input("Enter the area: "))
        loading("Using brain")
        height = area / base
        perimeter = 2 * (base + side)
        print(f"Base = {base}")
        print(f"Side = {side}")
        print(f"Height = {height}")
        print(f"Area = {area}")
        print(f"Perimeter = {perimeter}")

    elif data_typep.lower() == "perimeter":
        base = float(input("Enter the base: "))
        height = float(input("Enter the height: "))
        perimeter = float(input("Enter the perimeter: "))
        loading("Solving")
        side = (perimeter / 2) - base
        area = base * height
        print(f"Base = {base}")
        print(f"Side = {side}")
        print(f"Height = {height}")
        print(f"Area = {area}")
        print(f"Perimeter = {perimeter}")

    else:
        loading("uhh")
        print("I dont know that. Maybe check your spelling")
 
#From here down is the calculator portion. The calculator introduces itself on lines 157 and 158. Then it uses the functions to solve 160-174.

print("\nHello and welcome to S.O.l.V.E.G.P.T")
print("\nThis is a calculator to generate missing information of basic geometry.\nThis calculator can compute components of triangles, circles, squares, and rectangles.")

while True:
    Shape= input("\nEnter the type of shape (enter 'quit' to end): ")
    if Shape.lower() == "quit":
        break
    elif Shape.lower() == "rectangle":
        solve_rectangle()
    elif Shape.lower() == "square":
        solve_square()
    elif Shape.lower() == "triangle":
        solve_triangle()
    elif Shape.lower() == "circle":
        solve_circle()
    elif Shape.lower() == "parallelogram":
        solve_parallelogram()

    else:
        loading("ehh")
        print("I don't know that shape. Maybe check your spelling.")

