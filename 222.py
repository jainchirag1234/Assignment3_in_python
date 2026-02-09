def split_odd_even():
    numbers=[]
    while True:
        num=int(input("Enter a number"))
        if num==0:
            break
        numbers.append(num)
    odd=tuple(num for num in numbers if num %2 != 0)
    even=tuple(num for num in numbers if num %2==0)

    print("Odd numbers are",odd)
    print("Even numbers are",even)

split_odd_even()
