import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

input_file = project_root / "input" / "credit_card_data.csv"

df = pd.read_csv(input_file, header=None)
df.columns = ["Card_Name", "Field_Name", "Value"]

df = df[df["Field_Name"] != "Field Name"]

search_fields = [
    "Joining Fee",
    "Base Rewards (Blue Line - Low/Capped)",
    "Accelerated Rewards (More)"
]

for field in search_fields:
    count = (df["Field_Name"] == field).sum()
    print(f"{field} --> {count}")