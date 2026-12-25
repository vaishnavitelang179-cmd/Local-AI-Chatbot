# Local AI Chatbot

A conversational AI application built with Python, Streamlit, Ollama, and Meta's Llama 3.2 (3B) language model. Chat through a browser-based interface or use the terminal version as a Python tutor.

The model runs locally through Ollama, so the application does not require a paid cloud API or API key.

## Features

- Interactive Streamlit chat interface with animated loading dots.
- Multi-turn conversations with in-memory chat history.
- Command-line Python tutor that provides simple explanations and practical examples.
- Local Llama 3.2 inference through Ollama's REST API.
- Error messages for unavailable Ollama servers, missing models, timeouts, and invalid responses.

## Tech stack

| Technology | Purpose |
| --- | --- |
| Python | Application logic |
| Streamlit | Web interface and session state |
| Ollama | Local model runtime and REST API |
| Llama 3.2 (3B) | Generating assistant responses |
| Requests | HTTP communication with Ollama |
| Threading | Background web requests and loading animation |

## Project structure

```text
Local-AI-Chatbot/
├── streamlit_app.py  # Main web application
├── cli_app.py        # Terminal-based Python tutor
├── ollama_client.py  # Shared Ollama API client
├── requirements.txt  # Python dependencies
├── .gitignore        # Files excluded from Git
└── README.md         # Project documentation
```

## Getting started

### 1. Prerequisites

- Python 3.10 or newer (3.11 or 3.12 recommended).
- [Ollama](https://ollama.com/download) installed on your computer.
- Enough free disk space and memory to run the 3B model.
- Git, if you want to clone or publish the project.

Open a terminal in the extracted project folder.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it using the command for your operating system.

**Windows (PowerShell)**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

If your system uses `python3` instead of `python`, substitute it in these commands. On Windows, you may also use `py -m venv .venv`.

### 3. Install Python dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start Ollama and download Llama 3.2

Open Ollama. If its server is not running, open a separate terminal and run:

```bash
ollama serve
```

Keep the server running. In your project terminal, download the model and check that it is installed:

```bash
ollama pull llama3.2:3b
ollama list
```

The first download requires internet access. Subsequent local chats can run without an internet connection once dependencies and the model are installed.

### 5. Run the application

**Web interface (recommended)**

```bash
python -m streamlit run streamlit_app.py
```

Open the local URL shown in your terminal (usually http://localhost:8501).

**Terminal interface**

```bash
python cli_app.py
```

Try asking: `Explain Python lists with an example.` Type `exit` when you are done.

## How it works

```mermaid
flowchart LR
    A[User] --> B[Streamlit web UI or CLI]
    B --> C[Shared Python API client]
    C --> D[Local Ollama server]
    D --> E[Llama 3.2 3B]
    E --> D
    D --> C
    C --> B
```

Both interfaces send conversation history to `http://localhost:11434/api/chat` using the model `llama3.2:3b`. The web interface keeps the history in Streamlit session state and uses a background thread to display loading dots while waiting. The terminal interface includes a Python tutor system prompt.

## Troubleshooting

| Problem | Solution |
| --- | --- |
| Cannot connect to Ollama | Open Ollama or run `ollama serve` if the server is not already running. |
| Model not found | Run `ollama pull llama3.2:3b` and check with `ollama list`. |
| Streamlit or Requests not found | Activate the virtual environment and run `python -m pip install -r requirements.txt`. |
| Responses are slow or time out | Allow time for the model to load. Close other memory-intensive applications if necessary and try again. |
| Port 11434 is already in use | Ollama may already be running. Check `ollama list` before starting another server. |

## Limitations

- Chat history is stored in memory, not a database. The CLI history resets when the program exits; the web history resets when its Streamlit session is lost.
- Replies are displayed after generation completes, rather than streamed token by token.
- Inference speed depends on your computer's hardware.
- AI responses may contain mistakes.
- GitHub hosts the source code, not the running chatbot. A remotely hosted Streamlit app would need access to an Ollama server on that host; its `localhost` cannot reach Ollama on your laptop.

## Resources

- [Ollama quickstart](https://docs.ollama.com/quickstart)
- [Llama 3.2 model](https://ollama.com/library/llama3.2)
- [Streamlit chat documentation](https://docs.streamlit.io/develop/api-reference/chat)
