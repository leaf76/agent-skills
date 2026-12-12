#!/usr/bin/env python3
"""
md_log.py — Obsidian Markdown Session Logger for the Teach Skill.
Stdlib only. Mirrors interactive learning sessions to Obsidian vault with callouts.
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

VAULT_BASE = Path("/Users/cy76/AI-Memory/Knowledge/learning")


def ensure_note(topic: str) -> Path:
    VAULT_BASE.mkdir(parents=True, exist_ok=True)
    filename = f"{topic.strip()}.md"
    note_path = VAULT_BASE / filename
    if not note_path.exists():
        header = f"""---
title: {topic}
date: {datetime.now().strftime('%Y-%m-%d %H:%M')}
tags: [learning, interactive, dependency-graph]
status: in-progress
---

# {topic}

> [!info] 導讀
> 本筆記由 CY 透過交互式掌握學習迴圈（Probe → Plan → Teach）即時鏡像記錄。

"""
        note_path.write_text(header, encoding="utf-8")
    return note_path


def append_to_note(topic: str, content: str) -> None:
    note_path = ensure_note(topic)
    existing = note_path.read_text(encoding="utf-8")
    separator = "\n\n" if not existing.endswith("\n\n") else ""
    note_path.write_text(existing + separator + content.strip() + "\n", encoding="utf-8")


def format_callout(callout_type: str, title: str, lines: list[str]) -> str:
    out = [f"> [!{callout_type}] {title}"]
    for line in lines:
        if line.strip() == "":
            out.append(">")
        else:
            out.append(f"> {line}")
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description="Obsidian callout logger for teach skill")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # init
    p_init = subparsers.add_parser("init")
    p_init.add_argument("--topic", required=True)

    # user
    p_user = subparsers.add_parser("user")
    p_user.add_argument("--topic", required=True)
    p_user.add_argument("--text", required=True)

    # assistant
    p_asst = subparsers.add_parser("assistant")
    p_asst.add_argument("--topic", required=True)
    p_asst.add_argument("--text", required=True)

    # quiz
    p_quiz = subparsers.add_parser("quiz")
    p_quiz.add_argument("--topic", required=True)
    p_quiz.add_argument("--question", required=True)
    p_quiz.add_argument("--options", required=True, help="JSON list of options")

    # quiz-answer
    p_ans = subparsers.add_parser("quiz-answer")
    p_ans.add_argument("--topic", required=True)
    p_ans.add_argument("--status", choices=["correct", "incorrect", "dont_know"], required=True)
    p_ans.add_argument("--selected", required=True)
    p_ans.add_argument("--correct", required=True)
    p_ans.add_argument("--explanation", required=True)

    args = parser.parse_args()

    if args.command == "init":
        p = ensure_note(args.topic)
        print(f"INITIALIZED: {p}")
        return

    if args.command == "user":
        callout = format_callout("quote", "cy76", args.text.splitlines())
        append_to_note(args.topic, callout)
        print("LOGGED_USER")
        return

    if args.command == "assistant":
        callout = format_callout("abstract", "CY (Hermes)", args.text.splitlines())
        append_to_note(args.topic, callout)
        print("LOGGED_ASSISTANT")
        return

    if args.command == "quiz":
        opts = json.loads(args.options)
        lines = [args.question, ""]
        for i, opt in enumerate(opts, 1):
            lines.append(f"{i}. {opt}")
        callout = format_callout("question", "Quiz 測驗", lines)
        append_to_note(args.topic, callout)
        print("LOGGED_QUIZ")
        return

    if args.command == "quiz-answer":
        if args.status == "correct":
            t_type = "success"
            title = f"Quiz — 正確 ✓ ({args.selected})"
        elif args.status == "incorrect":
            t_type = "failure"
            title = f"Quiz — 錯誤 ✗ (選了 {args.selected} / 正解: {args.correct})"
        else:
            t_type = "question"
            title = f"Quiz — 不確定/不知道 (正解: {args.correct})"

        lines = [
            f"**選擇:** {args.selected}",
            f"**正解:** {args.correct}",
            "",
            f"**解析:** {args.explanation}",
        ]
        callout = format_callout(t_type, title, lines)
        append_to_note(args.topic, callout)
        print("LOGGED_QUIZ_ANSWER")
        return


if __name__ == "__main__":
    main()
