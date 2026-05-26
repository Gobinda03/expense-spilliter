from collections import defaultdict

def calculate_balances(expenses, members):
    total_expense = 0
    paid_map = defaultdict(float)

    for expense in expenses:
        _, group_id, title, amount, paid_by, category, expense_date = expense
        total_expense += amount
        paid_map[paid_by] += amount

    equal_share = total_expense/len(members)

    balances = {}

    for member in members:
        paid = paid_map[member]
        balances[member] = round(paid - equal_share, 2)

    return total_expense, equal_share, balances


def simplify_settlements(balances):
    creditors = []
    debtors = []

    for person, amount in balances.items():
        if amount > 0:
            creditors.append([person, amount])
        elif amount < 0:
            debtors.append([person, -amount])

    settlements = []
    i = 0
    j = 0

    while i < len(debtors) and j < len(creditors):
        debtor_name, debt_amount = debtors[i]
        creditor_name, credit_amount = creditors[j]

        settled_amount = min(debt_amount, credit_amount)

        settlements.append(
            f"{debtor_name} pays {creditor_name} ₹{settled_amount:.2f}"
        ) 
        debtors[i][1] -= settled_amount
        creditors[j][1] -= settled_amount

        if debtors[i][1] == 0:
            i += 1
        if creditors[j][1] == 0:
            j += 1

    return settlements