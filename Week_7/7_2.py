# Subclass:
# Group:
# Name:
# Student ID:

def ordered_report(readings: list) -> list:
    final_list = sorted(readings, key=None, reverse=False)
    return final_list

n = int(input())
readings = []
for i in range(n):
    readings.append(int(input()))
report = ordered_report(readings)
print(readings)
print(report)
print(report is readings)
