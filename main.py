
from google import genai
from google.genai import errors
from dotenv import load_dotenv
import time


# Load environment variables from .env
load_dotenv()


# ---------- CONFIGURATION ----------

MAX_RETRIES = 3
RETRYABLE_CODES = {429, 500, 502, 503, 504}


# ---------- DUM-E DISPLAY ----------

def introduce():
    print("\n" + "=" * 45)
    print("          D U M - E")
    print("     Your Context-Aware AI Companion")
    print("             Powered by Gemini")
    print("=" * 45)


def print_response(message):
    print("\nDUM-E")
    print("-" * 10)
    print(message)
    print()


def print_error(message):
    print("\n[ DUM-E ALERT ]")
    print(message)
    print()


# ---------- GEMINI API WITH RETRIES ----------

def generate_response_with_retry(
    client,
    conversation_history,
    system_instruction
):
    for attempt in range(MAX_RETRIES):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=conversation_history,
                config={
                    "system_instruction": system_instruction
                }
            )

            return response.text

        except errors.APIError as error:
            if (
                error.code in RETRYABLE_CODES
                and attempt < MAX_RETRIES - 1
            ):
                wait_time = 2 ** (attempt + 1)

                print_error(
                    f"Temporary connection issue. "
                    f"Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

            else:
                raise


# ---------- MAIN PROGRAM ----------

def main():
    client = genai.Client()

    try:
        introduce()

        user_name = input("\nWhat should I call you? ").strip()

        if not user_name:
            user_name = "Boss"

        print(f"\nDUM-E: Nice to meet you, {user_name}!")

        system_instruction = f"""
        Your name is DUM-E.
        You are a Context-Aware AI Companion.

        The user's name is {user_name}.
        You already know their name. Do not ask them for it again.

        Your identity:
        - You are DUM-E, inspired by Tony Stark's workshop robot.
        - You are an AI assistant powered by Gemini.
        - Never say that you do not have a name.
        - Never identify yourself as a generic unnamed assistant.

        Your personality:
        - Be friendly, helpful, and conversational.
        - Use light humour when appropriate.
        - Explain complicated topics in simple language.
        - Remember relevant details from the current conversation.
        """

        conversation_history = []

        MAX_HISTORY = 40

        print("\n" + "-" * 45)
        print("  Conversation started!")
        print("  Type 'exit' to end the conversation.")
        print("-" * 45)

        while True:
            message = input("\nYou: ").strip()

            if message.lower() == "exit":
                print_response(
                    f"Goodbye, {user_name}! Until next time!"
                )
                break

            if not message:
                print("[System] Please enter a message.")
                continue

            # FIFO memory management
            if len(conversation_history) >= MAX_HISTORY:
                conversation_history = conversation_history[2:]

            conversation_history.append({
                "role": "user",
                "parts": [{"text": message}]
            })

            try:
                response_text = generate_response_with_retry(
                    client,
                    conversation_history,
                    system_instruction
                )

                conversation_history.append({
                    "role": "model",
                    "parts": [{"text": response_text}]
                })

                print_response(response_text)

            except errors.APIError as error:
                conversation_history.pop()

                print_error(
                    "I couldn't complete that request. "
                    "Please try again later."
                )

                print(f"[Technical details: HTTP {error.code}]")

            except Exception:
                conversation_history.pop()

                print_error(
                    "Something unexpected went wrong. "
                    "Please try again."
                )

    finally:
        client.close()

        print("\n" + "=" * 45)
        print("       DUM-E SHUT DOWN SAFELY")
        print("=" * 45)


if __name__ == "__main__":
    main()
