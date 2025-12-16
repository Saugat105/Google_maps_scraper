from unidecode import unidecode
import re
import requests
import os
import pandas as pd

def to_english(text):
    if not text:
        return ""
    text = unidecode(text)
    text = re.sub(r'[^A-Za-z0-9 .,&-]', '', text)
    return text.strip()


def extract_emails_from_url(url):
    if not url:
        return ""

    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        html = requests.get(url, headers=headers, timeout=7).text
        emails = re.findall(
            r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", html
        )
        return ", ".join(set(emails))
    except:
        return ""
    



def save_csv(data, filename="google_maps_results.csv"):
    os.makedirs("output", exist_ok=True)
    df = pd.DataFrame(data)
    df.to_csv(f"output/{filename}", index=False, encoding="utf-8-sig")
    print(f"\n✅ CSV saved to output/{filename}")    