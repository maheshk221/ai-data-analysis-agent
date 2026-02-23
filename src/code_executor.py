import pandas as pd

FORBIDDEN_KEYWORDS = [
    "import",
    "open(",
    "exec(",
    "eval(",
    "__",
    "os.",
    "sys.",
    "subprocess",
    "write(",
    "read(",
    "to_csv",
    "to_excel"
]

def is_safe_code(code: str) -> bool:
    for keyword in FORBIDDEN_KEYWORDS:
        if keyword in code:
            return False
    return True


def execute_code(df: pd.DataFrame, code: str):
    """
    Executes generated pandas code safely.
    """

    if not is_safe_code(code):
        return None, "Unsafe code detected."

    safe_globals = {"df": df}
    safe_locals = {}

    try:
        result = eval(code, safe_globals, safe_locals)
        return result, None
    except Exception as e:
        return None, str(e)