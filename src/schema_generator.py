import pandas as pd

def generate_schema(df: pd.DataFrame) -> str:
    schema_lines = []

    for col in df.columns:
        dtype = str(df[col].dtype)
        schema_lines.append(f"- {col} ({dtype})")

    schema_string = "\n".join(schema_lines)

    return f"""
DataFrame Name: df

Columns:
{schema_string}
"""