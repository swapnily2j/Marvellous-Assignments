def main():
    character = input("Enter character : ")

    if (character == 'a' or character == 'A' or character == 'e' or character == 'E' or character == 'i' or character == 'I' 
        or character == 'o' or character == 'O' or character == 'u' or character == 'U' ):
        print("Vowel")
    else:
        print("Consonant")

if __name__ == '__main__':
    main()