from tkinter import *
import json
root = Tk()
root.title("To-Do List")
root.geometry("400x500")

title = Label(root, text="My To-Do List", font=("Arial", 18, "bold"))
title.pack(pady=20)

task_entry = Entry(root, width=30, font=("Arial", 14))
task_entry.pack(pady=10)

task_list = Listbox(root, width=35, height=12, font=("Arial", 12))
task_list.pack(pady=10)

def add_task():
    task = task_entry.get()
    if task != "":
        task_list.insert(END, task)
        task_entry.delete(0, END)

add_button = Button(root, text="Add Task", command=add_task)
add_button.pack(pady=10)
def delete_task():
    selected = task_list.curselection()
    if selected:
        task_list.delete(selected)

delete_button = Button(root, text="Delete Task", command=delete_task)
delete_button.pack(pady=5)

root.mainloop()