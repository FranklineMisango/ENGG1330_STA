# Subclass:
# Group:
# Name:
# Student ID:

def undo_readings(readings: list, k: int) -> list:
    #use pop
    removed = []
    for i in range(k):
        removed.append(readings.pop())
    return removed


n = int(input())
readings = []
for i in range(n):
    readings.append(int(input()))
k = int(input())
observer = readings
removed = undo_readings(readings, k)
print(removed)
print(readings)
print(observer)
