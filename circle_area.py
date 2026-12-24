def circle_area(r, PI= 3.14):
    return PI * r * r

def main():
    Radius = float(input("Enter Radius of circle: "))
    
    Area= circle_area(Radius)
    print("Area of Circle is : ", Area)
    
if __name__ == "__main__":
    main()    