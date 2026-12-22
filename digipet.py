
import tkinter as tk
import random
import json
import os
import math

# ==========================================
# 🐸 DESKTOP BUDDY 3.0
# KEYBOARD CHAOS EDITION
# ==========================================

SAVE_FILE = "pet_data.json"

root = tk.Tk()
root.title("BUBBLE")
root.geometry("240x240+300+200")
root.overrideredirect(True)
root.attributes("-topmost", True)

BG = "#ff00ff"
GREEN = "#83e69b"
DARK = "#278c57"
WHITE = "#ffffff"
PINK = "#ff91bd"
YELLOW = "#ffe28a"

try:
    root.configure(bg=BG)
    root.wm_attributes("-transparentcolor", BG)
except tk.TclError:
    root.configure(bg="#171725")

# ==========================================
# PET DATA
# ==========================================

pet = {
    "hunger": 80,
    "happiness": 80,
    "energy": 80,
    "points": 0,
    "name": "BUBBLE",
    "petted": 0,
    "ignored": 0
}

if os.path.exists(SAVE_FILE):
    try:
        with open(SAVE_FILE, "r") as f:
            pet.update(json.load(f))
    except (OSError, ValueError):
        pass

def save():
    try:
        with open(SAVE_FILE, "w") as f:
            json.dump(pet, f, indent=4)
    except OSError:
        pass

def clamp():
    for key in ["hunger", "happiness", "energy"]:
        pet[key] = max(0, min(100, pet[key]))

# ==========================================
# CANVAS
# ==========================================

canvas = tk.Canvas(
    root,
    width=240,
    height=240,
    bg=BG,
    highlightthickness=0
)
canvas.pack(fill="both", expand=True)

speech = tk.Label(
    root,
    text="HELLO HUMAN!!",
    bg="#29293d",
    fg=PINK,
    font=("Arial", 9, "bold"),
    padx=8,
    pady=5
)
speech.place(x=120, y=12, anchor="center")

# ==========================================
# TALKING SYSTEM
# ==========================================

def talk(message=None):

    messages = [
        "GIVE ME CHEESE.",
        "I OWN THIS COMPUTER.",
        "RIBBITTTTT.",
        "I HAVE NO THOUGHTS. ONLY VIBES.",
        "YOU LOOK LIKE YOU NEED A NAP.",
        "I AM THE MAIN CHARACTER.",
        "I DEMAND A PROMOTION.",
        "WHY IS EVERYTHING SO RECTANGULAR?",
        "I SAW YOU OPEN 47 TABS.",
        "I'M WATCHING YOU. RESPECTFULLY.",
        "I HAVE A VERY IMPORTANT MEETING.",
        "YOU ARE MY FAVOURITE HUMAN.",
        "FEED ME OR FACE CONSEQUENCES.",
        "I AM 100% FROG. TRUST ME.",
        "MY LAWYER WILL CONTACT YOU.",
        "I AM CURRENTLY DOWNLOADING BRAINCELLS.",
        "YOUR KEYBOARD LOOKS DELICIOUS."
    ]

    if message is None:
        message = random.choice(messages)

    speech.config(text=message)

# ==========================================
# DRAW FROG
# ==========================================

frame = 0
pet_x = 120
pet_y = 135
current_mood = "normal"

