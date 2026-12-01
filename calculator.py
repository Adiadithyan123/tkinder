import tkinter as tk

root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")

entry = tk.Entry(root, font=("Arial", 20), justify="right")
entry.pack(fill="x", padx=10, pady=10)

def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        clear()
        entry.insert(0, result)
    except:
        clear()
        entry.insert(0, "Error")

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", "C", "=", "+"]
]

for row in buttons:
    frame = tk.Frame(root)
    frame.pack()

    for btn in row:
        if btn == "C":
            command = clear
        elif btn == "=":
            command = calculate
        else:
            command = lambda x=btn: click(x)

        tk.Button(
            frame,
            text=btn,
            width=5,
            height=2,
            font=("Arial", 15),
            command=command
        ).pack(side="left", padx=2, pady=2)

root.mainloop()