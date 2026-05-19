"""Smoke tests: imports always; API chat if ANTHROPIC_API_KEY is set."""

import os
import sys

from dotenv import load_dotenv

load_dotenv(encoding="utf-8-sig", override=True)


def test_import() -> None:
    from agent import build_agent, get_doc_files

    assert isinstance(get_doc_files(), list)
    print("OK: import")


def test_build() -> None:
    from agent import build_agent

    bot = build_agent()
    print(f"OK: build_agent ({bot.name})")


def test_chat() -> None:
    from agent import build_agent

    bot = build_agent()
    messages = [{"role": "user", "content": "Reply with exactly one word: pong"}]
    content = ""
    for response in bot.run(messages=messages):
        content = response[-1]["content"]
    if "pong" not in content.lower():
        raise AssertionError(f"Unexpected reply: {content!r}")
    print(f"OK: chat ({content.strip()[:80]})")


if __name__ == "__main__":
    test_import()
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("SKIP: set ANTHROPIC_API_KEY in .env to run build/chat tests")
        sys.exit(0)
    test_build()
    test_chat()
