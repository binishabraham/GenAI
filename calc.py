def calculator(a,b):
    res = int(a)+int(b)
    return res

def main():
    print("Enter first number")
    a = input()
    print("Enter second number")
    b = input()
    sum = calculator(a,b)
    print("Sum of numbers: ",sum)


if __name__=="__main__":
    main()