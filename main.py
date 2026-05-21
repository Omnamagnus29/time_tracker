import json
import argparse
import os
from datetime import datetime 
import sys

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
        return "Drawing" 

    elif choice == 2:
        return "Japanese"

    elif choice == 3:
        print("Goodbye!")
        sys.exit()

    else:
        raise Exception("You must choose a number between 1 and 2")

def start_activity(activity):
    data = load_data()
    data[activity] = {
        "start_time": datetime.now().isoformat(),
        "total_hours": data.get(activity, {}).get("total_hours", 0)
    }
    save_data(data)
    print(f"Started tracking {activity} at {datetime.now()}.")
   
def stop_activty():
    data = load_data()
    if activity not in data or "start_time" not in data[activity]:
        print(f"No active session in {activity}")
        return
    start_time = datetime.fromisoformat(data[activity]["start_time"])
    elapsed = datetime.now() - start_time
    hours = elapsed.total_seconds() / 3600

def status():
    data = load_data()
    if not data:
        print("No activities tracked yet!")
        return
    for activity in data:
        hours = data[activity].get("total_hours", 0)
        goal = WEEKLY_GOALS.get(activity, 0)
        print(f"{activity}: {hours:.2f} / {goal} hours")

parser = argparse.ArgumentParser(description="Time Tracker")
parser.add_argument("command", type=str, help="start, stop, or status")
parser.add_argument("activity", type=str, nargs="?", help="activity name")
args = parser.parse_args()

if args.command == "start":
    chosen_activity = choose_activity()
    start_activity(chosen_activity)
elif args.command == "stop":
    chosen_activity = choose_activity()
    stop_activity(stop)
elif args.command == "status":
    data = load_data()
    status()
else:
    print("Unknown command. Use start, stop, or status")
