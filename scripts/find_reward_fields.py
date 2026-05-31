import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

input_file = project_root / "input" / "credit_card_data.csv"

df = pd.read_csv(input_file, header=None)
df.columns = ["Card_Name", "Field_Name", "Value"]

df = df[df["Field_Name"] != "Field Name"]

unique_fields = sorted(df["Field_Name"].dropna().unique())

print("FIELDS CONTAINING 'Reward':\n")

for field in unique_fields:
    if "Reward" in field:
        print(field)