import pandas as pd
import numpy as np

np.random.seed(42)

N_CUSTOMERS = 1000

customers = pd.DataFrame({
    "customer_id": range(1, N_CUSTOMERS + 1),
    "age": np.random.randint(18, 65, N_CUSTOMERS),
    "gender": np.random.choice(["Male", "Female"], N_CUSTOMERS),
    "signup_days_ago": np.random.randint(30, 1000, N_CUSTOMERS),
})

print(customers.head())


