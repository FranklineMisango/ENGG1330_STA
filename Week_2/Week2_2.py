def energy_reader(energy,has_key):
    max_energy = 20
    if energy <= 0 or has_key not in [0, 1]:
        return "Invalid input. Energy must be greater than 0 and has_key must be 0 or 1."
    else:
        if energy >= 5 and energy <= max_energy and has_key == 1:
            return True
        else:
            return False


energy = int(input("Enter the energy level: "))
has_key = int(input("Do you have a key? (1 for Yes, 0 for No): "))
result = print(energy_reader(energy, has_key))