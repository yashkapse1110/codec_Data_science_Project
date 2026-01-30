import pandas as pd
import numpy as np

customers = pd.read_csv("customers_data.csv")

transactions = []

for _, row in customers.iterrows():
    num_txn = np.random.poisson(lam=8)

    for _ in range(num_txn):
        transactions.append({
            "customer_id": row["customer_id"],
            "amount": round(np.random.uniform(100, 5000), 2),
            "days_ago": np.random.randint(1, row["signup_days_ago"])
        })

transactions = pd.DataFrame(transactions)
# transactions.to_csv("transactions_data.csv", index=False)