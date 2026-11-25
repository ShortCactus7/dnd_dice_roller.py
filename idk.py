
import tkinter as tk
root = tk.Tk()
import random

root.geometry('175x800')
root.title('dnd dice roller')

def fun1():
    text_box1.insert(
    index='1.0', 
    chars= random.randrange(1,5)
)
def fun2():
    text_box2.insert(
    index='1.0', 
    chars= random.randrange(1,7)
)  
def fun3():
    text_box3.insert(
    index='1.0', 
    chars= random.randrange(1,11)
    )
def fun4():
    text_box4.insert(
    index='1.0', 
    chars= random.randrange(1,13)
)
def fun5():
    text_box5.insert(
    index='1.0', 
    chars= random.randrange(1,21)
)
def fun6():
    text_box6.insert(
    index='1.0', 
    chars= random.randrange(1,101)
)
def deltext1():
    text_box1.delete("1.0", "end")

def deltext2():
    text_box2.delete("1.0", "end")

def deltext3():
    text_box3.delete("1.0", "end")

def deltext4():
    text_box4.delete("1.0", "end")

def deltext5():
    text_box5.delete("1.0", "end")

def deltext6():
    text_box6.delete("1.0", "end")

button1 = tk.Button(
    root,
    text="d4",
    bg="pink",
    fg="black",
    font=("Arial", 18),
    padx=15,
    pady=8,
    command=lambda: [deltext1(), fun1()]
    )
button1.pack(pady=10, padx=20)
text_box1 = tk.Text(root, height=3, width=9)
text_box1.pack()

button2 = tk.Button(
    root,
    text="d6",
    bg="lightblue",
    fg="black",
    font=("Arial", 18),
    padx=15,
    pady=8,
    command=lambda: [deltext2(), fun2()]
    )
button2.pack(pady=10, padx=20)
text_box2 = tk.Text(root, height=3, width=9)
text_box2.pack()

button3 = tk.Button(
    root,
    text="d10",
    bg="lightcoral",
    fg="black",
    font=("Arial", 18),
    padx=15,
    pady=8,
    command=lambda: [deltext3(), fun3()]
    )
button3.pack(pady=10, padx=20)
text_box3 = tk.Text(root, height=3, width=9)
text_box3.pack()

button4 = tk.Button(
    root,
    text="d12",
    bg="lightyellow",
    fg="black",
    font=("Arial", 18), 
    padx=15,
    pady=8,
    command=lambda: [deltext4(), fun4()]
    )
button4.pack(pady=10, padx=20)
text_box4 = tk.Text(root, height=3, width=9)
text_box4.pack()

button5 = tk.Button(
    root,
    text="d20",
    bg="navajowhite",
    fg="black",
    font=("Arial", 18),
    padx=15,
    pady=8,
    command=lambda: [deltext5(), fun5()]
    )
button5.pack(pady=10, padx=20)
text_box5 = tk.Text(root, height=3, width=9)
text_box5.pack()

button6 = tk.Button(
    root,
    text="d100",
    bg="palegreen",
    fg="black",
    font=("Arial", 18),
    padx=15,
    pady=8,
    command=lambda: [deltext6(), fun6()]
    )
button6.pack(pady=10, padx=20)
text_box6 = tk.Text(root, height=3, width=9)
text_box6.pack()

root.mainloop()
#plswork