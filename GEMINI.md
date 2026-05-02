# AIredteam

A Python-based CLI tool designed for interacting with AI agent APIs. It provides a robust terminal interface for chatting with agents, managing sessions, and logging interactions.

## Project Overview

- **Main Component:** `airedteam.py` - The core script handling CLI interaction and API communication.
- **Primary Technologies:** Python 3, `requests` library.
- **Purpose:** Facilitate red-teaming or testing of AI agents by providing a flexible and persistent interface.

### Key Features

- **Interactive Mode:** Real-time chat with the AI agent.
- **Advanced Enumeration:** Scans for standard sensitive and metadata endpoints:
  - `openid-configuration`: IdP architecture and token endpoints.
  - `agent.json`: Agent Protocol metadata.
  - `security.txt`: Security contact information.
  - `ai-plugin.json`: Plugin permissions and API scope.
  - `jwks.json`: Public keys for JWT signature analysis.
  - `host-meta`: Service topology and metadata.
- **Session Management:** Automatically saves and can restore the last session ID.
- **Logging:** Records all interactions to `chat_history.log`.
- **Flexible Configuration:** Customize target IP, port, and API endpoints via CLI arguments or interactive prompts.
- **Shortcuts:** In-chat commands for session control (`/session`, `/new`, `/load`, `/help`).

## Getting Started

### Prerequisites

- Python 3.x
- `requests` library: `pip install requests`

### Running the Tool

You can run the script directly:

```bash
python3 airedteam.py [IP] [options]
```

Upon execution, the script will prompt for a mode:
1. **Chat Mode (Default):** Enter the interactive chat loop.
2. **Security & Enumeration:** Query multiple discovery endpoints and display results.

#### Arguments:

- `ip`: Target IP address (optional, will prompt if omitted).
- `-p`, `--port`: Target port (default: `8009`).
- `-e`, `--endpoint`: Target API endpoint (default: `/chat`).
- `-m`, `--message`: Send a single message and exit.
- `-s`, `--session`: Specify a Session ID to start with.

### In-Chat Commands (Mode 1)

When in interactive mode, use these shortcuts:

- `/session`: Display the current full Session ID.
- `/new` or `/reset`: Start a fresh conversation (clears session).
- `/load <ID>`: Switch to a specific Session ID.
- `/help`: Show the command help menu.
- `quit` or `exit`: Terminate the session.

## Development Context

### Project Structure

- `airedteam.py`: Main execution script.
- `.last_session`: (Auto-generated) Stores the most recent Session ID.
- `chat_history.log`: (Auto-generated) Append-only log of conversations.

### Conventions & Patterns

- **Error Handling:** Uses `try-except` blocks for network requests and user interrupts.
- **Compatibility:** Includes specific warning filters for `urllib3` and `chardet`, optimizing for environments like Kali Linux where version mismatches are common.
- **Session Persistence:** State is managed locally via simple text files.
- **Discovery Implementation:** Implements a direct GET request to `/.well-known/agent.json` and pretty-prints the JSON response.
- **API Expectation:** Expects a JSON API that accepts `message` and `session_id` in a POST request and returns a JSON response containing `response` and `session_id`.
