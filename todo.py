#!/usr/bin/env python3
"""シンプルなCLI TODOアプリ"""

import json
import os
import sys
from datetime import datetime

# カラーコード
class Colors:
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RESET = "\033[0m"
    STRIKETHROUGH = "\033[9m"

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "todos.json")


def load_todos() -> list[dict]:
    """JSONファイルからTODOを読み込む"""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_todos(todos: list[dict]) -> None:
    """TODOをJSONファイルに保存する"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)


def print_header():
    """ヘッダーを表示"""
    print(f"\n{Colors.CYAN}{Colors.BOLD}╔══════════════════════════════════╗")
    print(f"║        📝 TODO アプリ            ║")
    print(f"╚══════════════════════════════════╝{Colors.RESET}\n")


def print_menu():
    """メニューを表示"""
    print(f"{Colors.BOLD}操作を選んでください:{Colors.RESET}")
    print(f"  {Colors.GREEN}1{Colors.RESET} ─ タスクを追加")
    print(f"  {Colors.BLUE}2{Colors.RESET} ─ タスク一覧を表示")
    print(f"  {Colors.YELLOW}3{Colors.RESET} ─ タスクを完了にする")
    print(f"  {Colors.RED}4{Colors.RESET} ─ タスクを削除")
    print(f"  {Colors.MAGENTA}5{Colors.RESET} ─ 終了")
    print()


def add_task():
    """タスクを追加する"""
    title = input(f"{Colors.GREEN}タスク名: {Colors.RESET}").strip()
    if not title:
        print(f"{Colors.RED}⚠ タスク名を入力してください{Colors.RESET}")
        return

    todos = load_todos()
    task = {
        "id": max((t["id"] for t in todos), default=0) + 1,
        "title": title,
        "done": False,
        "created_at": datetime.now().isoformat(),
        "completed_at": None,
    }
    todos.append(task)
    save_todos(todos)
    print(f"{Colors.GREEN}✅ タスク「{title}」を追加しました (ID: {task['id']}){Colors.RESET}")


def list_tasks():
    """タスク一覧を表示する"""
    todos = load_todos()
    if not todos:
        print(f"{Colors.DIM}  タスクはありません。「1」で追加しましょう！{Colors.RESET}")
        return

    pending = [t for t in todos if not t["done"]]
    completed = [t for t in todos if t["done"]]

    if pending:
        print(f"{Colors.BOLD}{Colors.BLUE}── 未完了 ({len(pending)}) ──{Colors.RESET}")
        for t in pending:
            created = t["created_at"][:10]
            print(f"  {Colors.YELLOW}[{t['id']}]{Colors.RESET} ○ {t['title']}  {Colors.DIM}({created}){Colors.RESET}")

    if completed:
        print(f"{Colors.BOLD}{Colors.GREEN}── 完了済 ({len(completed)}) ──{Colors.RESET}")
        for t in completed:
            print(f"  {Colors.DIM}[{t['id']}] ● {Colors.STRIKETHROUGH}{t['title']}{Colors.RESET}")

    print()


def complete_task():
    """タスクを完了にする"""
    todos = load_todos()
    pending = [t for t in todos if not t["done"]]
    if not pending:
        print(f"{Colors.DIM}  完了にできるタスクがありません{Colors.RESET}")
        return

    list_tasks()
    try:
        task_id = int(input(f"{Colors.YELLOW}完了にするタスクのID: {Colors.RESET}"))
    except ValueError:
        print(f"{Colors.RED}⚠ 数字を入力してください{Colors.RESET}")
        return

    for t in todos:
        if t["id"] == task_id and not t["done"]:
            t["done"] = True
            t["completed_at"] = datetime.now().isoformat()
            save_todos(todos)
            print(f"{Colors.GREEN}🎉 「{t['title']}」を完了にしました！{Colors.RESET}")
            return

    print(f"{Colors.RED}⚠ ID {task_id} の未完了タスクが見つかりません{Colors.RESET}")


def delete_task():
    """タスクを削除する"""
    todos = load_todos()
    if not todos:
        print(f"{Colors.DIM}  削除できるタスクがありません{Colors.RESET}")
        return

    list_tasks()
    try:
        task_id = int(input(f"{Colors.RED}削除するタスクのID: {Colors.RESET}"))
    except ValueError:
        print(f"{Colors.RED}⚠ 数字を入力してください{Colors.RESET}")
        return

    for i, t in enumerate(todos):
        if t["id"] == task_id:
            removed = todos.pop(i)
            save_todos(todos)
            print(f"{Colors.RED}🗑 「{removed['title']}」を削除しました{Colors.RESET}")
            return

    print(f"{Colors.RED}⚠ ID {task_id} のタスクが見つかりません{Colors.RESET}")


def main():
    """メインループ"""
    print_header()

    actions = {
        "1": add_task,
        "2": list_tasks,
        "3": complete_task,
        "4": delete_task,
    }

    while True:
        print_menu()
        choice = input(f"{Colors.BOLD}> {Colors.RESET}").strip()

        if choice == "5":
            print(f"\n{Colors.CYAN}👋 お疲れ様でした！{Colors.RESET}\n")
            sys.exit(0)

        action = actions.get(choice)
        if action:
            action()
            print()
        else:
            print(f"{Colors.RED}⚠ 1〜5の数字を入力してください{Colors.RESET}\n")


if __name__ == "__main__":
    main()
