import random
import csv

moves = [0, 1, 2]  # Rock, Paper, Scissors
data = []

# Generate 2000 samples
for _ in range(2000):
    m1 = random.choice(moves)
    m2 = random.choice(moves)
    m3 = random.choice(moves)

    # Simulate a simple pattern
    if m1 == m2:
        next_move = m1
    else:
        next_move = random.choice(moves)

    data.append([m1, m2, m3, next_move])

# Save to CSV
with open("rps_dataset.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["move1", "move2", "move3", "next_move"])
    writer.writerows(data)

print("Dataset created successfully!")
