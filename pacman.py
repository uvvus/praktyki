import tkinter as tk
import random
import os
import sys

root = tk.Tk()
root.title("Pacman")
root.geometry("400x400")
CELL_SIZE = 20
canvas = tk.Canvas(root, width=400, height=400, bg="black")
canvas.pack()

level_map = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1],
    [1,0,1,1,1,0,0,1,0,1,1,1,0,1,0,1,1,1,0,1],
    [1,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,1],
    [1,0,1,0,1,1,1,1,1,1,0,1,1,1,1,1,0,1,0,1],
    [1,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1],
    [1,0,1,1,1,1,0,1,0,1,1,1,0,1,0,1,1,1,0,1],
    [1,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,1],
    [1,1,1,1,0,1,1,1,1,1,0,1,1,1,1,1,0,1,0,1],
    [1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,1],
    [1,0,1,1,1,1,1,1,0,1,1,1,1,1,1,1,0,1,0,1],
    [1,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1],
    [1,0,1,1,1,1,0,1,0,1,1,1,0,1,0,1,1,1,0,1],
    [1,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,1],
    [1,1,1,1,0,1,1,1,1,1,0,1,1,1,1,1,0,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1],
    [1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]

pacman_size = 6
pacman_x = CELL_SIZE + CELL_SIZE // 2
pacman_y = CELL_SIZE + CELL_SIZE // 2
pacman = canvas.create_oval(
    pacman_x - pacman_size,
    pacman_y - pacman_size,
    pacman_x + pacman_size,
    pacman_y + pacman_size,
    fill="yellow",
    outline="yellow"
)

score = 0
score_text = canvas.create_text(200, 12, text=f"Punkty: {score}", fill="white", font=("Helvetica", 16, "bold"))

walls = []
dots = {}
ghosts = []
ghost_size = 6

pacman_after_id = None
ghost_after_id = None

game_over = False

movement_vectors = {
    "Left": (-1, 0),
    "Right": (1, 0),
    "Up": (0, -1),
    "Down": (0, 1),
}

direction = None
keys_pressed = set()


def update_score():
    canvas.itemconfigure(score_text, text=f"Punkty: {score}")


