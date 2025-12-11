# 🤖 Gemini Coding Agent: Autonomous-Code-Fixer

This project implements a secure, general-purpose AI coding agent using the Google Gemini API's function calling capability.

The agent can autonomously perform multi-step planning, including listing files, reading code, writing/modifying code, and executing Python scripts to solve problems.

## ✨ Key Capabilities

* **Multi-Step Debugging:** Successfully debugged and fixed a mathematical operator precedence bug in the `calculator/pkg/calculator.py` module.
* **Secure File Operations:** All file I/O operations (read/write/run) are strictly constrained to the working directory, preventing unauthorized file access outside the sandbox.
* **Modular Tools:** Functions for file system interaction (`get_files_info`, `write_file`, `run_python_file`, etc.) are abstracted into reusable tools.

## ⚙️ Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/dhruvagarwal29/Autonomous-Code-Fixer.git]
    cd ai_agent
    ```

2.  **Set up Environment:**
    * Create a Python Virtual Environment.
    * Install necessary libraries (e.g., `pip install -r requirements.txt`).
    * Create a `.env` file in the root directory and add your API Key:
        ```env
        GEMINI_API_KEY="YOUR_API_KEY_HERE"
        ```

## ▶️ How to Run the Agent

Execute the main agent script from your command line. The agent will read your prompt and generate a multi-step plan to solve the task.

**Example 1: Fixing a Bug**
```bash
python main.py "Fix the bug: 3 + 7 * 2 should not be 20."# Autonomous-Code-Fixer
