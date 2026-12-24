def displayGrade(m):
    if m >= 75:
        print("Distinction")
    elif m >= 60:
        print("First Class")
    elif m >= 50: 
        print("Second Class")
    else:
        print("fail")            

def main():
    Marks = int(input("Enter Marks : "))
    displayGrade(Marks)

if __name__ == "__main__":
    main()
