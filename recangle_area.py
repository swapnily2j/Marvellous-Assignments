def rectangle_area(len, wd):
    return len * wd

def main():
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))

    Area= rectangle_area(length, width)
    print("Area of Rectangle is : ", Area)
    
if __name__ == "__main__":
    main()    