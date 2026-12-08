
# DUM-E 🤖
### Your Context-Aware AI Companion

DUM-E is a terminal-based AI chatbot built with Python and Google's Gemini API. Inspired by Tony Stark's workshop robot, DUM-E is designed to provide conversational, context-aware interactions while maintaining a short-term memory of the ongoing conversation.

## Features

- **AI-powered conversations:** Uses Google's Gemini API through the official Google Gen AI SDK.
- **Conversation memory:** Maintains an in-memory conversation history during an active session.
- **FIFO memory management:** Uses a sliding-window approach to remove older conversation exchanges and retain recent context.
- **Personalised interaction:** Asks for the user's name and incorporates it into conversations.
- **Error handling:** Handles API errors and retries temporary failures.
- **Exponential backoff:** Increases waiting time between retry attempts.
- **Input validation:** Handles empty messages.
- **Graceful shutdown:** Closes the API client when the application exits.

## Tech Stack

- Python
- Google Gemini API
- Google Gen AI SDK
- Python Lists
- VS Code


## Project Structure

DUM-E/
├── tests/
│   ├── test_gemini.py
│   └── test_retry.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore

.env                 # Create locally; not included in GitHub
.venv/               # Created locally



## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/Araa-alt/DUM-E.git
cd DUM-E
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure your Gemini API key

Create a file named `.env` in the root project directory.

Add the following line:

```text
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your own Gemini API key.

**Important:** Never upload your `.env` file or share your API key publicly.

DUM-E automatically loads environment variables using `python-dotenv`.

### 6. Run DUM-E

```bash
python main.py
```

Follow the terminal instructions to start chatting with DUM-E.


## Memory Management

DUM-E maintains conversation history using a Python list.

Each user message and corresponding model response is stored as a separate entry.

The current implementation uses a FIFO-based sliding window with a maximum history size of six messages. When the limit is reached, the oldest user-message and model-response pair is removed.

This allows DUM-E to retain recent conversational context while keeping the active history bounded.

**Note:** Conversation memory is session-based and is not permanently stored. It resets when the application closes.

## Error Handling

The application handles temporary API failures using retry logic. Retryable HTTP errors include 429, 500, 502, 503 and 504.

Exponential backoff increases the delay between retry attempts.

## Future Improvements

- Persistent conversation memory
- Database integration
- Web-based chatbot interface
- Improved memory management
- Automated testing

## Author

Developed as part of an AI/ML internship project at DecodeLabs.
