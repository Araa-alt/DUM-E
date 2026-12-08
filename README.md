# DUM-E 🤖
### Your Context-Aware AI Companion

DUM-E is a terminal-based AI chatbot built with Python and Google's Gemini API. It maintains conversation context during an active session using in-memory conversation history and manages memory with a FIFO (First In, First Out) strategy.

Inspired by Tony Stark's workshop robot, DUM-E is designed to be a friendly, conversational AI companion.

## ✨ Features

- **Gemini API Integration:** Generates AI responses using Google's official `google-genai` Python SDK.
- **Conversation Memory:** Maintains conversation history throughout an active session.
- **FIFO Memory Management:** Removes older conversation exchanges when the memory limit is reached.
- **Retry Mechanism:** Automatically retries requests after temporary API errors.
- **Error Handling:** Handles API failures and unexpected errors gracefully.
- **Environment Variables:** Loads API credentials from a local `.env` file.
- **Automated Testing:** Includes unit tests for retry logic using Python's `unittest` framework.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini API | AI response generation |
| google-genai | Official Gemini Python SDK |
| python-dotenv | Environment variable management |
| unittest | Automated testing |
| Git & GitHub | Version control and project hosting |

## 📁 Project Structure

```text
DUM-E/
├── tests/
│   ├── check_gemini_connection.py
│   └── test_retry.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

**Note:** `.env` and `.venv/` are created locally and are intentionally excluded from GitHub.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Araa-alt/DUM-E.git
cd DUM-E
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a file named `.env` in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace the placeholder with your own Gemini API key.

**Security:** Never upload your `.env` file or expose your API key publicly.

### 5. Run DUM-E

```bash
python main.py
```

Follow the terminal prompts to start chatting. Type `exit` to end the session.

## 🧠 How Conversation Memory Works

DUM-E stores conversation messages in a Python list while the program is running.

Both user messages and model responses are appended to the conversation history. This history is passed to Gemini with subsequent requests, allowing the chatbot to use earlier messages as context.

The project uses a FIFO memory-management strategy:

- Conversation history has a maximum of six messages.
- When the limit is reached, the oldest two messages are removed.
- This preserves the three most recent user-model exchanges.

**Important:** Conversation memory is temporary. It is stored in RAM and is cleared when the application shuts down.

## 🔁 Retry Mechanism

DUM-E includes a retry mechanism for temporary API failures.

- Maximum attempts: 3
- Retryable HTTP status codes: 429, 500, 502, 503, 504
- Retry delays: 2 seconds and 4 seconds

Non-retryable errors are handled without unnecessary retries.

## 🧪 Testing

Run the automated unit tests:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

The retry tests cover:

1. Successful response after retrying temporary failures.
2. Immediate handling of non-retryable errors.
3. Failure after all retry attempts are exhausted.

The tests use mocked API responses and mocked waiting periods, so they do not require live Gemini API requests.

### Manual API Connection Test

To check the Gemini API connection separately:

```bash
python tests/check_gemini_connection.py
```

This test makes a real API request and requires a valid API key.

## 🔮 Future Improvements

- Persistent conversation memory using a database.
- Web-based chatbot interface.
- Improved memory management and configurable context limits.
- Conversation export and session management.

## 👩‍💻 Author

**Keerthisai Akkala**

B.Tech Computer Science and Engineering

GitHub: [Araa-alt](https://github.com/Araa-alt)

---

*Built as part of the DecodeLabs AI/ML Internship Project 1: Custom AI Chatbot with Memory.*