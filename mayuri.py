import wikipedia
import re

print("🌸 Mayuri AI – Indian Culture Assistant 🌸")
print("Ask about Indian dance, music, art")
print("Type 'exit' to stop\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        break

    try:

        results = wikipedia.search(question)

        if not results:
            print("Mayuri: I couldn't find information.\n")
            continue

        topic = results[0]

        summary = wikipedia.summary(topic, sentences=3)

        summary = re.sub(r"\[\d+\]", "", summary)

        print("\nMayuri:", summary, "\n")

    except:
        print("Mayuri: Sorry, I couldn't retrieve information.\n")