def cell_at(x, y):
    if x < 0 or y < 0 or x >= CELL_SIZE * len(level_map[0]) or y >= CELL_SIZE * len(level_map):
        return 1
    return level_map[int(y // CELL_SIZE)][int(x // CELL_SIZE)]


def collides_wall(cx, cy):
    # check center plus side midpoints to allow smoother passage near walls
    if cell_at(cx, cy) == 1:
        return True
    for dx, dy in [(-pacman_size + 2, 0), (pacman_size - 2, 0), (0, -pacman_size + 2), (0, pacman_size - 2)]:
        if cell_at(cx + dx, cy + dy) == 1:
            return True
    return False


def collect_dot():
    global score
    row = int(pacman_y // CELL_SIZE)
    col = int(pacman_x // CELL_SIZE)
    if (row, col) in dots:
        canvas.delete(dots.pop((row, col)))
        score += 10
        update_score()
        if not dots:
            win_game()


def win_game():
    global game_over
    if not game_over:
        game_over = True
        canvas.create_text(200, 180, text="WYGRANA!", fill="yellow", font=("Helvetica", 24, "bold"))
        canvas.create_text(200, 210, text="Naciśnij R, aby zrestartować", fill="white", font=("Helvetica", 12))


def create_ghosts():
    starting_positions = [
        (1, 18),
        (18, 1),
        (18, 18),
    ]
    for row, col in starting_positions:
        x = col * CELL_SIZE + CELL_SIZE // 2
        y = row * CELL_SIZE + CELL_SIZE // 2
        ghost = canvas.create_oval(
            x - ghost_size,
            y - ghost_size,
            x + ghost_size,
            y + ghost_size,
            fill="red",
            outline="darkred"
        )
        ghosts.append({"obj": ghost, "x": x, "y": y, "dir": random.choice(list(movement_vectors.keys()))})


def ghost_can_move(x, y):
    return not collides_wall(x, y)


def choose_ghost_direction(current_dir, x, y):
    possible = []
    for direction_name, (dx, dy) in movement_vectors.items():
        if direction_name == current_dir:
            continue
        if ghost_can_move(x + dx, y + dy):
            possible.append(direction_name)
    if possible:
        return random.choice(possible)
    return current_dir


def end_game():
    global game_over
    if not game_over:
        game_over = True
        canvas.create_text(200, 180, text="GAME OVER", fill="white", font=("Helvetica", 24, "bold"))
        canvas.create_text(200, 210, text="Naciśnij R, aby zrestartować", fill="white", font=("Helvetica", 12))


def move_ghosts():
    global ghost_after_id
    if game_over:
        return
    for ghost in ghosts:
        dx, dy = movement_vectors[ghost["dir"]]
        next_x = ghost["x"] + dx
        next_y = ghost["y"] + dy
        if not ghost_can_move(next_x, next_y):
            ghost["dir"] = choose_ghost_direction(ghost["dir"], ghost["x"], ghost["y"])
            dx, dy = movement_vectors[ghost["dir"]]
            next_x = ghost["x"] + dx
            next_y = ghost["y"] + dy
        if ghost_can_move(next_x, next_y):
            canvas.move(ghost["obj"], dx, dy)
            ghost["x"] = next_x
            ghost["y"] = next_y
        if abs(pacman_x - ghost["x"]) < pacman_size + ghost_size and abs(pacman_y - ghost["y"]) < pacman_size + ghost_size:
            end_game()
    ghost_after_id = root.after(40, move_ghosts)


def draw_map():
    for row_index, row in enumerate(level_map):
        for col_index, cell in enumerate(row):
            x1 = col_index * CELL_SIZE
            y1 = row_index * CELL_SIZE
            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE
            if cell == 1:
                walls.append(canvas.create_rectangle(x1, y1, x2, y2, fill="blue", outline="navy"))
            else:
                dot = canvas.create_oval(
                    x1 + CELL_SIZE // 2 - 3,
                    y1 + CELL_SIZE // 2 - 3,
                    x1 + CELL_SIZE // 2 + 3,
                    y1 + CELL_SIZE // 2 + 3,
                    fill="white",
                    outline="white"
                )
                dots[(row_index, col_index)] = dot


def update_direction():
    global direction
    if "Left" in keys_pressed:
        direction = "Left"
    elif "Right" in keys_pressed:
        direction = "Right"
    elif "Up" in keys_pressed:
        direction = "Up"
    elif "Down" in keys_pressed:
        direction = "Down"
    else:
        direction = None


def move_pacman_tick():
    global pacman_x, pacman_y, pacman_after_id
    if game_over:
        return
    if direction is not None:
        dx, dy = movement_vectors[direction]
        next_x = pacman_x + dx
        next_y = pacman_y + dy
        if not collides_wall(next_x, next_y):
            canvas.move(pacman, dx, dy)
            pacman_x = next_x
            pacman_y = next_y
            collect_dot()
            for ghost in ghosts:
                if abs(pacman_x - ghost["x"]) < pacman_size + ghost_size and abs(pacman_y - ghost["y"]) < pacman_size + ghost_size:
                    end_game()
    pacman_after_id = root.after(8, move_pacman_tick)


def reset_game():
    global game_over, score, pacman_x, pacman_y, pacman, score_text, direction, keys_pressed, walls, dots, ghosts, pacman_after_id, ghost_after_id
    if pacman_after_id:
        root.after_cancel(pacman_after_id)
    if ghost_after_id:
        root.after_cancel(ghost_after_id)
    game_over = False
    score = 0
    direction = None
    keys_pressed = set()
    walls.clear()
    dots.clear()
    ghosts.clear()
    canvas.delete("all")
    draw_map()
    score_text = canvas.create_text(200, 12, text=f"Punkty: {score}", fill="white", font=("Helvetica", 16, "bold"))
    pacman_x = CELL_SIZE + CELL_SIZE // 2
    pacman_y = CELL_SIZE + CELL_SIZE // 2
    pacman = canvas.create_oval(
        pacman_x - pacman_size,
        pacman_y - pacman_size,
        pacman_x + pacman_size,
        pacman_y + pacman_size,
        fill="yellow",
        outline="yellow"
    )
    canvas.tag_raise(score_text)
    create_ghosts()
    move_pacman_tick()
    move_ghosts()


def restart_game(event=None):
    if game_over:
        reset_game()


def key_press(event):
    if event.keysym in movement_vectors:
        keys_pressed.add(event.keysym)
        update_direction()


def key_release(event):
    if event.keysym in movement_vectors:
        keys_pressed.discard(event.keysym)
        update_direction()


draw_map()
canvas.tag_raise(score_text)
create_ghosts()
move_pacman_tick()
move_ghosts()
root.bind("<KeyPress>", key_press)
root.bind("<KeyRelease>", key_release)
root.bind("<KeyPress-r>", restart_game)
root.bind("<KeyPress-R>", restart_game)
root.mainloop()