def draw_pet():

    canvas.delete("pet")

    bounce = math.sin(frame / 5) * 5
    x = pet_x
    y = pet_y + bounce

    if pet["points"] >= 100:
        body_color = "#b88cff"
        accessory = "👑"

    elif pet["points"] >= 50:
        body_color = "#ffb86c"
        accessory = "⭐"

    else:
        body_color = GREEN
        accessory = ""

    canvas.create_oval(
        x-65, y+42, x+65, y+57,
        fill="#777777",
        outline="",
        tags="pet"
    )

    canvas.create_oval(
        x-55, y+15, x-10, y+55,
        fill=body_color,
        outline=DARK,
        width=3,
        tags="pet"
    )

    canvas.create_oval(
        x+10, y+15, x+55, y+55,
        fill=body_color,
        outline=DARK,
        width=3,
        tags="pet"
    )

    canvas.create_oval(
        x-70, y-65, x+70, y+45,
        fill=body_color,
        outline=DARK,
        width=4,
        tags="pet"
    )

    canvas.create_oval(
        x-55, y-90, x-10, y-35,
        fill=body_color,
        outline=DARK,
        width=3,
        tags="pet"
    )

    canvas.create_oval(
        x+10, y-90, x+55, y-35,
        fill=body_color,
        outline=DARK,
        width=3,
        tags="pet"
    )

    if current_mood == "sleepy":

        for eye_x in [x-32, x+32]:
            canvas.create_line(
                eye_x-10, y-60,
                eye_x+10, y-60,
                fill="#172725",
                width=4,
                tags="pet"
            )

        canvas.create_text(
            x+70, y-75,
            text="Zzz...",
            fill="#a8baff",
            font=("Arial", 13, "bold"),
            tags="pet"
        )

    elif current_mood == "angry":

        for eye_x in [x-32, x+32]:

            canvas.create_oval(
                eye_x-7, y-68,
                eye_x+7, y-52,
                fill="#172725",
                tags="pet"
            )

            canvas.create_line(
                eye_x-12, y-77,
                eye_x+12, y-70,
                fill="#172725",
                width=4,
                tags="pet"
            )

    else:

        for eye_x in [x-32, x+32]:

            canvas.create_oval(
                eye_x-8, y-68,
                eye_x+8, y-52,
                fill="#172725",
                tags="pet"
            )

            canvas.create_oval(
                eye_x-5, y-66,
                eye_x, y-61,
                fill=WHITE,
                tags="pet"
            )

    # Cheeks
    for cheek_x in [x-55, x+35]:

        canvas.create_oval(
            cheek_x, y-30,
            cheek_x+22, y-18,
            fill=PINK,
            outline="",
            tags="pet"
        )

    # Mouth
    if current_mood == "angry":

        canvas.create_line(
            x-12, y-10,
            x+12, y-10,
            fill="#172725",
            width=4,
            tags="pet"
        )

    else:

        canvas.create_arc(
            x-18, y-25,
            x+18, y+5,
            start=180,
            extent=180,
            style="arc",
            outline="#172725",
            width=3,
            tags="pet"
        )

    if accessory:

        canvas.create_text(
            x, y-105,
            text=accessory,
            font=("Arial", 20),
            tags="pet"
        )

    canvas.create_text(
        x, y+68,
        text=pet["name"],
        fill=WHITE,
        font=("Arial", 10, "bold"),
        tags="pet"
    )

# ==========================================
# PET ACTIONS
# ==========================================

def feed():

    pet["hunger"] += 25
    pet["happiness"] += 8
    pet["points"] += 2

    clamp()

    talk(random.choice([
        "MMMMMM. DELICIOUS.",
        "I WOULD DIE FOR PIZZA.",
        "YOU ARE MY FOOD PROVIDER.",
        "NOM NOM NOM."
    ]))

    update()

def play():

    if pet["energy"] < 15:
        talk("I AM TOO TIRED. LEAVE ME ALONE.")
        return

    pet["happiness"] += 25
    pet["energy"] -= 15
    pet["hunger"] -= 10
    pet["points"] += 5

    clamp()

    talk(random.choice([
        "WHEEEEEEEEE!",
        "I AM SPEED.",
        "YOU CANNOT DEFEAT ME.",
        "BEST DAY EVER."
    ]))

    update()

def sleep():

    pet["energy"] += 35
    pet["hunger"] -= 5

    clamp()

    talk("GOODNIGHT HUMAN. ZZZ...")
    update()

def pet_frog():

    pet["happiness"] += 12
    pet["petted"] += 1
    pet["points"] += 1

    clamp()

    talk(random.choice([
        "HEHEHE THAT TICKLES.",
        "MORE HEADPATS.",
        "I LIKE YOU. MAYBE.",
        "YOU ARE ACCEPTABLE."
    ]))

    update()

def change_destination():

    choose_destination()
    talk("WHEEEE! NEW DESTINATION!")

