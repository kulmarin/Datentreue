import pandas as pd

# Beispiel für eine Datei
df = pd.read_csv('products100.csv')

# 1. Summe der Mengen
total_amount = df['amount'].sum()
print( total_amount)

# 2. Gesamtumsatz
df['revenue'] = df['price'] * df['amount']
total_revenue = df['revenue'].sum()
return total_revenue

# 3. Umsatz für Mengen > 10
revenue_filtered = df[df['amount'] > 10]['revenue'].sum()
return revenue_filtered