def players_share(playera,playerb):
    player_a = {"compass", "key", "map", "torch"}
    player_b = {"compass", "key", "map", "torch"}
    shared_items = []
    
    for i in playera:
        if i in playerb and i not in shared_items:
            shared_items.append(i)
            
    return ' '.join(shared_items)



#input
startcodes_a = int(input("Insert the starter code : "))
matches_a = list(map(str, input(f"Enter the values separated by spaces: ").replace(',', ' ').split()))[:startcodes_a]

startcodes_b = int(input("Insert the starter code : "))
matches_b = list(map(str, input(f"Enter the values separated by spaces: ").replace(',', ' ').split()))[:startcodes_b]

print(players_share(matches_a, matches_b))