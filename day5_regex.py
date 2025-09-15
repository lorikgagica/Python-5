# Regular Expression for Patter Matching

import re

text = "Contact me at 123-456-7890"
digits = re.findall(r"\d+", text)
print(digits)

update_text = re.sub(r"\d", "X", text)
print(update_text)
