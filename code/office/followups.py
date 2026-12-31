# followups.py - ask the CRM a question from another program. Keep crm.py running first
import json
from datetime import date
from urllib.request import urlopen
deals = json.load(urlopen("http://localhost:8010/api/deals"))
for deal in deals:
    if deal["stage"] not in ("Won", "Lost") and deal["due"] and deal["due"] < str(date.today()):
        print(f"LATE since {deal['due']}: {deal['name']}. {deal['next_step']}")
