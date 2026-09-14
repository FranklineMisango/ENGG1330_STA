def afford_lunch(n, budget):
    if budget > 500:
        return "outside budget scope"
    if n * 30 == budget:
        return "Enough money"
    else:
        return "Not enough money"

n = int(input("Enter the number of people: "))
budget = float(input("Enter the budget: "))
result = afford_lunch(n, budget)
print(result)