import json, re

with open("Diabetes Classification.ipynb") as f:
    content = f.read()
content = re.sub(r",\s*}", "}", content)
content = re.sub(r",\s*]", "]", content)
json.loads(content)  # If no error, it's fixed
