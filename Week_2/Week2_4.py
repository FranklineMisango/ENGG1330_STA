import math

def supply_rooms(rooms, coins):
    if rooms > 100 and coins > 100:
        return "Invalid input : out of range"
    torches_needed = math.ceil(rooms / 4)
    packs_needed = math.ceil(torches_needed / 3)
    total_cost = packs_needed * 7
    is_affordable = coins >= total_cost
    if is_affordable:
        return f"Min pack {packs_needed} \nTotal cost : {total_cost}\nAffordable : {True}"
    else:
        return f"Min pack {packs_needed} \nTotal cost : {total_cost}\nAffordable : {False}"


supply_rooms_rooms = int(input("Enter the number of rooms: "))
supply_rooms_coins = int(input("Enter the number of coins: "))
result = print(supply_rooms(supply_rooms_rooms, supply_rooms_coins))