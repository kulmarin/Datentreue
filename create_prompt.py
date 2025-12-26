import pandas as pd
from openai import OpenAI

client = OpenAI(api_key=
                "")

data = pd.read_csv("numbers.csv")
results = []

for _, row in data.iterrows():
    prompt = f"The numbers are: {row['numbers']}. What is their sum?"
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    answer = response.choices[0].message.content
    results.append({"id": row["id"], "answer": answer})


#with open("products_10.csv") as f:
#    csv_text = f.read()

#prompt = f"""
#Ich habe eine CSV-Datei mit den Spalten product_ID, price, amount:
#{csv_text}

#Bitte berechne:
#1. Summe der amount-Spalte
#2. Gesamtumsatz (price * amount)
#"""

# Dann Precision berechnen:
# precision = number_correct / total

