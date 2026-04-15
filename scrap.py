import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

headers = {
    "User-Agent": "Mozilla/5.0"
}

base_url = "https://www.cnnindonesia.com/"

res = requests.get(base_url, headers=headers)
soup = BeautifulSoup(res.text, "html.parser")

links = set()

for a in soup.find_all("a", href=True):
    href = a["href"]
    if "cnnindonesia.com" in href and "/20" in href:
        links.add(href)
links = list(links)[:10]

data = []

for link in links:
    try:
        print("Scraping:", link)
        
        res = requests.get(link, headers=headers)
        soup = BeautifulSoup(res.text, "html.parser")
        judul = soup.find("h1")
        judul = judul.text.strip() if judul else "Tidak ada judul"
        isi_paragraf = soup.find_all("p")
        isi = " ".join([p.text for p in isi_paragraf])
        
        data.append({
            "judul": judul,
            "link": link,
            "isi": isi
        })
        
        time.sleep(2) 

    except Exception as e:
        print("Error:", e)

df = pd.DataFrame(data)
df.to_csv("cnn_indonesia.csv", index=False, encoding="utf-8")

print("Data berhasil disimpan ke cnn_indonesia.csv")