# ==========================================
# MINI GAME
# ==========================================

def mini_game():

    number = random.randint(1, 5)

    game = tk.Toplevel(root)
    game.title("FROG GAMBLING")
    game.geometry("300x230")
    game.configure(bg="#171725")
    game.attributes("-topmost", True)

    tk.Label(
        game,
        text="🎲 GUESS THE NUMBER",
        font=("Arial", 14, "bold"),
        fg=GREEN,
        bg="#171725"
    ).pack(pady=15)

    tk.Label(
        game,
        text="I'm thinking of a number from 1 to 5!",
        fg=WHITE,
        bg="#171725"
    ).pack(pady=5)

    entry = tk.Entry(
        game,
        font=("Arial", 15),
        justify="center",
        width=5
    )

    entry.pack(pady=10)

    result = tk.Label(
        game,
        text="WIN POINTS. MAKE FROG PROUD.",
        fg=PINK,
        bg="#171725"
    )

    result.pack(pady=5)

    played = False

    def guess():

        nonlocal played

        if played:
            result.config(text="GAME OVER. CLOSE THIS WINDOW.")
            return

        try:
            answer = int(entry.get())
        except ValueError:
            result.config(text="ENTER A NUMBER, GENIUS.")
            return

        played = True

        if answer == number:

            pet["points"] += 15
            pet["happiness"] += 15

            result.config(text="YOU WON!! +15 POINTS!")

        else:

            pet["happiness"] -= 5

            result.config(text=f"WRONG. IT WAS {number}. LOL.")

        clamp()
        update()

    tk.Button(
        game,
        text="GUESS!",
        command=guess,
        bg=GREEN,
        fg="#171725",
        font=("Arial", 10, "bold")
    ).pack(pady=8)

# ==========================================
# STATISTICS
# ==========================================

def show_stats():

    stats = tk.Toplevel(root)
    stats.title("FROG STATUS")
    stats.geometry("280x300")
    stats.configure(bg="#171725")
    stats.attributes("-topmost", True)

    tk.Label(
        stats,
        text="🐸 BUBBLE'S STATUS",
        font=("Arial", 14, "bold"),
        bg="#171725",
        fg=GREEN
    ).pack(pady=15)

    info = [
        f"🍕 Hunger: {pet['hunger']}%",
        f"💖 Happiness: {pet['happiness']}%",
        f"⚡ Energy: {pet['energy']}%",
        f"⭐ Chaos points: {pet['points']}",
        f"💗 Headpats: {pet['petted']}",
        f"💀 Times ignored: {pet['ignored']}"
    ]

    for item in info:

        tk.Label(
            stats,
            text=item,
            font=("Arial", 10),
            bg="#171725",
            fg=WHITE
        ).pack(pady=5)

    tk.Button(
        stats,
        text="CLOSE",
        command=stats.destroy,
        bg=PINK
    ).pack(pady=10)

# ==========================================
# KEYBOARD CONTROLS
# ==========================================

def keyboard_action(event):

    key = event.keysym.lower()

    if key == "f":
        feed()

    elif key == "p":
        pet_frog()

    elif key == "g":
        play()

    elif key == "s":
        sleep()

    elif key == "m":
        mini_game()

    elif key == "i":
        show_stats()

    elif key == "t":
        talk()

    elif key == "c":
        change_destination()

    elif key == "h":
        show_controls()

    elif key == "escape":
        close_app()

root.bind_all("<KeyPress>", keyboard_action)

# ==========================================
# KEYBOARD GUIDE
# ==========================================

