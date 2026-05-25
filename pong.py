import tkinter as tk

root = tk.Tk()
root.title("Pong - Jeden gracz")
root.geometry("600x400")
root.resizable(False, False)

canvas = tk.Canvas(root, width=600, height=400, bg="black")
canvas.pack()

paddle_width = 100
paddle_height = 12
ball_size = 16
paddle = canvas.create_rectangle(250, 360, 250 + paddle_width, 360 + paddle_height, fill="white")
ball = canvas.create_oval(292, 320, 292 + ball_size, 320 + ball_size, fill="white")
ball_speed_x = 6
ball_speed_y = -6
paddle_speed = 14
keys_pressed = set()

blocks = []
block_rows = 5
block_cols = 10
block_width = 50
block_height = 20
block_padding = 5
block_offset_x = 25
block_offset_y = 40

for row in range(block_rows):
    color = ["#ef4444", "#f97316", "#fbbf24", "#22c55e", "#3b82f6"][row % 5]
    for col in range(block_cols):
        x1 = block_offset_x + col * (block_width + block_padding)
        y1 = block_offset_y + row * (block_height + block_padding)
        x2 = x1 + block_width
        y2 = y1 + block_height
        blocks.append(canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="white"))

score = 0
score_text = canvas.create_text(520, 20, text=f"Punkty: {score}", fill="white", font=("Helvetica", 14, "bold"))
status_text = canvas.create_text(300, 200, text="Naciśnij SPACJĘ, aby start", fill="white", font=("Helvetica", 18, "bold"))

game_over = False
game_started = False
paused = False


def update_score():
    canvas.itemconfigure(score_text, text=f"Punkty: {score}")


def reset_ball():
    global ball_speed_x, ball_speed_y
    canvas.coords(ball, 292, 320, 292 + ball_size, 320 + ball_size)
    ball_speed_x = 6
    ball_speed_y = -6


def end_game(message):
    global game_over
    game_over = True
    canvas.itemconfigure(status_text, text=message)


def move_ball():
    global ball_speed_x, ball_speed_y, score
    if game_over or not game_started or paused:
        root.after(12, move_ball)
        return

    canvas.move(ball, ball_speed_x, ball_speed_y)
    ball_pos = canvas.coords(ball)
    paddle_pos = canvas.coords(paddle)

    if ball_pos[1] <= 0:
        ball_speed_y = abs(ball_speed_y)
    if ball_pos[2] >= 600:
        ball_speed_x = -abs(ball_speed_x)
    if ball_pos[0] <= 0:
        ball_speed_x = abs(ball_speed_x)

    if ball_pos[3] >= paddle_pos[1] and ball_pos[2] >= paddle_pos[0] and ball_pos[0] <= paddle_pos[2] and ball_pos[3] <= paddle_pos[3] + 10:
        ball_speed_y = -abs(ball_speed_y)
        hit_center = (ball_pos[0] + ball_size / 2) - (paddle_pos[0] + paddle_width / 2)
        ball_speed_x = 4 * (hit_center / (paddle_width / 2))
        if abs(ball_speed_x) < 2:
            ball_speed_x = 2 if ball_speed_x >= 0 else -2

    hit_block = None
    for block in blocks:
        if block is not None:
            block_pos = canvas.coords(block)
            if block_pos and ball_pos[2] >= block_pos[0] and ball_pos[0] <= block_pos[2] and ball_pos[3] >= block_pos[1] and ball_pos[1] <= block_pos[3]:
                hit_block = block
                break

    if hit_block is not None:
        blocks[blocks.index(hit_block)] = None
        canvas.delete(hit_block)
        ball_speed_y = -ball_speed_y
        score += 10
        update_score()
        if all(b is None for b in blocks):
            end_game("Wygrana! Wszystkie bloki zniszczone.")
            return

    if ball_pos[3] >= 400:
        end_game("Koniec gry. Naciśnij R, aby zagrać ponownie.")
        return

    root.after(12, move_ball)


def update_paddle():
    if game_started and not paused and not game_over:
        x1, y1, x2, y2 = canvas.coords(paddle)
        dx = 0
        if any(k in keys_pressed for k in ["Left", "a", "A"]) and not any(k in keys_pressed for k in ["Right", "d", "D"]):
            dx = -paddle_speed
        elif any(k in keys_pressed for k in ["Right", "d", "D"]) and not any(k in keys_pressed for k in ["Left", "a", "A"]):
            dx = paddle_speed
        if dx < 0 and x1 > 0:
            canvas.move(paddle, dx, 0)
        elif dx > 0 and x2 < 600:
            canvas.move(paddle, dx, 0)
    root.after(12, update_paddle)


def move_paddle(event):
    global game_started, paused
    if game_over and event.keysym.lower() == "r":
        restart_game()
        return

    if event.keysym == "space":
        if not game_started:
            game_started = True
            paused = False
            canvas.itemconfigure(status_text, text="")
        elif paused:
            paused = False
            canvas.itemconfigure(status_text, text="")
        return

    if event.keysym.lower() == "p" and game_started and not game_over:
        paused = not paused
        canvas.itemconfigure(status_text, text="PAUZA - naciśnij P, aby wznowić" if paused else "")
        return

    if event.keysym in ["Left", "a", "A", "Right", "d", "D"]:
        keys_pressed.add(event.keysym)


def stop_paddle(event):
    if event.keysym in ["Left", "a", "A", "Right", "d", "D"]:
        keys_pressed.discard(event.keysym)


def restart_game():
    global score, game_over, blocks, game_started, paused
    score = 0
    update_score()
    canvas.itemconfigure(status_text, text="Naciśnij SPACJĘ, aby start")
    game_over = False
    game_started = False
    paused = False
    reset_ball()
    for block in blocks:
        if block is not None:
            canvas.delete(block)
    blocks = []
    for row in range(block_rows):
        color = ["#ef4444", "#f97316", "#fbbf24", "#22c55e", "#3b82f6"][row % 5]
        for col in range(block_cols):
            x1 = block_offset_x + col * (block_width + block_padding)
            y1 = block_offset_y + row * (block_height + block_padding)
            x2 = x1 + block_width
            y2 = y1 + block_height
            blocks.append(canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="white"))
    move_ball()

root.bind("<KeyPress>", move_paddle)
root.bind("<KeyRelease>", stop_paddle)
update_paddle()
move_ball()
root.mainloop()
