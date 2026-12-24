def addition(no1, no2):
    return no1+no2

def subtraction(no1, no2):
    return no1-no2

def multiplication(no1, no2):
    return no1*no2

def divison(no1, no2):
    return no1/no2

def main():

    No1 = int(input("Enter First Number : "))
    No2 = int(input("Enter Second Number :"))

    Result_Add = addition(No1,No2)
    print("Addition is : ",Result_Add)

    Result_Sub = subtraction(No1,No2)
    print("Subtraction is : ",Result_Sub)

    Result_Mul = multiplication(No1,No2)
    print("Multiplication is : ",Result_Mul)

    Result_Div = divison(No1,No2)
    print("Divison is : ",Result_Div)


if __name__ == "__main__":
    main()