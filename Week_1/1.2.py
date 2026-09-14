def pay_lunch(n):
    return f"The cost is ${n * 30:.2f}"

people = int(input("Enter the number of people: "))
pay = pay_lunch(people)
print(pay)