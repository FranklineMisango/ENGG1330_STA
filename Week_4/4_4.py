def ceaser_reverse(word, n):
    result = []
    for char in word:
        if char.isalpha():
            ascii_offset = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - ascii_offset - n) % 26
            result.append(chr(shifted + ascii_offset))
        else:
            # Leave spaces, numbers, and punctuation unchanged
            result.append(char)
            
    return "".join(result)
