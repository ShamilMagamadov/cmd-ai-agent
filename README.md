# Example of CMD AI Agent with Ollama and Python

This project is a simple example of how to build a local AI‑powered CMD agent for Windows using **Ollama** with LLM (Mixtral).  

---

## 📦 Requirements

- Python 3.10+
- Ollama installed: https://ollama.com
- Mixtral model pulled locally:

```bash
ollama pull mixtral
```

- Python dependencies:

```bash
pip install ollama
```

---

## ▶️ Running the Agent
1. Open a terminal in the project folder
2. Run:

```bash
python main.py
```

---

## 📝 Example Usage

```
🤖 Hello, I am your CMD Agent.
> Enter a task: create a folder called test inside my home directory

🤖 Generating command...

mkdir "%USERPROFILE%\test"

🤖 Do you want me to execute this command? [Y/n]: y

🤖 Command executed successfully with no output.
```

---

## ⚠️ Safety Notes

- The agent is restricted to safe CMD commands.
- Dangerous commands (delete, powershell, admin operations) are blocked by prompt rules.
- Always review the suggested command before executing it.

---

## 📚 Purpose

This project is meant as a learning example for:

- Building simple AI agents  
- Using LLMs to generate system commands
- Understanding tool‑based agent architecture  

Feel free to extend it with:
- More tools  
- Memory  
- Logging  
- Multi‑step planning  
- File operations  
- Autonomous workflows  

Enjoy experimenting! 🚀
