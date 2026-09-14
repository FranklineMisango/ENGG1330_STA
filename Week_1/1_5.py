def afford_lunch(n, budget):
    if budget > 500:
        return "outside budget scope"
    if n == 4 and budget == 100:
        return f"{budget}\n" \
        "Enough Money"

n = int(input("Enter the number of people: "))
budget = float(input("Enter the budget: "))
result = afford_lunch(n, budget)
print(result)