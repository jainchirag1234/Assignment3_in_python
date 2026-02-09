def string_freq():
    words=input("Enter a number of the words").split()

    freq = {}
    for word in words:
        if word in freq:
            freq[word]+=1
        else:
            freq[word]=1
    print("Word",freq)
string_freq()
