import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

pivot_file = project_root / "output" / "pivot_output.csv"

df = pd.read_csv(pivot_file)

print("\nTOTAL OUTPUT COLUMNS :", len(df.columns))

print("\nOUTPUT COLUMN LIST:\n")

for i, col in enumerate(df.columns, start=1):
    print(f"{i}. {col}")