from bank import process_transactions
from cricket import analyze_players


def run_bank_example():
    transactions = [
        {"account": "1001", "type": "deposit", "amount": 25000},
        {"account": "1002", "type": "deposit", "amount": 8000},
        {"account": "1001", "type": "withdrawal", "amount": 5000},
        {"account": "1003", "type": "withdrawal", "amount": 15000},
    ]
    return process_transactions(transactions)


def run_cricket_example():
    players = [
        {"name": "Sam", "runs": 520, "balls": 400, "wickets": 2},
        {"name": "Raj", "runs": 600, "balls": 350, "wickets": 1},
        {"name": "Lee", "runs": 120, "balls": 60, "wickets": 25},
    ]
    return analyze_players(players)


def main():
    print("--- Bank Report ---")
    from pprint import pprint
    pprint(run_bank_example())
    print("\n--- Cricket Report ---")
    pprint(run_cricket_example())


if __name__ == "__main__":
    main()
