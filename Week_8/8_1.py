def filter_readings(values: list, lower: int, upper: int) -> list:
    final_list = []
    for value in values:
        if lower <= value <= upper:
            final_list.append(value)
    return final_list



def filter_readings_lambda(values: list, lower: int, upper: int) -> list:
    return list(filter(lambda x: lower <= x <= upper, values))



n = int(input())
values = []
for i in range(n):
    values.append(int(input()))
lower = int(input())
upper = int(input())
print(filter_readings(values, lower, upper))
print(filter_readings_lambda(values, lower, upper))
print(values)