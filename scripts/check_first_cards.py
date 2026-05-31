import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

schema_df = pd.read_csv(project_root / "schema" / "schema_master.csv")

print("Total rows:", len(schema_df))

print("\nFirst 20 cards:")
for card in schema_df["Credit Card"].head(20):
    print(card)

print("\nLast 20 cards:")
for card in schema_df["Credit Card"].tail(20):
    print(card)