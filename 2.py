def list_of_lengths():
    lists = []
    while True:
        sublist = input("Enter a list of numbers separated by spaces (or '0' to stop): ")
        if sublist == "0":
            break
        lists.append(sublist.split())   

    lengths = [len(sublist) for sublist in lists]
    print("Output:", lengths)

list_of_lengths()
