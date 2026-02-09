def string_frequency():
    words = input("Enter a list of words separated by spaces: ").split()

    freq_dict = {}  # Initialize an empty dictionary

    for word in words:
        if word in freq_dict:
            freq_dict[word] += 1  # Increase count if word already exists
        else:
            freq_dict[word] = 1  # Add new word with count 1

    print("Word Frequency Dictionary:", freq_dict)

string_frequency()
