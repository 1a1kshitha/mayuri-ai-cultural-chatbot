import requests
from bs4 import BeautifulSoup
import pandas as pd
import re

topics = [
    "Bharatanatyam",
    "Kathak",
    "Kuchipudi",
    "Odissi",
    "Kathakali",
    "Mohiniyattam",
    "Carnatic_music",
    "Hindustani_classical_music",
    "Kalamkari",
    "Chikankari",
    "Madhubani_painting",
    "Warli_painting"
]

headers = {
    "User-Agent": "Mozilla/5.0"
}

data = []

for topic in topics:

    url = f"https://en.wikipedia.org/wiki/{topic}"

    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")

    paragraphs = soup.find_all("p")

    text = ""

    # collect first 5 meaningful paragraphs
    count = 0

    for p in paragraphs:

        paragraph = p.text.strip()

        if len(paragraph) > 50:

            paragraph = re.sub(r'\[\d+\]', '', paragraph)  # remove citation numbers

            text += paragraph + " "

            count += 1

        if count == 5:
            break

    data.append({
        "topic": topic.replace("_", " "),
        "content": text
    })

df = pd.DataFrame(data)

df.to_csv("indian_culture_dataset.csv", index=False)

print("Dataset collected successfully!")