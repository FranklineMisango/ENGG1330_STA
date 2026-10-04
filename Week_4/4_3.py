import sys

def locked_door(word, n, executed_commands):
    cleaned_word = " ".join(word.lower().split())
    
    output = []
    if cleaned_word == "take key":
        if "take key" in executed_commands:
            output.append("ALREADY HAVE KEY")
        else:
            output.append("KEY TAKEN")
            executed_commands.append("take key")

    elif cleaned_word == "open door":
        if "open door" in executed_commands:
            output.append("ALREADY OPEN")
        elif "take key" in executed_commands:
            output.append("DOOR OPENED")
            executed_commands.append("open door")
        else:
            output.append("LOCKED")

    elif cleaned_word == "look":
        if "open door" in executed_commands:
            output.append("DOOR OPEN")
        else:
            output.append("DOOR LOCKED")

    else:
        output.append("UNKNOWN")
            
    return "\n".join(output)

# Read inputs
n = int(input())
lines = sys.stdin.read().splitlines()

# Keep track of executed commands outside the loop
executed_commands = []

# Process exactly n command lines
for i in range(n):
    if i < len(lines):
        word = lines[i]
        result = locked_door(word, n, executed_commands)
        print(result)