import time
start_time=time.perf_counter
from google import genai
with open("book.txt", "r", encoding="utf-8") as file:
    book_text = file.read().strip()

instruction = (
    "Answer only using the book text. "
    "If the answer is not in the text, say you cannot find it."
)

question = input("Ask about the book: ").strip()

prompt = f"""Instruction: {instruction}

Book text:
{book_text}

Question: {question}"""

client = genai.Client()

start_time = time.perf_counter()

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=prompt,
)

elapsed_seconds = time.perf_counter() - start_time
print(f"Gemini response time: {elapsed_seconds:.2f} seconds")

print("Gemini's answer:")
print(response.text)