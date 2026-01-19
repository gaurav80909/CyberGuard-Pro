import requests
from config import VT_API_KEY

VT_URL = "https://www.virustotal.com/api/v3/files/{}"

def check_hash_virustotal(file_hash):
    headers = {
        "x-apikey": VT_API_KEY
    }
    response = requests.get(VT_URL.format(file_hash), headers=headers)

    if response.status_code == 200:
        result = response.json()
        stats = result["data"]["attributes"]["last_analysis_stats"]
        malicious = stats["malicious"]
        return malicious > 0   # True if malware found
    else:
        return False
