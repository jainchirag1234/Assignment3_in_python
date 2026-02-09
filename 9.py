 def translate_sentence():
    english_to_dutch = {
        "last": "laatst", "week": "week", "the": "de", "royal": "koninklijk",
        "festival": "feest", "half": "half", "saw": "zag", "first": "eerst",
        "performance": "optreden", "of": "van", "new": "nieuw", "symphony": "symfonie",
        "by": "door", "world": "wereld", "leading": "leidende", "composer": "componist"
    }

    sentence = input("Enter an English sentence: ").lower()  # Convert to lowercase
    words = sentence.split()  # Split sentence into words

    translated_words = [english_to_dutch.get(word, word) for word in words]  # Translate words

    translated_sentence = " ".join(translated_words)  # Join words into a sentence
    print("Translated Sentence:", translated_sentence)

translate_sentence()
