import re

def digits_only(value):
    return re.sub(r"\D", "", str(value or ""))

def valid_npsn(value):
    return bool(re.fullmatch(r"\d{8}", digits_only(value)))
