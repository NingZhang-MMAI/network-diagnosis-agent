"""Network diagnosis agent powered by Claude via qwen-agent."""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from qwen_agent.agents import Assistant
from qwen_agent.gui import WebUI

# utf-8-sig strips BOM; override=True so .env wins over a stale shell variable
load_dotenv(encoding="utf-8-sig", override=True)

DOCS_DIR = Path(__file__).resolve().parent / "docs"


def get_doc_files() -> list[str]:
    if not DOCS_DIR.exists():
        return []
    return [str(p) for p in DOCS_DIR.iterdir() if p.is_file()]


def get_function_list() -> list[str]:
    """Tools to enable. Default is none (no Docker required).

    Set AGENT_TOOLS=code_interpreter to enable code execution (requires Docker).
    """
    tools = os.getenv("AGENT_TOOLS", "").strip()
    if not tools:
        return []
    return [name.strip() for name in tools.split(",") if name.strip()]


def build_agent() -> Assistant:
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError(
            "ANTHROPIC_API_KEY is not set. Copy .env.example to .env and add your key."
        )

    llm_cfg = {
        "model": os.getenv("CLAUDE_MODEL", "claude-sonnet-4-6"),
        "model_server": "https://api.anthropic.com/v1/",
        "api_key": api_key,
        "generate_cfg": {"top_p": 0.8},
    }

    return Assistant(
        llm=llm_cfg,
        name="Network Diagnosis Agent",
        description="Diagnose network issues using Claude and optional reference docs.",
        system_message=(
            "You are a network diagnosis assistant. Help users troubleshoot "
            "connectivity, DNS, routing, latency, and firewall issues. "
            "Be clear, structured, and suggest concrete diagnostic steps."
        ),
        function_list=get_function_list(),
        files=get_doc_files(),
    )


def run_tui(bot: Assistant) -> None:
    messages = []
    while True:
        try:
            query = input("\nYou: ").strip()
            if not query:
                continue
            messages.append({"role": "user", "content": query})
            for response in bot.run(messages=messages):
                print(response[-1]["content"], end="", flush=True)
            print()
            messages.extend(response)
        except (KeyboardInterrupt, EOFError):
            print("\nBye.")
            break


def run_gui(bot: Assistant) -> None:
    server_name = os.getenv("GRADIO_SERVER_NAME", "127.0.0.1")
    base_port = int(os.getenv("GRADIO_SERVER_PORT", "7860"))
    share = os.getenv("GRADIO_SHARE", "").lower() in ("1", "true", "yes")
    ui = WebUI(bot, chatbot_config=_chatbot_config())

    for port in range(base_port, base_port + 10):
        try:
            print(f"\nStarting UI at http://{server_name}:{port}\n")
            ui.run(server_name=server_name, server_port=port, share=share)
            return
        except OSError as exc:
            if "Cannot find empty port" not in str(exc):
                raise
            if port == base_port + 9:
                raise
            print(f"Port {port} is in use, trying {port + 1}...", file=sys.stderr)


def _chatbot_config() -> dict:
    return {
        "input.placeholder": "Describe your network issue…",
        "prompt.suggestions": [
            {"text": "My Wi-Fi connects but websites won't load."},
            {"text": "How do I trace where packet loss is happening?"},
            {"text": "DNS resolves slowly on my home network."},
        ],
    }


if __name__ == "__main__":
    try:
        agent = build_agent()
    except RuntimeError as exc:
        print(f"\nStartup failed: {exc}\n", file=sys.stderr)
        sys.exit(1)

    mode = os.getenv("MODE", "gui").lower()
    if mode == "tui":
        run_tui(agent)
    else:
        host = os.getenv("GRADIO_SERVER_NAME", "127.0.0.1")
        port = os.getenv("GRADIO_SERVER_PORT", "7860")
        print(f"\nStarting UI at http://{host}:{port}\n")
        run_gui(agent)
