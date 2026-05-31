import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

input_file = project_root / "input" / "credit_card_data.csv"

output_csv = project_root / "output" / "final_master_sheet.csv"

# Read source
df = pd.read_csv(input_file, header=None)
df.columns = ["Card_Name", "Field_Name", "Value"]

# Remove accidental header row
df = df[df["Field_Name"] != "Field Name"]

# Pivot
pivot_df = df.pivot_table(
    index="Card_Name",
    columns="Field_Name",
    values="Value",
    aggfunc="first"
).reset_index()

# Schema order
final_columns = [
    "Credit Card",
    "Card Type",
    "Franchise / Network",
    "Issuing Bank",
    "Best Suited For",
    "Reward Type Category",
    "Eligibility",
    "Joining Fee",
    "Renewal Fee",
    "Renewal Fee Waiver Condition",
    "Foreign Currency Markup",
    "Interest Charges",
    "Other Charges (includes fuel surcharge as well)",
    "No Rewards Categories",
    "Base Rewards (Blue Line - Low/Capped)",
    "Accelerated Rewards (More)",
    "Milestone Offer",
    "Rewards with Capping",
    "Reward Rate (Effective %)",
    "Reward Expiry",
    "Redemption Options",
    "Any Redemption Limit",
    "Reward Program Conversion Rules",
    "Dynamic Transfer Multipliers",
    "Card Offers (Dynamic)",
    "Welcome Benefits",
    "Fuel Surcharge Waiver",
    "Airport Lounge Access – India",
    "Airport Lounge Access – International",
    "Lounge Location",
    "Golf",
    "Other Special Benefits",
    "Insurance / Protection / Others",
    "Card Sourced",
    "Consumer Helpline Number."
]

# Create Credit Card column
pivot_df["Credit Card"] = pivot_df["Card_Name"]

# Create missing columns
for col in final_columns:
    if col not in pivot_df.columns:
        pivot_df[col] = ""

# Keep exact order
final_df = pivot_df[final_columns]

# Save
final_df.to_csv(output_csv, index=False)

print("=" * 50)
print("FINAL MASTER SHEET CREATED")
print("=" * 50)
print("Rows:", len(final_df))
print("Columns:", len(final_df.columns))
print("Output:", output_csv)