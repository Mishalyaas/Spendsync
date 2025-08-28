def calculate_settlements(group):
    members = group["members"]
    expenses = group["expenses"]

    balances = {member: 0.0 for member in members}
    total_expenses = sum(exp['amount'] for exp in expenses)
    share_per_person = total_expenses / len(members) if members else 0

    for member in members:
        balances[member] -= share_per_person
    for expense in expenses:
        balances[expense["paid_by"]] += expense["amount"]

    creditors = {user: amount for user, amount in balances.items() if amount > 0.01}
    debtors = {user: -amount for user, amount in balances.items() if amount < -0.01}

    settlements = []

    sorted_creditors = sorted(creditors.items(), key=lambda item: item[1], reverse=True)
    sorted_debtors = sorted(debtors.items(), key=lambda item: item[1], reverse=True)

    c_idx, d_idx = 0, 0
    while c_idx < len(sorted_creditors) and d_idx < len(sorted_debtors):
        creditor_email, credit_amount = sorted_creditors[c_idx]
        debtor_email, debt_amount = sorted_debtors[d_idx]

        amount_to_settle = min(credit_amount, debt_amount)

        settlements.append({
            "from": debtor_email,
            "to": creditor_email,
            "amount": amount_to_settle
        })

        new_credit = credit_amount - amount_to_settle
        new_debt = debt_amount - amount_to_settle

        sorted_creditors[c_idx] = (creditor_email, new_credit)
        sorted_debtors[d_idx] = (debtor_email, new_debt)

        if new_credit < 0.01:
            c_idx += 1
        if new_debt < 0.01:
            d_idx += 1

    return settlements
