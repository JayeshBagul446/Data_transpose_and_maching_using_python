import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

# Files
schema_file = project_root / "schema" / "schema_master.csv"
final_file = project_root / "output" / "final_master_sheet.csv"

# Read files
schema_df = pd.read_csv(schema_file)
final_df = pd.read_csv(final_file)

# Create order mapping from schema file
card_order = schema_df["Credit Card"].tolist()

order_map = {card: idx for idx, card in enumerate(card_order)}

# Apply ordering
final_df["sort_order"] = final_df["Credit Card"].map(order_map)

# Sort
final_df = final_df.sort_values("sort_order")

# Remove helper column
final_df = final_df.drop(columns=["sort_order"])

# Save back
final_df.to_csv(final_file, index=False)

print("=" * 50)
print("REORDERING COMPLETED")
print("=" * 50)

print("Rows:", len(final_df))
print("First Card:", final_df.iloc[0]["Credit Card"])
print("Last Card:", final_df.iloc[-1]["Credit Card"])