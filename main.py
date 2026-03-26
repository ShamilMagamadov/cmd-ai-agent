import subprocess
from ollama import Client


def confirm_default_yes(prompt: str) -> bool:
    answer = input(prompt + " [Y/n]: ").strip().lower()
    return answer in ("", "y", "yes")


def clean_command(cmd: str) -> str:
    if not cmd:
        return ""

    cleaned = (
        cmd.replace("```", "")
           .replace("makefile", "")
           .replace("bash", "")
           .replace("cmd", "")
           .strip()
    )
    return cleaned


def run_windows_cmd(command: str):
    completed = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True
    )

    if completed.stdout.strip():
        return completed.stdout.strip()
    if completed.stderr.strip():
        return completed.stderr.strip()

    return "Command executed successfully with no output."


def ask_llm(task: str):
    client = Client()
    prompt = f"""
    You are a Windows CMD agent. My task is: {task}

    Rules:
    - You must ONLY return one safe CMD command AND NOTHING ELSE.
    - No explanations or additional text.
    - No dangerous commands (no deleting, no powershell, no admin commands).
    - If the task involves creating a folder, use: mkdir "path"
    - The home directory is %USERPROFILE%

    Return ONLY the raw command, NO code blocks.
    """

    messages = [{'role': 'user', 'content': prompt}]

    command_raw: str = ""
    for part in client.chat('mixtral', messages=messages, stream=True):
        chunk = part.message.content
        command_raw += chunk
        print(chunk, end="", flush=True)

    return clean_command(command_raw)


def agent_loop():
    print("🤖 Hello, I am your Windows CMD Agent")

    while True:
        task = input("> Enter a task: ").strip()

        if task.lower() == "exit" or task == "":
            print("🤖 Goodbye!")
            break

        print("\n🤖 Generating command...\n")
        cmd = ask_llm(task)
        print(f"\n\n🤖 Suggested command:\n{cmd}")

        if confirm_default_yes("\n🤖 Do you want me to execute this command?"):
            output = run_windows_cmd(cmd)
            print(f"\n🤖 {output}\n")


if __name__ == "__main__":
    agent_loop()
