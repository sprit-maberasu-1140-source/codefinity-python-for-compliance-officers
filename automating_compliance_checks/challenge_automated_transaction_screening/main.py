def screen_transactions(transactions, blacklist, threshold):
    flagged = []
    for tx in transactions:
        if tx["amount"] > threshold:
            flagged.append({"id": tx["id"], "reason": "amount"})
        if tx["account_id"] in blacklist:
            flagged.append({"id": tx["id"], "reason": "blacklist"})
    return flagged

transactions = [
    {"id": 1, "amount": 12000, "account_id": "A123", "timestamp": "2024-06-01T10:00:00"},
    {"id": 2, "amount": 500, "account_id": "B456", "timestamp": "2024-06-01T11:00:00"},
    {"id": 3, "amount": 25000, "account_id": "X999", "timestamp": "2024-06-01T12:00:00"},
    {"id": 4, "amount": 7000, "account_id": "C789", "timestamp": "2024-06-01T13:00:00"},
    {"id": 5, "amount": 300, "account_id": "Y888", "timestamp": "2024-06-01T14:00:00"},
]

blacklist = ["X999", "Y888"]
threshold = 10000

flagged = screen_transactions(transactions, blacklist, threshold)
print(flagged)