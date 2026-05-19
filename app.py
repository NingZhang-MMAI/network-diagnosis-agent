"""Hugging Face Space entry point."""

import os

from qwen_agent.gui import WebUI

from agent import _chatbot_config, build_agent


def main() -> None:
    bot = build_agent()
    WebUI(bot, chatbot_config=_chatbot_config()).run(
        server_name="0.0.0.0",
        server_port=int(os.getenv("PORT", "7860")),
        concurrency_limit=int(os.getenv("GRADIO_CONCURRENCY_LIMIT", "10")),
    )


if __name__ == "__main__":
    main()
