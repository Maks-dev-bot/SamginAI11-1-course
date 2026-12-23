import tkinter as tk
import random
window = tk.Tk()
window.title("Камень,ножницы,бумага")
window.geometry("600x800")
label = tk.Label(window,text="Камень,ножницы,бумага",bg="#7C8EBE", fg="#4a54f5", font=("Times New Roman",14,"bold"))
label.pack(pady=10)
label = tk.Label(window,text="Камень",bg="#7C8EBE", fg="#727a41", font=("Times New Roman",14,"bold"))
label.pack(pady=10)
label = tk.Label(window,text="Ножницы", bg="#7C8EBE", fg="#727a41",font=("Times New Roman",14,"bold"))
label.pack(pady=10)
label = tk.Label(window,text="Бумага", bg="#7C8EBE",fg="#727a41",font=("Times New Roman",14,"bold"))
label.pack(pady=10)
status = tk.Label(window,text="Выберите комбинацию=Камень,ножницы,бумага",
bg="#7C8EBE",fg="#727a41",width=40,height=15,font=("Times New Roman",14,"bold"))

status.pack(pady=20)
def widget():
    global name 
    name = name.get()
    name.config(text=f"Здравствуйте,выберите комбинацию,{name}")
label = tk.Label(window,text="Ввести комбинацию:")
label.pack()

name = tk.Entry(window)
name.pack()

name_label = tk.Label(window,text="")
name_label.pack()

button=tk.Button(window,text="Отправить",command=widget)
button.pack()

window.mainloop()


def clicker():
    global stone
    global scissors
    global paper
    stone = stone.get().strip()
    scissors = scissors.get().strip()
    paper = paper.get().strip()
    if stone=="stone"  or scissors=="scissors"  or paper=="paper":
            status.config(text="Выбрать любую комбинацию!", bg="#3b1c2a", fg="#8f7d85")
    else:
     status.config(text=f"Комбинация уже выбрана\nКамень,ножницы,бумага",
                      bg="1e3a5f",fg="#93c5fd")

def check():
    global stone
    global scissors
    global paper
    stone.delete(0,tk.END)
    scissors.delete(0,tk.END)
    paper.delete(0,tk.END)
    status.config (text="Выберите комбинацию",command=clicker,bg="#1e3a5f",fg="#93c5fd")


tk.Button(window,text="НАЖМИТЕ НА КНОПКУ",command=clicker,
               bg="#2563eb",fg="black",font=("Times New Roman",14,"bold"), width=35,height=10).pack(pady=15)

tk.Button(window,text="Очистить поля", command=check,
               bg="#334155",fg="black", font=("Times New Roman",14,"bold"),width=35,height=10 ).pack(pady=15)
window.mainloop()
def user_choice():
     choice = ["Камень","ножницы","бумага"]
     return random.choices(choice)
def  computer_choice():
    choice = ["Камень","ножницы","бумага"]
    return random.choices(choice)
def detertime_winner(user_choice,computer_choice):
    if user_choice == computer_choice:
        return "Ничья!"
    if user_choice == "камень" and computer_choice == "ножницы" or user_choice == "ножницы" and computer_choice == "бумага" or user_choice == "бумага" and computer_choice == "камень":
        return "Вы победили!"
    else:
        return "Компьютер победил!"
