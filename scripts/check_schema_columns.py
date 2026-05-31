import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

schema_file = project_root / "schema" / "schema_master.csv"

df = pd.read_csv(schema_file)

print(df.columns.tolist())