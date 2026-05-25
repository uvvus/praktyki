import tkinter as tk

root = tk.Tk()
root.title("Pong")
root.geometry("600x400")
root.resizable(False, False)
canvas = tk.Canvas(root, width=600, height=400, bg="black")
canvas.pack()
paddle_width = 10
paddle_height = 80
ball_size = 20
paddle1 = canvas.create_rectangle(30, 160, 30 + paddle_width, 160 + paddle_height, fill="white")
paddle2 = canvas.create_rectangle(560, 160, 560 + paddle_width, 160 + paddle_height, fill="white")
ball = canvas.create_oval(290, 190, 290 + ball_size, 190 + ball_size, fill="white")
ball_speed_x = 3 
ball_speed_y = 3
def move_ball():
    global ball_speed_x, ball_speed_y
    canvas.move(ball, ball_speed_x, ball_speed_y)
    ball_pos = canvas.coords(ball)
    if ball_pos[1] <= 0 or ball_pos[3] >= 400:
        ball_speed_y = -ball_speed_y
    if (ball_pos[0] <= 40 and canvas.coords(paddle1)[1] < ball_pos[3] and canvas.coords(paddle1)[3] > ball_pos[1]) or (ball_pos[2] >= 560 and canvas.coords(paddle2)[1] < ball_pos[3] and canvas.coords(paddle2)[3] > ball_pos[1]):
        ball_speed_x = -ball_speed_x
    if ball_pos[0] <= 0 or ball_pos[2] >= 600:
        canvas.coords(ball, 290, 190, 290 + ball_size, 190 + ball_size)
        ball_speed_x = -ball_speed_x
    root.after(20, move_ball)
def move_paddle1(event):
    if event.keysym == "w" and canvas.coords(paddle1)[1] > 0:
        canvas.move(paddle1, 0, -20)
    elif event.keysym == "s" and canvas.coords(paddle1)[3] < 400:
        canvas.move(paddle1, 0, 20)

def move_paddle2(event):
    if event.keysym == "Up" and canvas.coords(paddle2)[1] > 0:
        canvas.move(paddle2, 0, -20)
    elif event.keysym == "Down" and canvas.coords(paddle2)[3] < 400:
        canvas.move(paddle2, 0, 20)

root.bind("<KeyPress-w>", move_paddle1)
root.bind("<KeyPress-s>", move_paddle1)
root.bind("<KeyPress-Up>", move_paddle2)
root.bind("<KeyPress-Down>", move_paddle2)

move_ball()
root.mainloop()
