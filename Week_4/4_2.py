def clue_finder(word, start, stop):
    word = list(word)
    new_word = word[start:stop]
    print("Clue: [" + "".join(new_word) + "]")


word = input("Enter a word: ")
start = int(input("Enter the starting index: "))
stop = int(input("Enter the stopping index: "))
clue_finder(word, start, stop)