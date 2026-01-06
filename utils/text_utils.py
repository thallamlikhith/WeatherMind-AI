import re

def clean_text(text: str) -> str:
    text = re.sub(r"#+", "", text)
    text = text.replace("*", "")
    return text.strip()
