"""Print the 2027 bank holidays in England and Wales from the GOV.UK API."""
import json
from urllib.request import urlopen

with urlopen("https://www.gov.uk/bank-holidays.json") as response:
    data = json.load(response)

for event in data["england-and-wales"]["events"]:
    if event["date"].startswith("2027"):
        print(event["date"], event["title"])
