def rotating_lock(code, turns, target):
    # Extract hundreds, tens, and units places (handles 3-digit padding automatically)
    hundreds = (code // 100) % 10
    tens = (code // 10) % 10
    units = code % 10

    # Rotate each digit independently
    new_hundreds = (hundreds + turns) % 10
    new_tens = (tens + turns) % 10
    new_units = (units + turns) % 10

    # Combine back into a single integer
    new_code = (new_hundreds * 100) + (new_tens * 10) + new_units

    # Print the new integer and whether it matches target
    print(new_code)
    print(new_code == target)

# Read four input lines (without prompt text for automated test runners)
code = int(input())
turns = int(input())
target = int(input())
attempts_left = int(input())

rotating_lock(code, turns, target)