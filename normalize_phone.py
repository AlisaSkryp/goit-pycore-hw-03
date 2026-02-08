import re

def normalize_phone(phone_number):
    sanitized_number = re.sub(r"[^\d+]", "", phone_number)

    if sanitized_number.startswith("+"):
        return sanitized_number
    
    elif sanitized_number.startswith("380"):
        return "+" + sanitized_number
    else:
        return "+38" + sanitized_number
    