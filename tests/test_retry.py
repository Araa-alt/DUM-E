
import time

MAX_RETRIES = 3
RETRYABLE_CODES = {429, 500, 502, 503, 504}

# Simulate two failures followed by success
simulated_responses = [503, 503, 200]


def fake_api_call():
    status = simulated_responses.pop(0)

    if status != 200:
        raise Exception(f"HTTP {status}")

    return "DUM-E response received!"


for attempt in range(MAX_RETRIES):
    try:
        print(f"Attempt {attempt + 1}...")

        result = fake_api_call()

        print(result)
        break

    except Exception as error:
        code = int(str(error).split()[-1])

        if code in RETRYABLE_CODES and attempt < MAX_RETRIES - 1:
            wait_time = 2 ** (attempt + 1)
            print(f"Temporary error {code}. Retrying in {wait_time} seconds...")
            time.sleep(wait_time)
        else:
            print("Request failed after retries.")
            break
