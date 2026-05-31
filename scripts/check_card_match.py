import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

schema_df = pd.read_csv(project_root / "schema" / "schema_master.csv")
final_df = pd.read_csv(project_root / "output" / "final_master_sheet.csv")

schema_cards = set(schema_df["Credit Card"].astype(str).str.strip())
final_cards = set(final_df["Credit Card"].astype(str).str.strip())

matched = schema_cards.intersection(final_cards)

print("Schema Cards :", len(schema_cards))
print("Final Cards  :", len(final_cards))
print("Exact Matches:", len(matched))