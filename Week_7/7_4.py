# Subclass:
# Group:
# Name:
# Student ID:

# 1. Change the default argument from [] to None
def record_reading(value: int, history=None) -> list:
    # 2. If no history was provided, give this specific call a fresh list
    if history is None:
        history = []
        
    # 3. Append to either the fresh list or the explicitly provided list
    history.append(value)
    return history


x = int(input())
y = int(input())
z = int(input())
first = record_reading(x)
second = record_reading(y)
print(first)
print(second)
print(first is second)
result = record_reading(z, first)
print(first)
print(second)
print(result is first)
