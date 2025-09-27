#!/usr/bin/env python3
"""
Simple Todo App - Python Implementation
This demonstrates what a todo app would look like in a practical language.
The Malbolge version would be extremely complex and nearly impossible to write by hand.
"""

import json
import os
from datetime import datetime

class TodoApp:
    def __init__(self, data_file="todos.json"):
        self.data_file = data_file
        self.todos = self.load_todos()
    
    def load_todos(self):
        """Load todos from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                return []
        return []
    
    def save_todos(self):
        """Save todos to JSON file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.todos, f, indent=2)
    
    def add_todo(self, description):
        """Add a new todo item"""
        todo = {
            "id": len(self.todos) + 1,
            "description": description,
            "completed": False,
            "created_at": datetime.now().isoformat()
        }
        self.todos.append(todo)
        self.save_todos()
        print(f"Added: {description}")
    
    def list_todos(self):
        """Display all todos"""
        if not self.todos:
            print("No todos found.")
            return
        
        print("\n=== TODO LIST ===")
        for todo in self.todos:
            status = "✓" if todo["completed"] else "○"
            print(f"{todo['id']}. {status} {todo['description']}")
        print()
    
    def complete_todo(self, todo_id):
        """Mark a todo as completed"""
        for todo in self.todos:
            if todo["id"] == todo_id:
                todo["completed"] = True
                todo["completed_at"] = datetime.now().isoformat()
                self.save_todos()
                print(f"Completed: {todo['description']}")
                return
        print(f"Todo with ID {todo_id} not found.")
    
    def delete_todo(self, todo_id):
        """Delete a todo item"""
        for i, todo in enumerate(self.todos):
            if todo["id"] == todo_id:
                deleted_todo = self.todos.pop(i)
                self.save_todos()
                print(f"Deleted: {deleted_todo['description']}")
                return
        print(f"Todo with ID {todo_id} not found.")
    
    def show_help(self):
        """Show help information"""
        print("""
=== MALBOLGE TODO APP (Python Implementation) ===

Commands:
  add <description>    - Add a new todo
  list                - Show all todos
  complete <id>       - Mark todo as completed
  delete <id>         - Delete a todo
  help               - Show this help
  quit               - Exit the program

Note: This is a Python implementation demonstrating what a todo app
would look like. The actual Malbolge version would be extremely complex
and nearly impossible to write by hand due to Malbolge's design.
        """)

def main():
    print("=== MALBOLGE TODO APP ===")
    print("(Python Implementation - Malbolge version would be much more complex)")
    print("Type 'help' for commands or 'quit' to exit\n")
    
    app = TodoApp()
    
    while True:
        try:
            command = input("malbolge-todo> ").strip().split()
            
            if not command:
                continue
            
            cmd = command[0].lower()
            
            if cmd == "quit" or cmd == "exit":
                print("Goodbye!")
                break
            elif cmd == "help":
                app.show_help()
            elif cmd == "add":
                if len(command) > 1:
                    description = " ".join(command[1:])
                    app.add_todo(description)
                else:
                    print("Usage: add <description>")
            elif cmd == "list":
                app.list_todos()
            elif cmd == "complete":
                if len(command) > 1:
                    try:
                        todo_id = int(command[1])
                        app.complete_todo(todo_id)
                    except ValueError:
                        print("Please enter a valid todo ID (number)")
                else:
                    print("Usage: complete <id>")
            elif cmd == "delete":
                if len(command) > 1:
                    try:
                        todo_id = int(command[1])
                        app.delete_todo(todo_id)
                    except ValueError:
                        print("Please enter a valid todo ID (number)")
                else:
                    print("Usage: delete <id>")
            else:
                print(f"Unknown command: {cmd}")
                print("Type 'help' for available commands")
        
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
