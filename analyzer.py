import csv

def read_expenses(filename):
    expenses = []
    with open(filename, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            expenses.append({
                'category': row['category'],
                'description': row['description'],
                'amount': float(row['amount'].replace(',', ''))
            })
    return expenses

def total_by_category(expenses):
    totals = {}
    for expense in expenses:
        category = expense['category']
        amount = expense['amount']
        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount
    return totals

def show_report(expenses):
    total = sum(e['amount'] for e in expenses)
    totals = total_by_category(expenses)

    print("\n===== EXPENSE REPORT =====")
    print(f"Total spent: ${total:,.0f}")
    print("\nBy category:")
    for category, amount in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        percentage = (amount / total) * 100
        print(f"  {category}: ${amount:,.0f} ({percentage:.1f}%)")
    print("==========================\n")

expenses = read_expenses('gastos.csv')
show_report(expenses)