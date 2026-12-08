#!/usr/bin/env python3
"""Daily Planner - plan today hour by hour, track completion.
Usage: python3 daily_planner.py --demo | add "Gym" 07:00 | list | done 1
"""
import argparse, json, os
from datetime import date
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "daily_plan.json")
def load():
    if os.path.exists(DATA):
        with open(DATA) as f: return json.load(f)
    return []
def save(items):
    with open(DATA, "w") as f: json.dump(items, f, indent=2)
def add_task(title, time="09:00", priority="medium"):
    items = load()
    items.append({"id": len(items)+1, "date": str(date.today()), "time": time, "title": title, "priority": priority, "done": False})
    items.sort(key=lambda x: x["time"])
    for i, it in enumerate(items, 1): it["id"] = i
    save(items); print(f"Added: [{time}] {title} ({priority})"); return items
def list_tasks():
    items = load()
    if not items:
        print("No tasks for today. Add one with: add <title> <HH:MM>"); return
    done = sum(1 for i in items if i["done"])
    print(f"Daily Plan - {date.today()}  ({done}/{len(items)} done)")
    print("-" * 50)
    for it in items:
        mark = "[x]" if it["done"] else "[ ]"
        print(f"{it['id']:>2}. {mark} {it['time']}  {it['title']}  ({it['priority']})")
    print("-" * 50)
    print(f"Progress: {done}/{len(items)} ({done*100//len(items) if items else 0}%)")
def mark_done(task_id):
    items = load()
    for it in items:
        if it["id"] == task_id:
            it["done"] = True; save(items); print(f"Done: {it['title']}"); return True
    print(f"No task with id {task_id}"); return False
def demo():
    if os.path.exists(DATA): os.remove(DATA)
    add_task("Morning revision", "07:00", "high")
    add_task("School / study block", "09:00", "high")
    add_task("Build a Python project", "17:00", "medium")
    add_task("Read 20 pages", "20:00", "low")
    mark_done(1); list_tasks()
def interactive():
    while True:
        print("\n--- Daily Planner ---")
        print("1. View today  2. Add task  3. Mark done  4. Clear  5. Exit")
        choice = input("Choose: ").strip()
        if choice == "1": list_tasks()
        elif choice == "2":
            title = input("Task: ").strip()
            time = input("Time HH:MM [09:00]: ").strip() or "09:00"
            prio = input("Priority low/medium/high [medium]: ").strip() or "medium"
            if title: add_task(title, time, prio)
        elif choice == "3":
            try: mark_done(int(input("Task id: ")))
            except ValueError: print("Enter a number.")
        elif choice == "4": save([]); print("Plan cleared.")
        elif choice == "5": print("Have a productive day!"); break
        else: print("Choose 1-5.")
def main():
    p = argparse.ArgumentParser(description="Daily Planner")
    p.add_argument("--demo", action="store_true")
    p.add_argument("cmd", nargs="?", choices=["add", "list", "done"])
    p.add_argument("args", nargs="*")
    a = p.parse_args()
    if a.demo: demo()
    elif a.cmd == "add" and a.args: add_task(a.args[0], a.args[1] if len(a.args) > 1 else "09:00")
    elif a.cmd == "list": list_tasks()
    elif a.cmd == "done" and a.args: mark_done(int(a.args[0]))
    else: interactive()
if __name__ == "__main__": main()
