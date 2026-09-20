def open_door(energy, has_key, knows_code):
    max_energy = 20
    if energy >= 5 and energy <= max_energy:
        if has_key == 1 or knows_code == 1:
            return "True"

    return "False"

open_door_energy = int(input("Enter the energy level: "))
open_door_has_key = int(input("Do you have a key? (1 for Yes, 0 for No): "))
open_door_knows_code = int(input("Do you know the code? (1 for Yes, 0 for No): "))
result = open_door(open_door_energy, open_door_has_key, open_door_knows_code)
print(f"Can the door be opened? {result}")