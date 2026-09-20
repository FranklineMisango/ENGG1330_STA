def pouch(keys, capacity):
    if keys <= 0 or capacity <= 0:
        return 0
    max_capacity = 10
    max_keys = 100
    if keys < max_keys and capacity < max_capacity:
        full_pouches = keys // capacity
        reminder = keys % capacity
        return full_pouches, reminder
    else:
        return  "Your input exceeds the maximum capacity or keys limit."


keys = int(input("Enter the number of keys: "))
capacity = int(input("Enter the capacity of the pouch: "))
result = pouch(keys, capacity)
print(f"The number of full pouches that can be filled is: {result}")