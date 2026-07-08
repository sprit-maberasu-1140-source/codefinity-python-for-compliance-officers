import seaborn as sns
import matplotlib.pyplot as plt
from collections import defaultdict
from datetime import datetime, timedelta

transactions = [
    {"id": 1, "amount": 12000, "account_id": "A001", "timestamp": "2024-06-01T09:00:00"},
    {"id": 2, "amount": 4500, "account_id": "A002", "timestamp": "2024-06-01T09:05:00"},
    {"id": 3, "amount": 200, "account_id": "A003", "timestamp": "2024-06-01T09:07:00"},
    {"id": 4, "amount": 9900, "account_id": "A001", "timestamp": "2024-06-01T09:10:00"},
    {"id": 5, "amount": 15000, "account_id": "A004", "timestamp": "2024-06-01T09:15:00"},
    {"id": 6, "amount": 500, "account_id": "A002", "timestamp": "2024-06-01T09:17:00"},
    {"id": 7, "amount": 7000, "account_id": "A005", "timestamp": "2024-06-01T09:18:00"},
    {"id": 8, "amount": 11000, "account_id": "A006", "timestamp": "2024-06-01T09:19:00"},
    {"id": 9, "amount": 100, "account_id": "A003", "timestamp": "2024-06-01T09:20:00"},
    {"id": 10, "amount": 300, "account_id": "A002", "timestamp": "2024-06-01T09:21:00"},
]

blacklist = {"A004", "A007"}

def rule_amount_threshold(tx, threshold=10000):
    if tx["amount"] > threshold:
        return True, f"Amount exceeds threshold of {threshold}"
    return False, ""

def rule_blacklist(tx, blacklist_set):
    if tx["account_id"] in blacklist_set:
        return True, "Account is blacklisted"
    return False, ""

def rule_frequency(transactions, window_minutes=10, max_tx=2):
    violations = []
    txs_by_account = defaultdict(list)
    for tx in transactions:
        txs_by_account[tx["account_id"]].append(tx)
    for account, txs in txs_by_account.items():
        txs_sorted = sorted(txs, key=lambda x: x["timestamp"])
        for i in range(len(txs_sorted)):
            count = 1
            t0 = datetime.fromisoformat(txs_sorted[i]["timestamp"])
            for j in range(i+1, len(txs_sorted)):
                t1 = datetime.fromisoformat(txs_sorted[j]["timestamp"])
                if (t1 - t0) <= timedelta(minutes=window_minutes):
                    count += 1
            if count > max_tx:
                for k in range(i, i+count):
                    if k < len(txs_sorted):
                        violations.append({
                            "id": txs_sorted[k]["id"],
                            "rule": "Frequency",
                            "reason": f"More than {max_tx} transactions in {window_minutes} minutes"
                        })
                break
    return violations

def collect_violations(transactions, blacklist):
    violations = []
    for tx in transactions:
        violated, reason = rule_amount_threshold(tx)
        if violated:
            violations.append({"id": tx["id"], "rule": "AmountThreshold", "reason": reason})
        violated, reason = rule_blacklist(tx, blacklist)
        if violated:
            violations.append({"id": tx["id"], "rule": "Blacklist", "reason": reason})
    freq_violations = rule_frequency(transactions)
    violations.extend(freq_violations)
    return violations

def print_report(violations):
    print("Compliance Violations Report")
    for v in violations:
        print(f"Transaction {v['id']}: Rule - {v['rule']} | Reason - {v['reason']}")

def visualize_violations(violations):
    rule_counts = defaultdict(int)
    for v in violations:
        rule_counts[v["rule"]] += 1
    rules = list(rule_counts.keys())
    counts = list(rule_counts.values())
    sns.barplot(x=rules, y=counts)
    plt.title("Number of Violations per Rule")
    plt.xlabel("Rule")
    plt.ylabel("Violations")
    plt.show()

violations = collect_violations(transactions, blacklist)
print_report(violations)
visualize_violations(violations)
