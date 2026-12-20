def CalculateSumDigit(no):
    if no == 1 or no == 0:
        print(0)

    sum = 0    
    while no > 0:
        digit = no % 10
        sum = sum + digit
        print(sum)
        no = no // 10
        print(no)
    return sum    

def main():
    num = int(input("Enter any number : "))
    result = CalculateSumDigit(num)

    print("Sum of digits : ",result)

if __name__ == "__main__":
    main()    