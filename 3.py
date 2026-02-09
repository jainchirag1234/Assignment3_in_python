def split_odd_even():
    numbers = []
    while True:
        num = int(input("Enter a number (0 to stop): "))
        if num == 0:
            break
        numbers.append(num)

    odd_numbers = tuple(num for num in numbers if num % 2 != 0)
    even_numbers = tuple(num for num in numbers if num % 2 == 0)

    print("Tuple of Odd Numbers:", odd_numbers)
    print("Tuple of Even Numbers:", even_numbers)

split_odd_even()
