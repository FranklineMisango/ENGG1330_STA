def count_votes(voters):
    tracker = {}
    for vote in voters:
        tracker[vote] = tracker.get(vote, 0) + 1

    winner = []
    for key, value in tracker.items():
        winner.append([value, key])
    
    winner.sort(reverse=True)

    # If winner is empty, return an empty list to avoid an IndexError
    if not winner: 
        return []
        
    # Return all pairs that match the highest score (winner[0][0])
    return [item for item in winner if item[0] == winner[0][0]]


#input
votecounts = int(input("Insert the starter code : "))
vote_names = list(map(str, input(f"Enter the votes separated by spaces : ").replace(',', ' ').split()))[:votecounts]
result = count_votes(vote_names)
names = sorted([item[1] for item in result])
print(len(names))
for name in names:
    print(name)