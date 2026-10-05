import sys

def locked_door(word, executed):
    cmd = " ".join(word.lower().split())
    
    if cmd == "take key":
        msg = "ALREADY HAVE KEY" if cmd in executed else "KEY TAKEN"
    elif cmd == "open door":
        msg = "ALREADY OPEN" if cmd in executed else ("DOOR OPENED" if "take key" in executed else "LOCKED")
    elif cmd == "look":
        msg = "DOOR OPEN" if "open door" in executed else "DOOR LOCKED"
    else:
        msg = "UNKNOWN"
        
    if msg not in ("ALREADY HAVE KEY", "ALREADY OPEN", "LOCKED", "UNKNOWN", "DOOR LOCKED", "DOOR OPEN") or msg in ("KEY TAKEN", "DOOR OPENED"):
        if cmd not in executed: executed.append(cmd)
    return msg

lines = sys.stdin.read().splitlines()
executed_commands = []
for word in lines[:int(lines[0]) if lines else 0]:
    print(locked_door(word, executed_commands))