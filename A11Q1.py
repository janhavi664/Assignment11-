def check_prime(num):
    if num<=1:
        print("not prime")
        return
    for i in range(2,int(num ** 0.5)+1):
        if num % i==0:
            print("Not prime number")
            return
    print("Prime number")
def main():
    number=int(input("Enter number"))
    check_prime(number)
if __name__ == "__main__":
    main()