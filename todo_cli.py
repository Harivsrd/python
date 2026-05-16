import os
import sys 
import json
from datetime import datetime

FILE_NAME = "todos.json"

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, 'r') as file:
            return json.load(file)
    except:
        return []
    
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent= 4)

def add_task(description):
    tasks = load_tasks()
    
    task = {
        "id" : len(tasks) + 1,
        "description" : description,
        "status" : "todo",
        "created_at": datetime.now().isoformat(),
        "updated_at" : datetime.now().isoformat()
    }
    
    tasks.append(task)
    save_tasks(tasks)
    
    print(f"Task added succesfully (ID : {task['id']})")
    
def list_tasks(status = None):
    tasks = load_tasks()
    if not tasks :
        print("No tasks are added !")
        return 
    for task in tasks:
        if task['status'] == status or status is None:
            print(f"{task['id']} | {task['description']} | {task['status']}")
            
def update_task(id , description):
    tasks = load_tasks()
    
    for task in tasks:
        if task['id'] == id:
            task['description'] = description
            task['updated_at'] = datetime.now().isoformat()
            
            save_tasks(tasks)
            print("Task upadated successfully ")
            return 
    print("Task not found")
    
def delete_task(id):
    tasks = load_tasks()

    updated_tasks = [task for task in tasks if task['id'] != id]
    
    if len(updated_tasks) == len(tasks):
        print("Task not found")
        return 
    save_tasks(updated_tasks)
    print("Task deleted successfully")
    
def mark_task(id, status):
    tasks = load_tasks()
    
    for task in tasks:
        if task['id'] == id:
            task['status'] = status
            task['updated_at'] = datetime.now().isoformat()
            
            save_tasks(tasks)
            print(f"Task marked as {status} ")
            return 
    print("Task not found")

def main():
    if len(sys.argv )< 2:
        print("No commonad provided")
        return
    
    command = sys.argv[1]
    
    #adding an task
    if command == "add":
        if len(sys.argv) < 3:
            print("Description is needed!")
            return 
        add_task(sys.argv[2])
        
    elif command == "list":
        if len(sys.argv) == 3:
            list_tasks(sys.argv[2])
        else:
            list_tasks()
    
    elif command == "update":
        if len(sys.argv) < 4:
            print("Usage : update <id> <description>") 
            return 
        
        update_task(int(sys.argv[2]), sys.argv[3])       
    
    elif command == "delete":
        if len(sys.argv) < 3:
            print("Usage : delete <id>")
            return 
    
        delete_task(int(sys.argv[2]))
    
    elif command == "mark-in-progress":
        if len(sys.argv) < 3:
            print("Usage : mark-in-progress <id>")
            return 
        
        mark_task(int(sys.argv[2]), "in-progress")
    
    elif command == "mark-done":
        if len(sys.argv) < 3:
            print("Usage : mark-done <id>")
            return
        
        mark_task(int(sys.argv[2]), "done")
    
    else:
        print("unknown command")
        
if __name__ == "__main__":
    main()
    