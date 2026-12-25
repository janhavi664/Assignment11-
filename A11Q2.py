def count(num):
    num=abs(num)
    if num == 0:
        return 1
    count = 0
    while num>0:
        count+=1
        num//=10
    return count
def main():
    number=int(input("Enter number"))
    print(count(number))
if __name__ == "__main__":
    main()