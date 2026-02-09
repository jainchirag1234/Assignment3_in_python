import utils.transport
import utils.session
def remove_duplicates():
    numbers=[]
    while True:
        num=int(input("Enter a number(0 to stop)"))
        if num == 0:
            break
        numbers.append(num)
    unique_numbers=list(dict.fromkeys(numbers))
    print("Output",unique_numbers)
remove_duplicates()
