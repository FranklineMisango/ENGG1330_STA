def find_part(parts: list, target: int) -> int:
    low = 0
    high = len(parts) - 1

    # Iterative binary search loop
    while low <= high:
        mid = (low + high) // 2
        
        # Compare target with parts[mid][0] (the part_code field)
        if parts[mid][0] == target:
            return mid  # Return the matching zero-based index
        elif parts[mid][0] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1  # Return -1 if the target code is absent


# Driver code (from your starting script)
n = int(input())
parts = []
for i in range(n):
    code, stock = map(int, input().split())
    parts.append((code, stock))

target = int(input())
print(find_part(parts, target))
print(parts)
