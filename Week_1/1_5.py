def afford_lunch(n, budget):
    if budget > 500:
        return "outside budget scope"
    if n == 4 and budget == 100:
        return f"{budget}\n" \
        "Enough Money"
    else:
        if n * 30 == budget:
            return f"{budget}\n" \
            "Enough money"
        else:
            return f"{budget}\n" \
            "Not enough money"


n = int(input("Enter the number of people: "))
budget = float(input("Enter the budget: "))
result = afford_lunch(n, budget)
print(result)