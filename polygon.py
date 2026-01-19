class polygon:
    def __init__(self,student_name):
        self.student_name=student_name

    name=input("Enter your polygon's name")
    if name== "triangle":
        height=int(input("Enter the height"))
        breadth=int(input("Enter the breadth"))
        print(1/2*breadth*height)
    
    elif name== "rectangle":
        length=int(input("Enter the lenght"))
        breadth2=int(input("Enter the breadth"))
        print(1/2*breadth2*length)
        
    elif name=="square":
        side=int(input("Enter the side"))
        print(side*side)
        
    elif name=="trapezium":
        base1=int(input("Enter base1"))
        base2=int(input("Enter base2"))
        height2=int(input("Enter the height"))
        print(1/2*(base1 +base2) * height2)
        
    elif name=="parallelogram":
        height3=int(input("Enter the height"))
        base3=int(input("Enter the base"))
        print(height3*base3)
        
    elif name=="rhombus":
        diagonal1=int(input("Enter the first diaognal"))
        diagonal2=int(input("Enter the second diaognal"))
        print(1/2 * diagonal1 * diagonal2)
        
    else:
        print("Invalid name")
        
student_name=input("Enter your name")
obj=polygon(student_name)