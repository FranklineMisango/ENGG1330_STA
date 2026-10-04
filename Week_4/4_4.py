def ceaser_reverse(word, n):
    result = []
    for char in word:
        if char.isalpha():
            # Determine uppercase vs lowercase offset
            ascii_offset = ord('A') if char.isupper() else ord('a')
            
            # Shift backward by subtracting n and wrapping around using modulo 26
            shifted = (ord(char) - ascii_offset - n) % 26
            result.append(chr(shifted + ascii_offset))
        else:
            # Leave spaces, numbers, and punctuation unchanged
            result.append(char)
            
    return "".join(result)

word = input("Enter a word to reverse: ")
n = int(input("Enter the shifting value : "))

print(ceaser_reverse(word, n))