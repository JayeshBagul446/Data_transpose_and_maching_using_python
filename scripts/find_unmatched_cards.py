import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

schema_df = pd.read_csv(project_root / "schema" / "schema_master.csv")
final_df = pd.read_csv(project_root / "output" / "final_master_sheet.csv")

schema_cards = set(schema_df["Credit Card"].astype(str).str.strip())
final_cards = set(final_df["Credit Card"].astype(str).str.strip())

print("\nCards in Final but not matching Schema:\n")

count = 0
for card in sorted(final_cards):
    if card not in schema_cards:
        print(card)
        count += 1
        if count >= 50:
            break

print("\nTotal unmatched shown:", count)