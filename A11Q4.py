def reverse(num):
    sign = -1 if num< 0 else 1 
    num = abs(num)
    rev=0
    while num>0:
        rev=(rev*10)+(num%10)
        num//=10
    return sign*rev
def main():
    number=int(input("Enter number"))
    print(reverse(number))
if __name__ == "__main__":
    main()