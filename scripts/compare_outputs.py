import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

schema_df = pd.read_csv(project_root / "schema" / "schema_master.csv")
final_df = pd.read_csv(project_root / "output" / "final_master_sheet.csv")

print("Schema Rows   :", len(schema_df))
print("Schema Cols   :", len(schema_df.columns))

print("Final Rows    :", len(final_df))
print("Final Cols    :", len(final_df.columns))

print("\nSchema First Card:")
print(schema_df.iloc[0]["Credit Card"])

print("\nFinal First Card:")
print(final_df.iloc[0]["Credit Card"])

print("\nSchema Last Card:")
print(schema_df.iloc[-1]["Credit Card"])

print("\nFinal Last Card:")
print(final_df.iloc[-1]["Credit Card"])