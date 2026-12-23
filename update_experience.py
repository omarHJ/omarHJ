from datetime import date
from pathlib import Path

START_YEAR = 2024
START_MONTH = 10

today = date.today()

months = (
    (today.year - START_YEAR) * 12
    + today.month - START_MONTH
)

years = months // 12

experience = f"{years}+"

readme = Path("README.md")
content = readme.read_text()

start = "<!--START_YEAR-->"
end = "<!--END_YEAR-->"

before, rest = content.split(start)
_, after = rest.split(end)

content = before + start + experience + end + after

readme.write_text(content)