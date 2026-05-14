import re

class Ucode:

    @classmethod
    def clean_text(cls, text):
        pattern = "&lt;"
        text = re.sub(pattern= pattern, repl="<", string=text)
        pattern = "&gt;"
        text = re.sub(pattern=pattern, repl=">", string=text)
        return text

