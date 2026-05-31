import pandas as pd
from pathlib import Path

# Project Root
project_root = Path(__file__).resolve().parent.parent

# Input File
input_file = project_root / "input" / "credit_card_data.csv"

# Output File
output_file = project_root / "output" / "pivot_output.csv"

# Read Source Data
df = pd.read_csv(input_file, header=None)
df.columns = ["Card_Name", "Field_Name", "Value"]

# Remove accidental header row
df = df[df["Field_Name"] != "Field Name"]

# Convert to Pivot Format
pivot_df = df.pivot_table(
    index="Card_Name",
    columns="Field_Name",
    values="Value",
    aggfunc="first"
).reset_index()

# Save Output
pivot_df.to_csv(output_file, index=False)

print("Pivot Completed Successfully")
print("Rows :", len(pivot_df))
print("Columns :", len(pivot_df.columns))
print("Output :", output_file)