def main():
    no = int(input("Enter number : "))

    for i in range (1, no+1):
        if (no%i == 0):
            print(" ",i,end="")

if __name__ == '__main__':
    main()
