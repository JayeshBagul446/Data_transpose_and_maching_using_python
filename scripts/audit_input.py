import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

input_file = project_root / "input" / "credit_card_data.csv"

df = pd.read_csv(input_file, header=None)
df.columns = ["Card_Name", "Field_Name", "Value"]

# Remove header row accidentally loaded as data
df = df[df["Field_Name"] != "Field Name"]

print("TOTAL RECORDS :", len(df))
print("UNIQUE CREDIT CARDS :", df["Card_Name"].nunique())

print("\nFIRST 5 ROWS:")
print(df.head())