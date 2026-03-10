from logging import root
import tkinter as tk
from tkinter import messagebox

class ToDoApp:
  def __init__(self, root):
    self.root = root
    self.root.title = "To-Do List App"
    self.root.geometry("400x550")
    self.root.resizable(False, False)
    self.root.configure(bg="white")

    self.tasks = []
    self.load_tasks()
    self.setup_ui()

  def setup_ui(self):
    title_label = tk.Label(
      self.root,
      text = "To-Do List",
      font=("Helvetica", 16, "bold"),
      bg="white",
      fg="black"
    )
    title_label.pack(pady=10)

    input_frame = tk.Frame(self.root, bg="white")
    input_frame.pack(pady=10)

    self.task_entry = tk.Entry(
      input_frame,
      width=30,
      font=("Helvetica", 12),
      border=3,
      relief=tk.GROOVE,
    )
    self.task_entry.pack(side=tk.LEFT, padx=5, pady=5)

    add_button = tk.Button(
      input_frame,
      text="Add Task",
      font=("Helvetica", 12),
      bg="#4CAF50",
      fg="white",
      padx=10,
      command=self.add_task
    )
    add_button.pack(side=tk.LEFT)

    list_frame = tk.Frame(self.root, bg="white")
    list_frame.pack(pady=10, fill=tk.BOTH, expand=True)

    self.task_listbox = tk.Listbox(
      list_frame,
      font=("Helvetica", 12),
      bg="white",
      width=40,
      height=15,
      activestyle="none"
    )
    self.task_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)


    scrollbar = tk.Scrollbar(list_frame)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    self.task_listbox.config(yscrollcommand=scrollbar.set)
    scrollbar.config(command=self.task_listbox.yview)


    self.info_label = tk.Label(
      self.root,
      text="",
      font=("Helvetica", 10),
      bg="white",
      fg="red"
    )
    self.info_label.pack(pady=5)

    button_frame = tk.Frame(self.root, bg="white")
    button_frame.pack(pady=10)

    mark_done_button = tk.Button(
      button_frame,
      text="Mark as Done",
      font=("Helvetica", 12),
      bg="#2196F3",
      fg="white",
      padx=10,
      command=self.mark_as_done
    )
    mark_done_button.pack(side=tk.LEFT, padx=5)

    delete_button = tk.Button(
      button_frame,
      text="Delete Task",
      font=("Helvetica", 12),
      bg="#f44336",
      fg="white",
      padx=10,
      command=self.delete_task
    )
    delete_button.pack(side=tk.LEFT, padx=5)

    clear_button = tk.Button(
      button_frame,
      text="Clear All",
      font=("Helvetica", 12),
      bg="#9E9E9E",
      fg="white",
      padx=10,
      command=self.clear_all
    )
    clear_button.pack(side=tk.LEFT, padx=5)

    self.refresh_task_list()


  def save_to_txt(self):
    with open("tasks.txt", "w") as file:
      for task in self.tasks:
        status = "Done" if task["done"] else "Pending"
        file.write(f"{task['task']} - {status}\n")

  def delete_from_txt(self, task_text):
    with open("tasks.txt", "r") as file:
      lines = file.readlines()
    with open("tasks.txt", "w") as file:
      for line in lines:
        if not line.startswith(task_text):
          file.write(line)

  def update_task_status_in_txt(self, task_text, status):
    with open("tasks.txt", "r") as file:
      lines = file.readlines()
    with open("tasks.txt", "w") as file:
      for line in lines:
        if line.startswith(task_text):
          file.write(f"{task_text} - {status}\n")
        else:
          file.write(line)

  def load_tasks(self):
    try:
      with open("tasks.txt", "r") as file:
        for line in file:
          if " - " in line:
            task_text, status = line.strip().split(" - ")
            self.tasks.append({"task": task_text, "done": status == "Done"})
    except FileNotFoundError:
      pass

  def refresh_task_list(self):
    self.task_listbox.delete(0, tk.END)
    for index, task in enumerate(self.tasks, start=1):
      status = "Done" if task["done"] else "Pending"
      display_text = f"{index}. {task['task']} - {status}"
      self.task_listbox.insert(tk.END, display_text)

  def add_task(self):
    task_text = self.task_entry.get().strip()
    if not task_text:
      self.info_label.config(text="Please enter a task.")
      return

    self.tasks.append({"task": task_text, "done": False})
    self.task_entry.delete(0, tk.END)
    self.info_label.config(text=f"Task '{task_text}' added.")
    self.save_to_txt()
    self.refresh_task_list()

  def get_selected_task(self):
    selection = self.task_listbox.curselection()
    if not selection:
      messagebox.showinfo("No Selection", "Please select a task.")
      return None
    return selection[0]

  def mark_as_done(self):
    index = self.get_selected_task()
    if index is None:
      return

    self.tasks[index]["done"] = True
    self.info_label.config(text=f"Task '{self.tasks[index]['task']}' marked as done.")
    self.update_task_status_in_txt(self.tasks[index]["task"], "Done")
    self.refresh_task_list()

  def delete_task(self):
    index = self.get_selected_task()
    if index is None:
      return

    removed_task = self.tasks.pop(index)
    self.info_label.config(text=f"Task '{removed_task['task']}' deleted.")
    self.delete_from_txt(removed_task["task"])
    self.refresh_task_list()

  def clear_all(self):
    if not self.tasks:
      messagebox.showinfo("No Tasks", "There are no tasks to clear.")
      return

    if messagebox.askyesno("Clear All", "Are you sure you want to clear all tasks?"):
      self.tasks.clear()
      self.info_label.config(text="All tasks cleared.")
      self.refresh_task_list()

if __name__ == "__main__":
  root= tk.Tk()
  app = ToDoApp(root)
  root.mainloop()
