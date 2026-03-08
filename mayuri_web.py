from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY")

print("🌸 Mayuri AI – Cultural Assistant")

while True:

    question = input("You: ")

    if question == "exit":
        break

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"You are Mayuri, an expert on Indian classical dance, music and art."},
            {"role":"user","content":question}
        ]
    )

    print("\nMayuri:", response.choices[0].message.content,"\n")