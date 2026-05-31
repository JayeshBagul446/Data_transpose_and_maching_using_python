import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

schema_file = project_root / "schema" / "schema_master.csv"

print("Schema File Path:")
print(schema_file)

df = pd.read_csv(schema_file)

print("\nTOTAL SCHEMA COLUMNS:", len(df.columns))

for i, col in enumerate(df.columns, start=1):
    print(f"{i}. {col}")