def word_freq():
    words=input("Enter a sentence").split(",")
    words=[word.strip() for word in words]

    freq={}
    for word in words:
        if word in freq:
            freq[word]+=1
        else:
            freq[word]=1
    print("word frequency dict",freq)
word_freq()
