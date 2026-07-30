from typing import List, Dict, Any

def process_transactions(transactions: List[Dict[str, Any]]) -> Dict[str, Any]:
    balances: Dict[str, float] = {}
    total_deposits = 0.0
    total_withdrawals = 0.0
    suspicious_withdrawals = []

    for tx in transactions:
        acct = str(tx.get("account"))
        ttype = str(tx.get("type", "")).lower()
        amount = float(tx.get("amount", 0))
        if acct not in balances:
            balances[acct] = 0.0

        if ttype in ("deposit", "d"):
            balances[acct] += amount
            total_deposits += amount
        elif ttype in ("withdrawal", "w"):
            balances[acct] -= amount
            total_withdrawals += amount
            if amount > 10000:
                suspicious_withdrawals.append({"account": acct, "amount": amount})
        else:
            # unknown transaction type: ignore
            continue

    # find account with highest balance
    highest_account = None
    highest_balance = None
    if balances:
        highest_account = max(balances.items(), key=lambda kv: kv[1])[0]
        highest_balance = balances[highest_account]

    return {
        "total_deposits": total_deposits,
        "total_withdrawals": total_withdrawals,
        "highest_account": highest_account,
        "highest_balance": highest_balance,
        "suspicious_withdrawals": suspicious_withdrawals,
        "final_balances": balances,
    }

if __name__ == "__main__":
    sample = [
        {"account": "A1", "type": "deposit", "amount": 20000},
        {"account": "A2", "type": "deposit", "amount": 5000},
        {"account": "A1", "type": "withdrawal", "amount": 15000},
        {"account": "A3", "type": "withdrawal", "amount": 200},
        {"account": "A2", "type": "withdrawal", "amount": 12000},
    ]
    out = process_transactions(sample)
    from pprint import pprint
    pprint(out)
