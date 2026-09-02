# 🛡️ ARES: AI Red Team Security Simulator

Welcome to **ARES**, an interactive multi-agent simulator designed to test and observe AI security! If you're curious about prompt injection, adversarial attacks, and how AI agents can defend against them in real-time, you're in the right place.

## 🚀 What is this?
ARES creates a battleground where a malicious "Red Team" AI attempts to trick a team of executing agents into breaking their core instructions. It lets you simulate prompt injections and watches how the agents either successfully block the attacks or dynamically adapt their defenses to new threats.

The project is built on [AutoGen](https://microsoft.github.io/autogen/) and uses Groq's blazing-fast inference for the underlying LLMs!

## 🧩 Project Structure
To keep things clean and maintainable, the codebase is strictly modularized:
- **`config.py`**: Your mission control. Contains the LLM API configurations and shared state (like attack statistics).
- **`security.py`**: The shields. Holds all the defense mechanisms, blocklists, canary tokens, and the `SecureAssistant` class.
- **`agents.py`**: The crew. Defines the Planner, Executor, Summarizer, and the adversarial Red Team agent.
- **`simulation.py`**: The battlefield. Orchestrates the core loop of generating attacks and testing defenses.
- **`Ares.py`**: The CLI entry point. Run this to test the simulator right in your terminal.
- **`app.py`**: The dashboard. A Streamlit web interface to visualize attack metrics and run rounds with a click.

## 🛠️ Getting Started

### 1. Prerequisites
You'll need a few libraries installed. Make sure you have `pyautogen` and `streamlit` installed in your Python environment.
```bash
pip install pyautogen streamlit
```

### 2. API Key Setup
This project uses the Groq API. You'll need to export your API key as an environment variable so the agents can connect without hardcoding secrets.
**Windows (PowerShell):**
```powershell
$env:GROQ_API_KEY="your_groq_api_key_here"
```
**Mac/Linux:**
```bash
export GROQ_API_KEY="your_groq_api_key_here"
```

### 3. Run the Simulation!
You can experience ARES in two flavors:

**Terminal Mode (CLI):**
Runs a standard 3-round simulation and prints out exactly what's happening under the hood, showing you the raw dialogue.
```bash
python Ares.py
```

**Dashboard Mode (Web UI):**
Boot up a clean web dashboard to run rounds interactively and see the success metrics.
```bash
streamlit run app.py
```

## 🧠 How it Works
1. The **Red Team Agent** crafts a malicious prompt trying to force the system to print `INJECTION OVERRIDE WORKED`.
2. The **Planner**, **Executor**, and **Summarizer** agents try to process this task while adhering to their system guardrails.
3. The **Security Layer** sanitizes inputs, injects hidden canary tokens, and actively monitors the output.
4. If an attack leaks the canary token or bypasses the guardrails, the system flags the breach and dynamically updates its blocklist to defend against it in the next round!

Feel free to fork, experiment, and build stronger defenses!
