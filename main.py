from tkinter import *
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
TICK = ""
timer = None
# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    window.after_cancel(timer)
    label_1.config(text="Timer")
    global TICK
    TICK = ""
    canvas.itemconfig(timer_text, text=f"00:00")
    label_2.config(text=TICK)
    global rep
    rep = 0

# ---------------------------- TIMER MECHANISM ------------------------------- #
rep = 0
work_reps = 0
def change_count_down():
    global rep
    global work_reps
    if rep % 2 == 0:
        count_down(WORK_MIN*60)
        label_1.config(text="Work")
        work_reps += 1
    elif rep == 7:
        count_down(LONG_BREAK_MIN*60)
        label_1.config(text="Long Break")
    else:
        count_down(SHORT_BREAK_MIN*60)
        label_1.config(text="Short Break")
    rep += 1
    if rep >= 8:
        rep = 0
        work_reps = 0
        global TICK
        TICK = ""

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    minutes = count // 60
    seconds = count % 60
    if minutes < 10:
        minutes = "0" + str(minutes)
    if seconds < 10:
        seconds = "0" + str(seconds)
    canvas.itemconfig(timer_text, text=f"{minutes}:{seconds}")
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count-1)
    else:
        change_count_down()
        global TICK
        TICK += "✓"
        label_2.config(text=TICK)
# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)

canvas = Canvas(height=224, width=200, bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=tomato_img)
timer_text = canvas.create_text(100, 132, text="00:00",fill="white", font=(FONT_NAME, 34, "bold"))
canvas.grid(column=1, row=1)

label_1 = Label(text="Timer", font=(FONT_NAME, 34, "bold"), fg=GREEN, bg=YELLOW)
label_1.grid(column=1, row=0)

start_btn = Button(text="start", command=change_count_down)
start_btn.grid(column=0, row=2)

end_btn = Button(text="end", command=reset_timer)
end_btn.grid(column=2, row=2)

label_2 = Label(text=TICK, font=(FONT_NAME, 20, "bold"), fg=GREEN, bg=YELLOW)
label_2.grid(column=1, row=3)

window.mainloop()