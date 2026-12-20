def CalculateDigits(no):
    Count = 0
    while no > 0:
        no = no // 10
        print(no)
        Count = Count + 1
    return Count    

def main():
    num = int(input("Enter any number : "))

    cnt = CalculateDigits(num)
    print("Number of Digits are : ", cnt)

if __name__ == "__main__":
    main()