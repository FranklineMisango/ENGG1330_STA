def afford_lunch(n, budget):
    if budget > 500:
        return "outside budget scope"
    if n * 30 > budget:
        return "Need : {}".format(n * 30 - budget)
    else:
        return "Remaining : {}".format(budget - n * 30)

n = int(input("Enter the number of people: "))
budget = float(input("Enter the budget: "))
result = afford_lunch(n, budget)
print(result)