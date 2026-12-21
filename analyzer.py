def categorize(merchant):
    categories = {
        "Starbucks": "Food & Dining",
        "Chipotle": "Food & Dining",
        "Netflix": "Entertainment",
        "Spotify": "Entertainment",
        "Costco": "Groceries",
        "Chevron": "Transportation",
        "Uber": "Transportation",
        "Amazon": "Shopping",
        "Target": "Shopping",
        "Apple": "Electronics"
    }

    if merchant in categories:
        return categories[merchant]
    else:
        return "Other"

def detect_subscriptions(transactions):
    subscriptions = []

    for merchant in transactions["merchant"].unique():
        purchases = transactions[
            transactions["merchant"] == merchant
        ]

        months = purchases["date"].dt.to_period("M").nunique()

        if months >= 2:
            if purchases["amount"].nunique() == 1:
                subscriptions.append({
                    "Merchant": merchant,
                    "Monthly Cost": purchases["amount"].iloc[0]
                })

    return subscriptions

def detect_anomalies(transactions):
    average = transactions["amount"].mean()
    std = transactions["amount"].std()

    threshold = average + 2 * std

    anomalies = transactions[
        transactions["amount"] > threshold
    ]

    return anomalies