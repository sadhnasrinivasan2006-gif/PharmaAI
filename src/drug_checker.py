import pandas as pd


df = pd.read_csv("data/drug_interactions.csv")

def check_interactions(drugs):
    drugs = [d.strip().lower() for d in drugs.split(",")]
    results = []

    for i in range(len(drugs)):
        for j in range(i + 1, len(drugs)):
            d1, d2 = drugs[i], drugs[j]

            match = df[
                ((df["drug1"] == d1) & (df["drug2"] == d2)) |
                ((df["drug1"] == d2) & (df["drug2"] == d1))
            ]

            if not match.empty:
                row = match.iloc[0]
                results.append(
                    f"{d1} + {d2} → {row['warning']} (Severity: {row['severity']})"
                )

    return results if results else ["No known interactions"]