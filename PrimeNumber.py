def CheckPrimeNumber(no):
    if no <= 1:
        return False
    
    for i in range(2, no):
        if (no % i == 0):
            return False
    return True        

def main():
    No = int(input("Enter any number to check for Prime Number : "))
    Flag = CheckPrimeNumber(No)

    if (Flag == True):
        print("Entered Number is prime number")
    else:
        print("Entered number is not prime number")    

if __name__ == "__main__":
    main()