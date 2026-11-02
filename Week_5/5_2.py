import sys


def solve(n, inventory, m, recipe):
  """Processes the crafting recipe and prints the required output."""
  temp_inventory = list(inventory)

  for item in recipe:
    if item in temp_inventory:
      temp_inventory.remove(item)
    else:
      print("MISSING")
      print(inventory)
      return

  print("CRAFTED")
  print(temp_inventory)


# --- Input Section ---
if __name__ == "__main__":
  input_data = sys.stdin.read().splitlines()
  if input_data:
    iterator = iter(input_data)

    n = int(next(iterator))
    inventory = [next(iterator) for _ in range(n)]

    m = int(next(iterator))
    recipe = [next(iterator) for _ in range(m)]

    solve(n, inventory, m, recipe)