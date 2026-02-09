def word_frequency():
    words = input("Enter words separated by commas: ").split(",")  
    words = [word.strip() for word in words]  

    freq_dict = {}  

    for word in words:
        if word in freq_dict:
            freq_dict[word] += 1  
        else:
            freq_dict[word] = 1 

    print("Word Frequency Dictionary:", freq_dict)

word_frequency()
 
