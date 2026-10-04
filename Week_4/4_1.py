def cleaner(word):
    return " ".join(word.lower().split())

WORD = input("Enter a word: ")
print(cleaner(WORD))