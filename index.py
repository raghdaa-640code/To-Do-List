import tkinter as tk
from tkinter import messagebox

class TodoApp:

    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List App")
        self.root.geometry("400x500")
        self.root.config(bg="#f5e6ff")

        # عنوان
        title = tk.Label(root, text="My To-Do List", font=("Arial", 20, "bold"), bg="#f5e6ff", fg="#6a0dad")
        title.pack(pady=10)

        # Frame للإدخال
        input_frame = tk.Frame(root, bg="#f5e6ff")
        input_frame.pack(pady=10)

        self.task_entry = tk.Entry(input_frame, width=25, font=("Arial", 12))
        self.task_entry.grid(row=0, column=0, padx=5)

        add_btn = tk.Button(input_frame, text="Add", width=10, bg="#c084fc", command=self.add_task)
        add_btn.grid(row=0, column=1)

        # قائمة المهام
        self.task_listbox = tk.Listbox(root, width=35, height=15, font=("Arial", 12), selectbackground="#c084fc")
        self.task_listbox.pack(pady=20)

        # Frame للأزرار
        btn_frame = tk.Frame(root, bg="#f5e6ff")
        btn_frame.pack()

        complete_btn = tk.Button(btn_frame, text="Complete", width=12, bg="#a3e635", command=self.complete_task)
        complete_btn.grid(row=0, column=0, padx=5)

        delete_btn = tk.Button(btn_frame, text="Delete", width=12, bg="#fb7185", command=self.delete_task)
        delete_btn.grid(row=0, column=1, padx=5)

    # إضافة مهمة
    def add_task(self):
        task = self.task_entry.get()

        if task != "":
            self.task_listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Please enter a task")

    # حذف مهمة
    def delete_task(self):
        try:
            selected = self.task_listbox.curselection()[0]
            self.task_listbox.delete(selected)
        except:
            messagebox.showwarning("Warning", "Select a task first")

    # تحديد كمكتملة
    def complete_task(self):
        try:
            selected = self.task_listbox.curselection()[0]
            task = self.task_listbox.get(selected)
            self.task_listbox.delete(selected)
            self.task_listbox.insert(selected, "✔ " + task)
        except:
            messagebox.showwarning("Warning", "Select a task first")


root = tk.Tk()
app = TodoApp(root)
root.mainloop()
