'''p>Generate 300 delivery times for each of two branches of a fictional Ahmedabad tiffin service in a notebook named
 'tiffin_spread.ipynb': branch 'Navrangpura' with mean 32 and standard deviation 4 minutes, branch 'Maninagar' with mean 32 
and standard deviation 12 minutes. Use `np.random.seed(42)`, clip values at a minimum of 10, and save columns order_id, branch and delivery_minutes as 
'tiffin_delivery.csv'.</p>'''
import numpy as np
import pandas as pd

# Random seed
np.random.seed(42)

# Generate delivery times
navrangpura = np.random.normal(32, 4, 300)
maninagar = np.random.normal(32, 12, 300)

# Clip minimum value at 10
navrangpura = np.clip(navrangpura, 10, None)
maninagar = np.clip(maninagar, 10, None)

# Create DataFrames
df1 = pd.DataFrame({
    "order_id": range(1, 301),
    "branch": "Navrangpura",
    "delivery_minutes": navrangpura
})

df2 = pd.DataFrame({
    "order_id": range(301, 601),
    "branch": "Maninagar",
    "delivery_minutes": maninagar
})

# Combine both branches
df = pd.concat([df1, df2], ignore_index=True)

# Save CSV file
df.to_csv("tiffin_delivery.csv", index=False)

# Display dataset
print(df.head())
print(df.tail())
print(df.shape)
