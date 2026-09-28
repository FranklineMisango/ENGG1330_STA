def swap_list(a,b):
    rooms = ['hall', 'lab', 'store', 'garden']
    rooms[a], rooms[b] = rooms[b], rooms[a]
    return rooms

#input
a = int(input("Enter position one : "))
b = int(input("Enter position two : "))
print(swap_list(a,b))