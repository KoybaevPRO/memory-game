import random
import tkinter as tk
from pathlib import Path

win = tk.Tk()
win.title("Найди пару")
win.geometry("500x560")

folder = Path(__file__).parent

names = ["ball.png", "ball2.png", "ball3.png", "ball4.png",
         "ball5.png", "ball6.png", "ball7.png", "snowflake.png"]
pictures = []
for name in names:
    picture = tk.PhotoImage(file=folder / "images" / name)
    pictures.append(picture)

back = tk.PhotoImage(width=100, height=100)
back.put("#1f6feb", to=(0, 0, 100, 100))

cards = []
for i in range(8):
    cards.append(i)
    cards.append(i)
random.shuffle(cards)

buttons = []
open_cards = []
pairs_left = 8
moves = 0
max_moves = 18
game_over = False


def finish(text):
    global game_over
    game_over = True
    win.title(text)


def flip(event):
    global pairs_left, moves
    button = event.widget
    number = buttons.index(button)

    if game_over or len(open_cards) == 2 or number in open_cards:
        return

    button["image"] = pictures[cards[number]]
    open_cards.append(number)

    if len(open_cards) == 2:
        moves += 1
        a, b = open_cards
        if cards[a] == cards[b]:
            pairs_left -= 1
            buttons[a].unbind("<Button-1>")
            buttons[b].unbind("<Button-1>")
            open_cards.clear()
        else:
            win.after(700, close)

        if pairs_left == 0:
            finish("Победа!")
        elif moves >= max_moves:
            finish("Ходы закончились")
        else:
            win.title(f"Ходы: {moves} из {max_moves}")


def close():
    for number in open_cards:
        buttons[number]["image"] = back
    open_cards.clear()


def restart():
    global pairs_left, moves, game_over
    random.shuffle(cards)
    pairs_left = 8
    moves = 0
    game_over = False
    open_cards.clear()
    for i in range(16):
        buttons[i]["image"] = back
        buttons[i].bind("<Button-1>", flip)
    win.title("Найди пару")


for row in range(4):
    for col in range(4):
        button = tk.Button(win, image=back, width=100, height=100)
        button.bind("<Button-1>", flip)
        button.grid(row=row, column=col, padx=5, pady=5)
        buttons.append(button)

restart_button = tk.Button(win, text="Начать заново", command=restart)
restart_button.grid(row=4, column=0, columnspan=4, pady=10)

win.mainloop()