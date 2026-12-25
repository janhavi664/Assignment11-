def sum(num):
    num = abs(num)
    total=0
    while num>0:
        total+=num%10
        num//=10
    return total
def main():
    number=int(input("Enter number"))
    print(sum(number))
if __name__ == "__main__":
    main()