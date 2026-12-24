def main():
    no = int(input("Enter number : "))

    sum= 0
    for i in range(1, no):
        if no % i == 0:
            sum = sum + i
    print("Sum is : ", sum)

    if sum == no:
        print("It is perfect number")
    else:
        print("It is not a perfect number")            

if __name__ == "__main__":
    main()