import pandas as pd

data = {
    "file": ["products5", "products10", "products50", "products100"],
    "sum_amount": [227, 436, 2559, 4823],
    "total_revenue": [12419, 26166, 141882, 249684],
    "total_revenue_filtered": [12362, 25408, 141324, 248082]
}

df = pd.DataFrame(data)

df.to_csv("summary_results.csv", index=False)

print(df)

data = {
    "file": ["products5", "products10", "products50", "products100"],
    "sum_amount": [227, 436, 2559, 4823],
    "total_revenue": [12419, 26166, 141882, 249684],
    "total_revenue_filtered": [12362, 25408, 141324, 248082]
}

df = pd.DataFrame(data)

df.to_csv("summary_results.csv", index=False)

print(df)
