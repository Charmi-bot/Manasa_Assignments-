Employees=[
    {
    "name": "Mahendra",
    "Id": "E001",
    "Allocated_budget": 10000,
    "Expenses": [{"Transportation": 2000},
                 {"Accommodation": 3000},
                 {"Food": 1500},
                 {"Shopping": 1000},
                 {"Activities": 500}]
    },
    {
        "name": "Siddharth",
        "Id": "E002",
        "Allocated_budget": 12000,
        "Expenses": [{"Transportation": 2500},
                     {"Accommodation": 4000},
                     {"Food": 2000},
                     {"Shopping": 1500},
                     {"Activities": 1000}]
    },
    {
        "name": "Manasa",
        "Id": "E003",
        "Allocated_budget": 15000,
        "Expenses": [{"Transportation": 3000},
                     {"Accommodation": 3500},
                     {"Food": 1800},
                     {"Shopping": 1200},
                     {"Activities": 800}]
    },
    {
        "name": "Harini",
        "Id": "E004",
        "Allocated_budget": 8000,
        "Expenses": [{"Transportation": 1500},
                     {"Accommodation": 2500},
                     {"Food": 1200},
                     {"Shopping": 800},
                     {"Activities": 500}]
    },
    {
        "name": "DhanaLakshmxmi",
        "Id": "E005",
        "Allocated_budget": 9000,
        "Expenses": [{"Transportation": 1800},
                     {"Accommodation": 2800},
                     {"Food": 1500},
                     {"Shopping": 1000},
                     {"Activities": 2700}]
    },
    {
        "name": "Charmi",
        "Id": "E006",
        "Allocated_budget": 11000,
        "Expenses": [{"Transportation": 2200},
                     {"Accommodation": 3200},
                     {"Food": 1700},
                     {"Shopping": 5000},
                     {"Activities": 800}]
    },
    {
        "name": "Hemanth",
        "Id": "E007",
        "Allocated_budget": 10500,
        "Expenses": [{"Transportation": 2100},
                     {"Accommodation": 3100},
                     {"Food": 1600},
                     {"Shopping": 1100},
                     {"Activities": 4700}]
    },
    {
        "name": "suchith",
        "Id": "E008",
        "Allocated_budget": 10500,
        "Expenses": [{"Transportation": 2100},
                     {"Accommodation": 3100},
                     {"Food": 1600},
                     {"Shopping": 1100},
                     {"Activities": 4700}]
    }
]
#data of the employess
print("total expenses of each employee")
for employee in Employees:
    total_expenses = 0

    for expense in employee["Expenses"]:
        total_expenses += list(expense.values())[0]

    print(employee["name"], ":", total_expenses)
#remaning budget and percentage
    remaining_budget = employee["Allocated_budget"] - total_expenses
    remaining_budget_percentage = (remaining_budget / employee["Allocated_budget"]) * 100
    print("Remaining budget percentage for", employee["name"], ":", remaining_budget_percentage, "%")
    print("Remaining budget for", employee["name"], ":", remaining_budget)
#categories
    budget_utilization_percentage = (total_expenses / employee["Allocated_budget"]) * 100
    print("Budget utilization percentage for", employee["name"], ":", budget_utilization_percentage, "%")
    if budget_utilization_percentage >100:
        print(employee["name"], "Budget Exceeded")
    elif budget_utilization_percentage > 50 and budget_utilization_percentage < 80:
        print(employee["name"], "Normal spending")
    elif budget_utilization_percentage > 80 and budget_utilization_percentage < 100:
        print(employee["name"], "High spending")
    else:
        print(employee["name"], "low spending")
#highest and lowest spenders
employee_totals = {}
for employee in Employees:
    employee_totals[employee["name"]] = sum(
        list(expense.values())[0] for expense in employee["Expenses"]
    )
highest = max(employee_totals.values())
lowest = min(employee_totals.values())
highest_spenders = [name for name, amount in employee_totals.items() if amount == highest]
lowest_spenders = [name for name, amount in employee_totals.items() if amount == lowest]
print("Highest spenders:", highest_spenders, "-", highest)
print("Lowest spenders:", lowest_spenders, "-", lowest)
#budget exceeded and less than 10
for employee in Employees:
    spent = sum(list(x.values())[0] for x in employee["Expenses"])
    remaining = employee["Allocated_budget"] - spent

    if remaining < 0:
        print(employee["name"], "- Budget Exceeded")
    elif remaining < employee["Allocated_budget"] * 0.10:
        print(employee["name"], "- Less than 10% budget remaining")
#toatl group budget,total group expenses and avg budget expenses
total_group_budget = sum(emp["Allocated_budget"] for emp in Employees)
total_group_expenses = sum(sum(list(x.values())[0] for x in emp["Expenses"]) for emp in Employees)
average_budget_expenses = total_group_expenses / len(Employees)
print("Total group budget:", total_group_budget)
print("Total group expenses:", total_group_expenses)
print("Average budget expenses:", average_budget_expenses)
#to idnetify the people who spent 40% in the shopping categories
for employee in Employees:
    total_expenses = sum(list(x.values())[0] for x in employee["Expenses"])
    if total_expenses > average_budget_expenses:
        print(employee["name"], "above the avg budget expenses")
for e in Employees:
    for x in e["Expenses"]:
        if "Shopping" in x:
            shopping = x["Shopping"]
            if shopping > e["Allocated_budget"] * 0.40:
                print(e["name"], "-spending", shopping)
#highest amount in the categories wise
categories = ["Transportation", "Accommodation", "Food", "Shopping", "Activities"]
for category in categories:
    highest = 0
    for e in Employees:
        for x in e["Expenses"]:
            if category in x and x[category] > highest:
                highest = x[category]

    print("\n", category, "- Highest Amount:", highest)

    for e in Employees:
        for x in e["Expenses"]:
            if category in x and x[category] == highest:
                print("Employee:", e["name"])
#rank of the emoloyess
rank_of_total_expenses = sorted(
    Employees,
    key=lambda x: sum(list(y.values())[0] for y in x["Expenses"]),
    reverse=True
)
rank = 1
print("\nRank of Employees based on total expenses:")
for e in rank_of_total_expenses:
    print(rank, e["name"])
    rank += 1  
#finding the employees whose spend more in shopping more than combination of food and transportation
for e in Employees:
    food = transportation = shopping = 0
    for x in e["Expenses"]:
        if "Food" in x:
            food = x["Food"]
        elif "Transportation" in x:
            transportation = x["Transportation"]
        elif "Shopping" in x:
            shopping = x["Shopping"]

    if shopping > food + transportation:
        print(e["name"]," - Shopping expenses are greater than the sum of Food and Transportation expenses")   
#toatl expenses,remaining,utilization and categoration on teh utilization 
for e in Employees:
    total_expenses = sum(list(x.values())[0] for x in e["Expenses"])

    remaining = e["Allocated_budget"] - total_expenses
    utilization = (total_expenses / e["Allocated_budget"]) * 100

    if utilization > 100:
        status = "Budget Exceeded"
    elif utilization >= 80:
        status = "High Spending"
    elif utilization >= 50:
        status = "Normal Spending"
    else:
        status = "Low Spending"

    print("\nEmployee ID:", e["Id"])
    print("Employee Name:", e["name"])

    print("Total Expenses:", total_expenses)
    print("Allocated Budget:", e["Allocated_budget"])
    print("Remaining Budget:", remaining)
    print("Budget Utilization:", round(utilization, 2), "%")
    print("Spending Status:", status)
