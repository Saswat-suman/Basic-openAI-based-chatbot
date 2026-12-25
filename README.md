# Basic-openAI-based-chatbot
# 🤖 Basic OpenAI-Based Chatbot


A simple interactive AI chatbot built using Python and the OpenAI Python SDK, with OpenRouter as the API provider.

This project was developed as a beginner-friendly introduction to working with AI APIs in Python.

## ✨ Features

- Interactive command-line chatbot
- Maintains conversation history
- Customizable system prompt
- Supports commands:
  - `help` — Display available commands
  - `clear` — Clear conversation history
  - `exit` — Exit the chatbot
- API error handling
- Configurable response token limit
- Conversation history management

## 🛠️ Technologies Used

- Python
- OpenAI Python SDK
- OpenRouter API
- python-dotenv

## 📁 Project Structure

```text
Basic-openAI-based-chatbot/
│
├── main.py
├── .env
├── .gitignore
└── README.md
```

> Note: `.env` is excluded from Git for security reasons.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Saswat-suman/Basic-openAI-based-chatbot.git
cd Basic-openAI-based-chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install openai python-dotenv
```

### 5. Configure your API key

Create a `.env` file in the project directory:

```env
OPENROUTER_API_KEY=your_api_key_here
```

Get your API key from [OpenRouter](https://openrouter.ai/).

### 6. Run the chatbot

```bash
python main.py
```

## 💬 Available Commands

| Command | Description |
|---|---|
| `help` | Display available commands |
| `clear` | Clear conversation history |
| `exit` | Exit the chatbot |

## 🔐 Security

Never upload your `.env` file or API keys to GitHub.

## 📚 Learning Outcomes

Through this project, I learned:

- API integration using Python
- Working with environment variables
- Using the OpenAI Python SDK
- Managing conversation history
- Handling API errors and exceptions
- Building interactive command-line applications

## 👨‍💻 Author

**Saswat Suman**

Built as a learning project while exploring Python and AI API development.
project url = https://roadmap.sh/projects/openai-api-python