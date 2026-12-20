def reverseNumber(no):
    reverse = 0
    while no > 0:
        digit = no % 10
        reverse = reverse * 10 + digit
        no = no // 10
    return reverse        

def main():
    num = int(input("Enter any number : "))

    result = reverseNumber(num)
    
    print("Reverse number is : ", result)

if __name__ == "__main__":
    main()    