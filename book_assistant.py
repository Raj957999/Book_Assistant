import time
import httpx2
from google import genai
from google.genai import errors, types


def find_matching_sentences(book_text, keyword):
    keyword = keyword.strip().lower()
    matches = []

    for sentence in book_text.split("."):
        sentence = sentence.strip()

        if keyword and keyword in sentence.lower():
            matches.append(sentence)

    return matches


def ask_gemini(book_text, question):
    instruction = (
        "Answer only using the book text. "
        "If the answer is not in the text, say you cannot find it."
    )

    prompt = f"""Instruction: {instruction}

Book text:
{book_text}

Question: {question}"""

    client = genai.Client(
        http_options=types.HttpOptions(timeout=30_000)
    )

    start_time = time.perf_counter()
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            thinking_config=types.ThinkingConfig(thinking_level="low")
        ),
    )

    elapsed_seconds = time.perf_counter() - start_time
    return response.text, elapsed_seconds


def main():
    with open("book.txt", "r", encoding="utf-8") as file:
        book_text = file.read().strip()

    question = input("Ask about the book: ").strip()

    try:
        answer, elapsed_seconds = ask_gemini(book_text, question)

        print(f"Gemini response time: {elapsed_seconds:.2f} seconds")
        print("Gemini's answer:")
        print(answer)

    except (httpx2.TimeoutException, errors.APIError) as error:
        print("Gemini request failed:", error)

        keyword = input("Enter one keyword for local search: ").strip()
        matches = find_matching_sentences(book_text, keyword)

        if not keyword:
            print("No keyword entered.")
        elif matches:
            print("Matching text:")
            for sentence in matches:
                print("-", sentence + ".")
        else:
            print("That keyword was not found in the book.")


if __name__ == "__main__":
    main()