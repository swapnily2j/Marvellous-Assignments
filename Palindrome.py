def CheckPalindromeNumber(no):
    reverse = 0
    while(no > 0):
        digit = no % 10
        reverse = reverse * 10 + digit
        no = no // 10
    return reverse    

def main():
    num = int(input("Enter number : "))
    result =  CheckPalindromeNumber(num)

    if (result == num):
            print("Entered number is palindrome")
    else:
        print("Entered number is not palindrome")

if __name__ == "__main__":
    main()