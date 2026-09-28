def room_dict(roomcodes):
    rooms = {1: 'hall', 3: 'lab', 5: 'garden'}
    return ' '.join(rooms.get(i, "UNKNOWN") for i in roomcodes) 

#input
startcodes = int(input("Insert the starter codes : "))
roomcodes = list(map(int, input(f"Enter {startcodes} numbers separated by spaces: ").replace(',', ' ').split()))[:startcodes]
print(room_dict(roomcodes))