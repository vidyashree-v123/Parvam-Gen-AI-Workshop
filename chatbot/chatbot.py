import argparse
import json
import os
import sys

try:
    import requests
except ImportError:
    requests = None

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-1.5-chat"
ENDPOINT = f"https://gemini.googleapis.com/v1/models/{MODEL}:generate"


def build_payload(question: str) -> dict:
    return {
        "prompt": {
            "messages": [
                {
                    "author": "user",
                    "content": [{"type": "text", "text": question}],
                }
            ]
        },
        "temperature": 0.2,
        "max_output_tokens": 512,
    }


def parse_response_body(body: dict) -> str:
    if not body:
        return "No response received from Gemini."

    candidates = body.get("candidates") or []
    if not candidates:
        return body.get("error", {}).get("message", "No text candidate found in Gemini response.")

    first_candidate = candidates[0]
    contents = first_candidate.get("content") or []
    text_parts = [item.get("text", "") for item in contents if item.get("type") == "text"]
    return "\n".join(text_parts).strip() or "No text found in Gemini response."


def call_gemini(question: str) -> str:
    if not API_KEY:
        return "Error: Gemini API key is not set. Set GEMINI_API_KEY or update the script with your API key."

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    payload = build_payload(question)

    if requests:
        response = requests.post(ENDPOINT, json=payload, headers=headers, timeout=30)
        try:
            response.raise_for_status()
        except Exception as exc:
            return f"Request failed: {exc}\nResponse content: {response.text}"
        return parse_response_body(response.json())

    data = json.dumps(payload).encode("utf-8")
    req = None
    try:
        from urllib import request as urllib_request
        req = urllib_request.Request(ENDPOINT, data=data, headers=headers)
        with urllib_request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8")
            body = json.loads(raw)
            return parse_response_body(body)
    except Exception as exc:
        return f"Request failed: {exc}"


def interactive_loop() -> None:
    print("Gemini CLI Chatbot")
    print("Type a question and press enter. Type 'exit' or 'quit' to close.")
    print()

    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            return

        if not question:
            continue
        if question.lower() in {"exit", "quit", "bye"}:
            print("Goodbye.")
            return

        answer = call_gemini(question)
        print("Gemini:")
        print(answer)
        print()


def main() -> int:
    parser = argparse.ArgumentParser(description="Gemini CLI chatbot")
    parser.add_argument("--ask", "-q", help="Ask a single question and exit")
    parser.add_argument("--key", help="Set Gemini API key for this run")
    args = parser.parse_args()

    global API_KEY
    if args.key:
        API_KEY = args.key

    if args.ask:
        response = call_gemini(args.ask)
        print(response)
        return 0

    interactive_loop()
    return 0


if __name__ == "__main__":
    sys.exit(main())
