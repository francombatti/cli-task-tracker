import sys
import json

command = sys.argv[1]

if command == "add":
    description = sys.argv[2]
    
    with open("tasks.json", "r") as file:
        tasks = json.load(file)
    
    print(tasks)
    
elif command == "list":
    print("Showing all tasks")