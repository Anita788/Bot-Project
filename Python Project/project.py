import random
import string
import turtle
from tkinter import *
from tkinter import messagebox, simpledialog, scrolledtext

def encrypt_message(message, shift=3):
    encrypted = ""
    for char in message:
        if char.isalpha():
            shifted = ord(char) + shift
            if char.islower() and shifted > ord('z'):
                shifted -= 26
            elif char.isupper() and shifted > ord('Z'):
                shifted -= 26
            encrypted += chr(shifted)
        else:
            encrypted += char
    return encrypted

def decrypt_message(message, shift=3):
    return encrypt_message(message, -shift)

def repeat_name(name, times=3):
    return (name + " ") * times

def letters_even_index(text):
    return text[::2]

def letters_odd_index(text):
    return text[1::2]

def save_chat(user, message):
    with open("chat_history.txt", "a") as f:
        f.write(f"{user}: {message}\n")

def guess_number_game_gui():
    number = random.randint(1, 10)
    attempts = 0
    while True:
        guess = simpledialog.askinteger("Guess Number Game", "Guess the number between 1 and 10")
        if guess is None:
            break
        attempts += 1
        if guess == number:
            messagebox.showinfo("Result", f"Correct! You guessed it in {attempts} attempts")
            break
        elif guess < number:
            messagebox.showwarning("Try Again", "Too low! Try again.")
        else:
            messagebox.showwarning("Try Again", "Too high! Try again.")

def turtle_drawing_gui():
    screen = turtle.Screen()
    screen.bgcolor("lightblue")
    t = turtle.Turtle()
    t.speed(5)
    t.color("red")

    t.begin_fill()
    for _ in range(4):
        t.forward(100)
        t.left(90)
    t.end_fill()

    t.penup()
    t.goto(150, 0)
    t.pendown()
    t.shape("turtle")
    t.forward(100)

    screen.mainloop()

tasks = []

def new_task(task_list, task_entry):
    task = task_entry.get()
    if task:
        tasks.append(task)
        task_entry.delete(0, END)
        update_task_list(task_list)

def delete_task(task_list):
    selected = task_list.curselection()
    if selected:
        tasks.pop(selected[0])
        update_task_list(task_list)

def update_task_list(task_list):
    task_list.delete(0, END)
    for task in tasks:
        task_list.insert(END, task)

def task_tracker_gui():
    tracker = Toplevel()
    tracker.title("Task Tracker")

    task_entry = Entry(tracker, width=30)
    task_entry.grid(row=0, column=0, padx=10, pady=10)

    add_button = Button(tracker, text="Add Task", command=lambda: new_task(task_list, task_entry))
    add_button.grid(row=0, column=1)

    delete_button = Button(tracker, text="Delete Task", command=lambda: delete_task(task_list))
    delete_button.grid(row=1, column=1)

    task_list = Listbox(tracker, width=50)
    task_list.grid(row=1, column=0, padx=10, pady=10)

def chatbot_gui():
    root = Tk()
    root.title("Your Bot")

    username = simpledialog.askstring("Welcome", "What's your name?", parent=root)
    if not username:
        username = "User"

    chat_window = scrolledtext.ScrolledText(root, width=60, height=20, state=DISABLED)
    chat_window.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

    def add_chat_line(message, sender="Your Bot"):
        chat_window.config(state=NORMAL)
        chat_window.insert(END, f"{sender}: {message}\n")
        chat_window.config(state=DISABLED)
        chat_window.see(END)

    def play_game():
        add_chat_line("Started Number Guessing Game...")
        guess_number_game_gui()

    def draw_turtle():
        add_chat_line("Starting Turtle Drawing...")
        turtle_drawing_gui()

    def encrypt_text():
        msg = simpledialog.askstring("Encrypt", "Enter message to encrypt:")
        if msg:
            result = encrypt_message(msg)
            add_chat_line(f"Encrypted: {result}")

    def decrypt_text():
        msg = simpledialog.askstring("Decrypt", "Enter message to decrypt:")
        if msg:
            result = decrypt_message(msg)
            add_chat_line(f"Decrypted: {result}")

    def repeat_user_name():
        result = repeat_name(username)
        add_chat_line(result)

    def show_even_letters():
        result = letters_even_index(username)
        add_chat_line(f"Even letters: {result}")

    def show_odd_letters():
        result = letters_odd_index(username)
        add_chat_line(f"Odd letters: {result}")

    def open_task_tracker():
        add_chat_line("Opening Task Tracker...")
        task_tracker_gui()

    Button(root, text="Play Game", width=15, command=play_game).grid(row=1, column=0, padx=5, pady=5)
    Button(root, text="Draw Turtle", width=15, command=draw_turtle).grid(row=1, column=1, padx=5, pady=5)
    Button(root, text="Encrypt", width=15, command=encrypt_text).grid(row=1, column=2, padx=5, pady=5)
    Button(root, text="Decrypt", width=15, command=decrypt_text).grid(row=1, column=3, padx=5, pady=5)
    Button(root, text="Repeat Name", width=15, command=repeat_user_name).grid(row=2, column=0, padx=5, pady=5)
    Button(root, text="Even Letters", width=15, command=show_even_letters).grid(row=2, column=1, padx=5, pady=5)
    Button(root, text="Odd Letters", width=15, command=show_odd_letters).grid(row=2, column=2, padx=5, pady=5)
    Button(root, text="Task Tracker", width=15, command=open_task_tracker).grid(row=2, column=3, padx=5, pady=5)
    Button(root, text="Exit", width=15, command=root.destroy).grid(row=3, column=0, columnspan=4, pady=10)

    root.mainloop()

if __name__ == "__main__":
    chatbot_gui()