def show_controls():

    controls = tk.Toplevel(root)
    controls.title("BUBBLE CONTROLS")
    controls.geometry("280x360")
    controls.configure(bg="#171725")
    controls.attributes("-topmost", True)

    tk.Label(
        controls,
        text="🐸 BUBBLE CONTROLS",
        font=("Arial", 14, "bold"),
        fg=GREEN,
        bg="#171725"
    ).pack(pady=15)

    keys = [
        "F  - Feed Bubble 🍕",
        "P  - Give headpats 💖",
        "G  - Play 🎮",
        "S  - Sleep 😴",
        "M  - Mini-game 🎲",
        "I  - Statistics 📊",
        "T  - Make Bubble talk 💬",
        "C  - Change destination 🎯",
        "H  - Show controls ❓",
        "ESC - Close Bubble ✖"
    ]

    for item in keys:

        tk.Label(
            controls,
            text=item,
            font=("Arial", 10),
            fg=WHITE,
            bg="#171725",
            anchor="w"
        ).pack(fill="x", padx=25, pady=5)

    tk.Button(
        controls,
        text="CLOSE",
        command=controls.destroy,
        bg=PINK
    ).pack(pady=10)

# ==========================================
# DRAGGING
# ==========================================

dragging = False
drag_offset_x = 0
drag_offset_y = 0

def start_drag(event):

    global dragging, drag_offset_x, drag_offset_y

    dragging = True

    drag_offset_x = event.x_root - root.winfo_x()
    drag_offset_y = event.y_root - root.winfo_y()

def move_drag(event):

    if dragging:

        root.geometry(
            f"+{event.x_root-drag_offset_x}"
            f"+{event.y_root-drag_offset_y}"
        )

def stop_drag(event):

    global dragging
    dragging = False

canvas.bind("<ButtonPress-1>", start_drag)
canvas.bind("<B1-Motion>", move_drag)
canvas.bind("<ButtonRelease-1>", stop_drag)

# ==========================================
# WANDERING
# ==========================================

target_x = 300
target_y = 200

def choose_destination():

    global target_x, target_y

    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()

    target_x = random.randint(30, max(30, screen_w-260))
    target_y = random.randint(30, max(30, screen_h-260))

def animate():

    global frame, current_mood

    frame += 1

    if not dragging:

        current_x = root.winfo_x()
        current_y = root.winfo_y()

        dx = target_x - current_x
        dy = target_y - current_y

        distance = math.sqrt(dx*dx + dy*dy)

        if distance > 10:

            speed = 1.5

            root.geometry(
                f"+{int(current_x + dx/distance*speed)}"
                f"+{int(current_y + dy/distance*speed)}"
            )

        elif random.random() < 0.015:

            choose_destination()

    if pet["energy"] < 20:
        current_mood = "sleepy"

    elif pet["happiness"] < 20:
        current_mood = "sad"

    elif pet["hunger"] < 20:
        current_mood = "angry"

    else:
        current_mood = "normal"

    draw_pet()

    root.after(60, animate)

# ==========================================
# RANDOM CHAOS
# ==========================================

def chaos():

    events = [
        "I HAVE DECIDED TO BECOME A CEO.",
        "THE FLOOR IS MADE OF FLOOR.",
        "I AM A FROG WITH DREAMS.",
        "DO YOU HAVE ANY SNACKS?",
        "I THINK I SAW A GHOST.",
        "I AM DOWNLOADING BRAINCELLS.",
        "WHY IS YOUR MOUSE RUNNING AWAY?",
        "I AM TOO CUTE TO PAY TAXES.",
        "THIS IS MY HOUSE NOW.",
        "RIBBIT RIBBIT RIBBIT."
    ]

    if random.random() < 0.35:
        talk(random.choice(events))

    root.after(random.randint(12000, 25000), chaos)

# ==========================================
# NEEDS SYSTEM
# ==========================================

def life_cycle():

    pet["hunger"] -= 2
    pet["energy"] -= 1

    if random.random() < 0.4:
        pet["happiness"] -= 2

    clamp()

    if pet["hunger"] < 20:
        talk("FEED ME BEFORE I EAT YOUR KEYBOARD.")

    elif pet["energy"] < 20:
        talk("I NEED SLEEP. IMMEDIATELY.")

    update()

    root.after(30000, life_cycle)

# ==========================================
# UPDATE AND SAVE
# ==========================================

def update():

    clamp()
    save()

# ==========================================
# CLOSE
# ==========================================

def close_app():

    save()
    root.destroy()

# ==========================================
# START GAME
# ==========================================

choose_destination()
update()

animate()

root.after(30000, life_cycle)
root.after(12000, chaos)

root.mainloop()
