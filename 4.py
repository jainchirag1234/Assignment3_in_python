def split_mixed_list():
    mixed_list = []
    
    while True:
        value = input("Enter a value (0 to stop): ")
        if value == "0":
            break
        # Check if input is an integer or a string
        if value.isdigit():  # If it's a number, store it as an integer
            mixed_list.append(int(value))
        else:
            mixed_list.append(value)  # Store as a string
    
    # Separate integers and strings
    int_tuple = tuple(item for item in mixed_list if isinstance(item, int))
    str_tuple = tuple(item for item in mixed_list if isinstance(item, str))

    print("List of Integers:", int_tuple)
    print("List of Strings:", str_tuple)

split_mixed_list()
 
