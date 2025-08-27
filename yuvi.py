import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://remoteok.com/"
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

jobs = []
for job in soup.find_all("tr", class_="job"):
    title = job.find("h2")
    company = job.find("h3")
    link = job.get("data-href")

    if title and company:
        jobs.append({
            "title": title.text.strip(),
            "company": company.text.strip(),
            "link": f"https://remoteok.com{link}"
        })

df = pd.DataFrame(jobs)
df.to_csv("jobs.csv", index=False)
print("Jobs scraped and saved to jobs.csv")
