import argparse
import json
from pathlib import Path

FILE = Path("tasks.json")


def load():
    if not FILE.exists():
        return []
    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save(tasks):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def add(text):
    tasks = load()
    new_id = max((t["id"] for t in tasks), default=0) + 1
    tasks.append({"id": new_id, "text": text, "done": False})
    save(tasks)
    print(f"Добавлено: #{new_id} {text}")


def show(only_active=False):
    tasks = load()
    if only_active:
        tasks = [t for t in tasks if not t["done"]]
    if not tasks:
        print("Задач нет")
        return
    for t in tasks:
        mark = "[x]" if t["done"] else "[ ]"
        print(f"{t['id']:>3} {mark} {t['text']}")


def done(task_id):
    tasks = load()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save(tasks)
            print(f"Готово: #{task_id}")
            return
    print(f"Задача #{task_id} не найдена")


def remove(task_id):
    tasks = load()
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        print(f"Задача #{task_id} не найдена")
        return
    save(new_tasks)
    print(f"Удалено: #{task_id}")


def clear_done():
    tasks = load()
    left = [t for t in tasks if not t["done"]]
    save(left)
    print(f"Удалено выполненных: {len(tasks) - len(left)}")


def main():
    parser = argparse.ArgumentParser(description="Список задач в терминале")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="добавить задачу")
    p_add.add_argument("text", nargs="+", help="текст задачи")

    p_list = sub.add_parser("list", help="показать задачи")
    p_list.add_argument("-a", "--active", action="store_true", help="только невыполненные")

    p_done = sub.add_parser("done", help="отметить выполненной")
    p_done.add_argument("id", type=int)

    p_rm = sub.add_parser("rm", help="удалить задачу")
    p_rm.add_argument("id", type=int)

    sub.add_parser("clear", help="удалить все выполненные")

    args = parser.parse_args()

    if args.command == "add":
        add(" ".join(args.text))
    elif args.command == "list":
        show(args.active)
    elif args.command == "done":
        done(args.id)
    elif args.command == "rm":
        remove(args.id)
    elif args.command == "clear":
        clear_done()


if __name__ == "__main__":
    main()
