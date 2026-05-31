import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

schema_df = pd.read_csv(project_root / "schema" / "schema_master.csv")
final_df = pd.read_csv(project_root / "output" / "final_master_sheet.csv")

print("SCHEMA FIRST 20:")
for card in schema_df["Credit Card"].head(20):
    print(card)

print("\nFINAL FIRST 20:")
for card in final_df["Credit Card"].head(20):
    print(card)