import pandas as pd

df = pd.read_csv("indian_culture_dataset.csv")

sentences = []

for content in df["content"]:
    parts = content.split(".")
    for p in parts:
        p = p.strip()
        if len(p) > 30:
            sentences.append(p)

new_df = pd.DataFrame({"text": sentences})

new_df.to_csv("culture_sentences.csv", index=False)

print("Sentence dataset created!")