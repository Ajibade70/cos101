yoruba = {
    "water": "omi",
    "food": "11ounje",
    "house": "ile",
    "man": "okunrin",
    "woman": "obinrin",
    "child": "omo",
    "school": "ile-iwe",
    "book": "iwe",
    "sun": "oorun",
    "moon": "osupa",
    "dog": "aja",
    "cat": "ologbo",
    "love": "ife",
    "money": "owo",
    "road": "ona",
    "friend": "ore",
    "teacher": "oluko",
    "student": "akekoo",
    "market": "oja",
    "work": "ise"
}
#language selection
print("language Translator")
print("1, Yoruba")

choice = input("choice a language (1): ")
if choice == "1":
    word = input("enter a word: ").lower()
    if word in yoruba:
        print("yoruba translation:",yoruba[word])
    else:
        print("sorry, the word is not in the dictionary")
else:
    print("invalid choice.")
