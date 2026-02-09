def char_frequency():
    text = input("Enter a string: ")

    freq_dict = {}  # Initialize an empty dictionary

    for char in text:
        if char in freq_dict:
            freq_dict[char] += 1  # Increase count if character already exists
        else:
            freq_dict[char] = 1  # Add new character with count 1

    print("Character Frequency Dictionary:", freq_dict)

char_frequency()
 
