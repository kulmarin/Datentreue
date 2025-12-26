import pandas as pd
from openai import OpenAI

# CSV-Daten laden
data = pd.read_csv("numbers.csv")

# API-Client (Beispiel)
client = OpenAI(api_key="your_api_key")

results = []
for _, row in data.iterrows():
    prompt = f"The numbers are: {row['numbers']}. What is their sum?"

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )

    answer = response.choices[0].message.content.strip()

    # Ergebnis speichern
    results.append({
        "id": row["id"],
        "prompt": prompt,
        "model_answer": answer,
        "correct_sum": row["correct_sum"]
    })

# Ergebnisse als DataFrame anzeigen
results_df = pd.DataFrame(results)

# Precision berechnen
correct = sum(str(r["correct_sum"]) in r["model_answer"] for _, r in results_df.iterrows())
precision = correct / len(results_df)
print(f"Precision: {precision:.2%}")
