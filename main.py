import json
import argparse
import os
from datetime import datetime 
import sys
from rich.console import Console
from rich.table import Table
from rich.progress import Progress


console = Console()

WEEKLY_GOALS = {
    "drawing": 10,
    "japanese": 5
}

def load_data():
    try:
        with open("data.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_data(data):
    with open("data.json", "w") as f:
        json.dump(data, f)
   
def choose_activity():
    print("What do you want to work on today?: ")
    print("Please choose from the following: ")
    print("1: Drawing")
    print("2: Japanese")
    print("3: Quit")
    
    choice = int(input("Enter number: "))

    if choice == 1:        
        return "drawing" 

    elif choice == 2:
        return "japanese"

    elif choice == 3:
        print("Goodbye!")
        sys.exit()

    else:
        raise Exception("You must choose a number between 1, 2 or 3")

def start_activity(activity):
    data = load_data()
    data[activity] = {
        "start_time": datetime.now().isoformat(),
        "total_hours": data.get(activity, {}).get("total_hours", 0)
    }
    save_data(data)
    print(f"Started tracking {activity} at {datetime.now()}.")
   
def stop_activity(activity):
    data = load_data()
    if activity not in data or "start_time" not in data[activity]:
        print(f"No active session in {activity}")
        return
    start_time = datetime.fromisoformat(data[activity]["start_time"])
    elapsed = datetime.now() - start_time
    hours = elapsed.total_seconds() / 3600
    data[activity]["total_hours"] = data[activity].get("total_hours", 0) + hours
    del data[activity]["start_time"]
    save_data(data)
    print(f"Stopped {activity}. Session: {hours:.2f} hours")

def status():
    data = load_data()
    if not data:
        console.print("No activities tracked yet!", style="bold red")
        return

    table = Table(title="Activity Tracker")
    table.add_column("Activity", style="cyan")
    table.add_column("Hours", style="green")
    table.add_column("Goal", style="yellow")
    table.add_column("Progress", style="magenta")

    for activity in data:
        hours = data[activity].get("total_hours", 0)
        goal = WEEKLY_GOALS.get(activity, 0)
        total_blocks = 10
        filled = int((hours / goal) * 10) if goal > 0 else 0
        empty = 10 - filled
        progress = f"[{'█' * filled}{'─' * empty}]"
        table.add_row(activity, f"{hours:.2f}", str(goal), progress)
    console.print(table)


parser = argparse.ArgumentParser(description="Time Tracker")
parser.add_argument("command", type=str, help="start, stop, or status")
parser.add_argument("activity", type=str, nargs="?", help="activity name")
args = parser.parse_args()

if args.command == "start":
    chosen_activity = choose_activity()
    start_activity(chosen_activity)
elif args.command == "stop":
    chosen_activity = choose_activity()
    stop_activity(chosen_activity)
elif args.command == "status":
    status()
else:
    print("Unknown command. Use start, stop, or status")
