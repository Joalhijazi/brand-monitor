import json, subprocess
from bs4 import BeautifulSoup
import requests

REAL_DOMAIN = "freegift.ink"
BRAND_KEYWORD = "عون المرنة"  # adjust if needed

def find_domains():
    result = subprocess.check_output(
        ["dnstwist", REAL_DOMAIN, "--format", "json"]
    )
    return json.loads(result)

def scan_domain(domain):
    try:
        r = requests.get("http://" + domain, timeout=8)
        if BRAND_KEYWORD.lower() in r.text.lower():
            return True
    except:
        pass
    return False

def run():
    domains = find_domains()
    matches = []
    for d in domains:
        dom = d.get("domain")
        if scan_domain(dom):
            matches.append(dom)
    if matches:
        print("Possible fakes:", matches)

if __name__ == "__main__":
    run()
