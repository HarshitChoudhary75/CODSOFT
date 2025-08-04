import tkinter as tk
from tkinter import messagebox

tasks = []


def show_cli_menu():
    print(" TO-DO LIST ")
    print("1. View tasks")
    print("2. Add task")
    print("3. Mark task as done")
    print("4. Remove task")
    print("5. Exit")

def view_cli_tasks():
    if not tasks:
        print("No tasks added yet.")
    else:
        for i, task in enumerate(tasks, 1):
            status = "Done" if task['done'] else "Pending"
            print(f"{i}. {task['task']} - [{status}]")

def add_cli_task():
    task = input("Enter the task: ")
    tasks.append({'task': task, 'done': False})
    print("Task added.")

def mark_cli_done():
    view_cli_tasks()
    try:
        task_num = int(input("Enter task number to mark as done: "))
        tasks[task_num - 1]['done'] = True
        print("Task marked as done.")
    except:
        print("Invalid input.")

def remove_cli_task():
    view_cli_tasks()
    try:
        task_num = int(input("Enter task number to remove: "))
        tasks.pop(task_num - 1)
        print("Task removed.")
    except:
        print("Invalid input.")

def run_cli():
    while True:
        show_cli_menu()
        choice = input("Choose an option: ")

        if choice == '1':
            view_cli_tasks()
        elif choice == '2':
            add_cli_task()
        elif choice == '3':
            mark_cli_done()
        elif choice == '4':
            remove_cli_task()
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


def add_gui_task():
    task = entry.get()
    if task:
        tasks.append({'task': task, 'done': False})
        update_gui_listbox()
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Task cannot be empty!")

def remove_gui_task():
    try:
        selected = listbox.curselection()[0]
        tasks.pop(selected)
        update_gui_listbox()
    except:
        messagebox.showwarning("Warning", "Please select a task to remove.")

def update_gui_listbox():
    listbox.delete(0, tk.END)
    for task in tasks:
        status = "correct" if task['done'] else "not correct"
        listbox.insert(tk.END, f"{task['task']} [{status}]")

def mark_gui_done():
    try:
        selected = listbox.curselection()[0]
        tasks[selected]['done'] = True
        update_gui_listbox()
    except:
        messagebox.showwarning("Warning", "Please select a task to mark as done.")

def run_gui():
    global root, entry, listbox
    root = tk.Tk()
    root.title("To-Do List (GUI)")

    frame = tk.Frame(root)
    frame.pack(pady=10)

    entry = tk.Entry(frame, width=30)
    entry.grid(row=0, column=0)

    add_btn = tk.Button(frame, text="Add Task", command=add_gui_task)
    add_btn.grid(row=0, column=1, padx=5)

    listbox = tk.Listbox(root, width=50)
    listbox.pack(pady=10)

    done_btn = tk.Button(root, text="Mark as Done", command=mark_gui_done)
    done_btn.pack(pady=5)

    remove_btn = tk.Button(root, text="Remove Selected Task", command=remove_gui_task)
    remove_btn.pack(pady=5)

    root.mainloop()

def main():
    print("Welcome to the To-Do List App")
    print("1. Run Command Line Interface")
    print("2. Run Graphical User Interface")

    mode = input("Choose mode (1 or 2): ")

    if mode == '1':
        run_cli()
    elif mode == '2':
        run_gui()
    else:
        print("Invalid choice.")

main()
