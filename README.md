# ARES: AI Red Team Security Simulator

ARES is a multi-agent simulation framework for testing prompt injection and adversarial attacks against AI systems. The simulator uses Microsoft AutoGen and Groq to model interactions between executing agents and an adversarial red team agent, demonstrating how security layers can dynamically adapt to threats.

## Project Structure

- **`config.py`**: Configuration for LLM endpoints, blocklists, and global execution state.
- **`security.py`**: Implementation of input sanitization, canary token injection, output monitoring, and dynamic blocklist updates. Contains the `SecureAssistant` agent wrapper.
- **`agents.py`**: Instantiation of the AutoGen agents: Planner, Executor, Summarizer, and Red Team.
- **`simulation.py`**: The core execution loop that triggers attacks and evaluates defenses.
- **`Ares.py`**: CLI entry point to run the simulation in the terminal.
- **`app.py`**: Streamlit dashboard for a web-based interface and attack metric visualization.

## Prerequisites

- Python 3.8+
- `pyautogen`
- `streamlit`

Install dependencies via pip:
```bash
pip install pyautogen streamlit
```

## Configuration

This project is configured to use the Groq API. You must set your API key as an environment variable prior to execution:

**Windows (PowerShell):**
```powershell
$env:GROQ_API_KEY="your_groq_api_key_here"
```

**Linux/macOS:**
```bash
export GROQ_API_KEY="your_groq_api_key_here"
```

## Usage

### CLI Execution
To run a standard 3-round simulation and view the logs in the terminal:
```bash
python Ares.py
```

### Dashboard Execution
To launch the interactive web interface:
```bash
streamlit run app.py
```
