import tkinter as tk
import numpy as np
from tensorflow.keras.models import load_model

# ---------------- ANN ---------------- #
model = load_model("rps_ann_model.keras")

MOVES = ["Rock", "Paper", "Scissors"]
MAX_SCORE = 10   # 🔥 Winning score

def counter_move(predicted_player_move):
    return (predicted_player_move + 1) % 3

# Game state
history = [0, 1, 2]
player_score = 0
ai_score = 0

# ---------------- Logic ---------------- #

def ai_predict(hist):
    x = np.array(hist).reshape(1, 3)
    return int(np.argmax(model.predict(x, verbose=0)))

def decide_winner(player, ai):
    global player_score, ai_score
    if player == ai:
        return "Draw 🤝", "#38bdf8"
    elif (player == 0 and ai == 2) or \
         (player == 1 and ai == 0) or \
         (player == 2 and ai == 1):
        player_score += 1
        return "You Win 🎉", "#4ade80"
    else:
        ai_score += 1
        return "AI Wins 🤖", "#f87171"

def check_game_over():
    if player_score >= MAX_SCORE:
        result_label.config(text="🏆 PLAYER WINS THE GAME!", fg="#22c55e")
        root.after(2000, reset_game)
        return True

    if ai_score >= MAX_SCORE:
        result_label.config(text="🤖 AI WINS THE GAME!", fg="#ef4444")
        root.after(2000, reset_game)
        return True

    return False

def play(player_move):
    global history

    # ANN predicts player's next move
    predicted_player_move = ai_predict(history)

    # AI counters prediction (80% smart, 20% random)
    if np.random.rand() < 0.8:
        ai_move = counter_move(predicted_player_move)
    else:
        ai_move = np.random.randint(0, 3)

    result, color = decide_winner(player_move, ai_move)

    ai_label.config(text=f"AI Move: {MOVES[ai_move]}")
    result_label.config(text=result, fg=color)
    score_label.config(text=f"Player: {player_score}   |   AI: {ai_score}")

    history.pop(0)
    history.append(player_move)

    # 🔥 Check for overall winner
    check_game_over()

def reset_game():
    global history, player_score, ai_score
    history = [0, 1, 2]
    player_score = 0
    ai_score = 0

    ai_label.config(text="AI Move: -")
    result_label.config(text="New Game Started 🎮", fg="#facc15")
    score_label.config(text="Player: 0   |   AI: 0")

# ---------------- Hover ---------------- #

def hover(btn, hover_color):
    default = btn["bg"]
    btn.bind("<Enter>", lambda e: btn.config(bg=hover_color))
    btn.bind("<Leave>", lambda e: btn.config(bg=default))

# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Rock–Paper–Scissors | ANN")
root.geometry("960x640")
root.configure(bg="#0f1023")
root.resizable(False, False)

# Header
tk.Label(
    root, text="Rock–Paper–Scissors",
    font=("Segoe UI", 34, "bold"),
    fg="#22d3ee", bg="#0f1023"
).pack(pady=(25, 5))

tk.Label(
    root, text="Artificial Neural Network Powered Game",
    font=("Segoe UI", 15),
    fg="#c7d2fe", bg="#0f1023"
).pack(pady=(0, 20))

# Main Card
card = tk.Frame(root, bg="#1b1f3b")
card.pack(padx=60, pady=10, fill="both", expand=True)

# Buttons
btn_frame = tk.Frame(card, bg="#1b1f3b")
btn_frame.pack(pady=25)

def create_btn(text, color, hover_color, cmd, col):
    b = tk.Button(
        btn_frame, text=text,
        font=("Segoe UI", 18, "bold"),
        fg="white", bg=color,
        width=12, height=2,
        bd=0, cursor="hand2",
        command=cmd
    )
    b.grid(row=0, column=col, padx=30)
    hover(b, hover_color)

create_btn("🪨 Rock", "#7c3aed", "#8b5cf6", lambda: play(0), 0)
create_btn("📄 Paper", "#2563eb", "#3b82f6", lambda: play(1), 1)
create_btn("✂️ Scissors", "#059669", "#34d399", lambda: play(2), 2)

# Result Card
result_card = tk.Frame(card, bg="#020617")
result_card.pack(pady=20, ipadx=50, ipady=30)

ai_label = tk.Label(
    result_card, text="AI Move: -",
    font=("Segoe UI", 18),
    fg="#e5e7eb", bg="#020617"
)
ai_label.pack(pady=8)

result_label = tk.Label(
    result_card, text="Make your move",
    font=("Segoe UI", 26, "bold"),
    fg="#facc15", bg="#020617"
)
result_label.pack(pady=12)

score_label = tk.Label(
    result_card, text="Player: 0   |   AI: 0",
    font=("Segoe UI", 15),
    fg="#a5b4fc", bg="#020617"
)
score_label.pack(pady=6)

# Clear Button
clear_frame = tk.Frame(card, bg="#1b1f3b")
clear_frame.pack(pady=15)

clear_btn = tk.Button(
    clear_frame,
    text="🔄 Clear / Reset Game",
    font=("Segoe UI", 15, "bold"),
    fg="white",
    bg="#475569",
    width=22,
    height=1,
    bd=0,
    cursor="hand2",
    command=reset_game
)
clear_btn.pack()
hover(clear_btn, "#64748b")

# Footer
tk.Label(
    root,
    text="ANN predicts user patterns • MCA Mini Project",
    font=("Segoe UI", 11),
    fg="#94a3b8",
    bg="#0f1023"
).pack(side="bottom", pady=12)

root.mainloop()
