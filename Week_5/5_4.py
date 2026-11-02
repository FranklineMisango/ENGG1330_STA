import sys


def main():
  # Read all lines from standard input
  input_data = sys.stdin.read().splitlines()
  if not input_data:
    return

  iterator = iter(input_data)
  q = int(next(iterator))

  inventory = []
  history = []  # Stores independent snapshots of previous inventory states

  for _ in range(q):
    line = next(iterator).strip()
    if not line:
      continue

    parts = line.split()
    cmd = parts[0]

    if cmd == "add":
      name = parts[1]
      # Save a snapshot of the inventory BEFORE the change
      history.append(list(inventory))
      inventory.append(name)

    elif cmd == "remove":
      name = parts[1]
      if name in inventory:
        # Successful removal: save a snapshot BEFORE modifying
        history.append(list(inventory))
        inventory.remove(name)
      else:
        # Unsuccessful removal: do nothing, do not create a history entry
        pass

    elif cmd == "undo":
      if history:
        # Restore the most recent valid snapshot
        inventory = history.pop()
      else:
        # If no history remains, do nothing
        pass

    # Print the inventory as a Python list after every command
    print(inventory)


if __name__ == "__main__":
  main()