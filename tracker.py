import json
import argparse
import os
from datetime import datetime 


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
    
    choice = int(input("Enter number: "))

    if choice == 1:        
        return "Drawing" 

    elif choice == 2:
        return "Japanese"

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








