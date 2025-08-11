import re

def detect_script(text):
    # Remove whitespace and punctuation before counting
    clean_text = re.sub(r'[\s\d\W_]+', '', text, flags=re.UNICODE)
    if not clean_text:
        return "unknown"

    telugu = sum(1 for c in clean_text if 0x0C00 <= ord(c) <= 0x0C7F)
    devanagari = sum(1 for c in clean_text if 0x0900 <= ord(c) <= 0x097F)
    latin = sum(1 for c in clean_text if 0x0041 <= ord(c) <= 0x007A or 0x00C0 <= ord(c) <= 0x024F)

    total_chars = len(clean_text)

    # Calculate ratios
    tel_ratio = telugu / total_chars
    dev_ratio = devanagari / total_chars
    lat_ratio = latin / total_chars

    if tel_ratio >= 0.4:  # Lowered threshold to avoid false "mixed"
        return "tel"
    elif dev_ratio >= 0.4:
        return "hin"
    elif lat_ratio >= 0.6:
        return "eng"
    else:
        return "mixed"
