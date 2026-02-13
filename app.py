from parser import extract_matches
from sheets import write_rows
import sys
import json

image = sys.argv[1]

raw = extract_matches(image)
data = json.loads(raw)

print("Uploading to Google Sheets...")
write_rows(data)

print("Done! Added rows:", len(data))
