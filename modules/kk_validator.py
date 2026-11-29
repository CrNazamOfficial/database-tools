from core.validator import digits_only

def validate_kk(value):
    digits = digits_only(value)
    return {"input_length":len(digits),"format_valid":len(digits)==16 and digits.isdigit(),
            "note":"Format check only. Does not identify a household or verify a government record."}
