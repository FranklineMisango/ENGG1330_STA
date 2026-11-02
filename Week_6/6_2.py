# Subclass:
# Group:
# Name:
# Student ID:

def cut_cable(total_length: int, piece_length: int):
    full = total_length // piece_length
    remainder = total_length % piece_length
    return (full, remainder)

total_length = int(input())
piece_length = int(input())
print(cut_cable(total_length, piece_length))