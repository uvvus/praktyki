import tkinter as tk
import random
root = tk.Tk()
root.title("Flappy Bird")
root.geometry("400x600")
root.resizable(False, False)
canvas = tk.Canvas(root, width=400, height=600, bg="#70c5ce")
canvas.pack()
bird_size = 20

bird_x = 100
bird_y = 300
bird_velocity = 0
gravity = 0.5
jump_strength = -10

pipe_width = 60
pipe_gap = 150
pipe_speed = 3
pipe_x = 400
top_pipe_height = 200
bottom_pipe_height = 400
game_started = False
game_over = False
after_id = None
score = 0
passed_pipe = False
def start_game(event):
    global game_started
    if not game_started:
        game_started = True
        move_pipes()
        update_bird()
def update_bird():
    global bird_y, bird_velocity, game_over
    if not game_over:
        bird_velocity += gravity
        bird_y += bird_velocity
        canvas.coords(bird, bird_x - bird_size, bird_y - bird_size, bird_x + bird_size, bird_y + bird_size)
        if bird_y > 600 or bird_y < 0:
            end_game()
        elif (pipe_x < bird_x + bird_size < pipe_x + pipe_width) and (bird_y - bird_size < top_pipe_height or bird_y + bird_size > bottom_pipe_height):
            end_game()
        else:
            root.after(20, update_bird)
def move_pipes():
    global pipe_x, top_pipe_height, bottom_pipe_height, game_over, score, passed_pipe
    if not game_over:
        pipe_x -= pipe_speed
        if pipe_x < -pipe_width:
            pipe_x = 400
            top_pipe_height = random.randint(100, 300)
            bottom_pipe_height = top_pipe_height + pipe_gap
            passed_pipe = False
        canvas.coords(top_pipe, pipe_x, 0, pipe_x + pipe_width, top_pipe_height)
        canvas.coords(bottom_pipe, pipe_x, bottom_pipe_height, pipe_x + pipe_width, 600)
        if not passed_pipe and (pipe_x + pipe_width) < bird_x:
            score += 1
            passed_pipe = True
            update_score()
        root.after(20, move_pipes)
def jump(event):
    global bird_velocity, game_started
    if not game_started:
        game_started = True
        try:
            canvas.delete("title")
        except Exception:
            pass
        move_pipes()
        update_bird()

    if not game_over:
        bird_velocity = jump_strength
def end_game():
    global game_over
    game_over = True
    canvas.create_text(200, 300, text="Game Over", fill="red", font=("Helvetica", 32, "bold"), tags=("gameover",))


def restart_game(event=None):
    global game_over, game_started, pipe_x, top_pipe_height, bottom_pipe_height, bird_y, bird_velocity
    try:
        canvas.delete("gameover")
    except Exception:
        pass
    game_over = False
    game_started = False
    bird_velocity = 0
    bird_y = 300
    pipe_x = 400
    top_pipe_height = random.randint(100, 300)
    bottom_pipe_height = top_pipe_height + pipe_gap
    global score, passed_pipe
    score = 0
    passed_pipe = False
    update_score()
    canvas.coords(bird, bird_x - bird_size, bird_y - bird_size, bird_x + bird_size, bird_y + bird_size)
    canvas.coords(top_pipe, pipe_x, 0, pipe_x + pipe_width, top_pipe_height)
    canvas.coords(bottom_pipe, pipe_x, bottom_pipe_height, pipe_x + pipe_width, 600)
    canvas.create_text(200, 300, text="Naciśnij SPACJĘ, aby start", fill="white", font=("Helvetica", 18, "bold"), tags=("ready",))
    root.after(1200, lambda: canvas.delete("ready"))
bird = canvas.create_oval(bird_x - bird_size, bird_y - bird_size, bird_x + bird_size, bird_y + bird_size, fill="yellow")
top_pipe = canvas.create_rectangle(pipe_x, 0, pipe_x + pipe_width, top_pipe_height, fill="green")
bottom_pipe = canvas.create_rectangle(pipe_x, bottom_pipe_height, pipe_x + pipe_width, 600, fill="green")
canvas.create_text(200, 30, text="Flappy Bird", fill="white", font=("Helvetica", 24, "bold"), tags=("title",))
score_text = canvas.create_text(340, 30, text=f"Punkty: {score}", fill="white", font=("Helvetica", 14, "bold"))

def update_score():
    canvas.itemconfigure(score_text, text=f"Punkty: {score}")

root.bind("<space>", jump)
root.bind("<KeyPress-r>", restart_game)
root.bind("<KeyPress-R>", restart_game)
root.mainloop()