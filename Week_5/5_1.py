n = int(input())
rooms = []
for i in range(n):
  rooms.append([int(input()), int(input())])

# Replace this line to create an independent checkpoint.
checkpoint = [room[:] for room in rooms]

q = int(input())
for i in range(q):
  r = int(input())
  c = int(input())
  v = int(input())
  rooms[r][c] = v

print(checkpoint)
print(rooms)