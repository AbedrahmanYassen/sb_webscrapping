
import re


def clean_and_check(phone_string):
    clean_number = re.sub(r'[^\d+]', '', phone_string)
    return len(clean_number) >= 10 and clean_number.replace('+', '').isdigit()