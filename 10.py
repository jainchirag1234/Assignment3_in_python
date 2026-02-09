def merge_dictionaries():
    dict1 = {}
    dict2 = {}

    n1 = int(input("Enter number of key-value pairs for Dictionary 1: "))
    for _ in range(n1):
        key = input("Enter key: ")
        value = input("Enter value: ")
        dict1[key] = value

    n2 = int(input("Enter number of key-value pairs for Dictionary 2: "))
    for _ in range(n2):
        key = input("Enter key: ")
        value = input("Enter value: ")
        dict2[key] = value

    merged_dict = dict1.copy()  # Copy dict1 to preserve original
    merged_dict.update(dict2)  # Merge with dict2 (overwrites duplicate keys)

    print("Merged Dictionary:", merged_dict)

merge_dictionaries()
 
