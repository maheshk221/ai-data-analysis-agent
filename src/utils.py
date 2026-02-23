def clean_code(code: str) -> str:
    """
    Removes markdown formatting if model returns ```python ... ```
    """
    code = code.strip()

    if code.startswith("```"):
        code = code.split("```")[1]
    
    return code.strip()