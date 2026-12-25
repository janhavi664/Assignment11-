def check_pali(num):
    if num<0:
        print("Not palindrome")
        return
    original=num
    rev=0
    while num>0:
        rev=(rev*10)+(num%10)
        num//=10
    if original == rev:
        print("palindrome")
    else:
        print("not palindrome")
def main():
    number=int(input("Enter number"))
    check_pali(number)

if __name__ == "__main__":
    main()