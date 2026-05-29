  # ===================================================
# BAT ALGORITHM - 2D SWARM SIMULATION
# ===================================================

import random
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from IPython.display import HTML

# ===================================================
# USER INPUT
# ===================================================
NUM_BATS = int(input("Enter the number of bats: "))

if NUM_BATS <= 0:
    print("The number of bats must be greater than 0.")
    exit()

# ===================================================
# WORLD SETTINGS
# ===================================================
WORLD_SIZE = 100

# Target position (optimal solution)
target_x = WORLD_SIZE / 2
target_y = WORLD_SIZE / 2

# ===================================================
# BAT PARAMETERS
# ===================================================
MAX_ITERATIONS = 200

FREQ_MIN = 0.0
FREQ_MAX = 2.0

INITIAL_LOUDNESS = 1.0
INITIAL_PULSE_RATE = 0.5

ALPHA = 0.97
GAMMA = 0.03

# ===================================================
# INITIALIZE BATS
# ===================================================
positions = np.array([
    [
        random.uniform(0, WORLD_SIZE),
        random.uniform(0, WORLD_SIZE)
    ]
    for _ in range(NUM_BATS)
])

velocities = np.zeros((NUM_BATS, 2))

frequencies = np.zeros(NUM_BATS)

loudness = np.ones(NUM_BATS) * INITIAL_LOUDNESS

pulse_rate = np.ones(NUM_BATS) * INITIAL_PULSE_RATE

# ===================================================
# FITNESS FUNCTION
# Distance to target
# ===================================================
def objective_function(position):

    return np.sqrt(
        (position[0] - target_x)**2 +
        (position[1] - target_y)**2
    )

# ===================================================
# INITIAL BEST BAT
# ===================================================
best_index = np.argmin([
    objective_function(pos)
    for pos in positions
])

best_position = positions[best_index].copy()

best_value = objective_function(best_position)

# ===================================================
# CREATE FIGURE
# ===================================================
fig, ax = plt.subplots(figsize=(8, 8))

ax.set_xlim(0, WORLD_SIZE)
ax.set_ylim(0, WORLD_SIZE)

# Dark background
fig.patch.set_facecolor("black")
ax.set_facecolor("black")

ax.set_title(
    "2D Swarm Bat Algorithm",
    color="white"
)

# Hide axis
ax.set_xticks([])
ax.set_yticks([])

# ===================================================
# TARGET
# ===================================================
target = ax.scatter(
    target_x,
    target_y,
    s=400,
    marker="*"
)

# ===================================================
# BATS
# ===================================================
scatter = ax.scatter(
    positions[:, 0],
    positions[:, 1],
    s=120
)

# ===================================================
# TRAILS
# ===================================================
trails_x = [[] for _ in range(NUM_BATS)]
trails_y = [[] for _ in range(NUM_BATS)]

trail_lines = [
    ax.plot([], [], linewidth=1, alpha=0.3)[0]
    for _ in range(NUM_BATS)
]

# ===================================================
# SONAR WAVES
# ===================================================
sonar_circles = []

for _ in range(NUM_BATS):

    circle = plt.Circle(
        (0, 0),
        radius=0,
        fill=False,
        alpha=0.2
    )

    ax.add_patch(circle)

    sonar_circles.append(circle)

# ===================================================
# UPDATE FUNCTION
# ===================================================
def update(frame):

    global positions
    global velocities
    global frequencies
    global loudness
    global pulse_rate
    global best_position
    global best_value

    for i in range(NUM_BATS):

        # -------------------------------------------
        # Update frequency
        # -------------------------------------------
        frequencies[i] = (
            FREQ_MIN +
            (FREQ_MAX - FREQ_MIN)
            * random.random()
        )

        # -------------------------------------------
        # Update velocity
        # -------------------------------------------
        velocities[i] += (
            positions[i] - best_position
        ) * frequencies[i]

        # -------------------------------------------
        # New position
        # -------------------------------------------
        new_position = positions[i] + velocities[i]

        # -------------------------------------------
        # Local random exploration
        # -------------------------------------------
        if random.random() > pulse_rate[i]:

            random_step = np.random.uniform(-3, 3, 2)

            new_position = (
                best_position +
                random_step * loudness[i]
            )

        # -------------------------------------------
        # Apply boundaries
        # -------------------------------------------
        new_position = np.clip(
            new_position,
            0,
            WORLD_SIZE
        )

        # -------------------------------------------
        # Evaluate solution
        # -------------------------------------------
        new_value = objective_function(new_position)

        # -------------------------------------------
        # Accept new solution
        # -------------------------------------------
        if (
            new_value < objective_function(positions[i]) and
            random.random() < loudness[i]
        ):

            positions[i] = new_position

            # Reduce loudness
            loudness[i] *= ALPHA

            # Increase pulse rate
            pulse_rate[i] = (
                INITIAL_PULSE_RATE *
                (1 - np.exp(-GAMMA * frame))
            )

        # -------------------------------------------
        # Update best solution
        # -------------------------------------------
        if new_value < best_value:

            best_position = new_position.copy()
            best_value = new_value

        # -------------------------------------------
        # Save trails
        # -------------------------------------------
        trails_x[i].append(
            positions[i][0]
        )

        trails_y[i].append(
            positions[i][1]
        )

        # Limit trail size
        if len(trails_x[i]) > 20:

            trails_x[i].pop(0)
            trails_y[i].pop(0)

        # Update trail drawing
        trail_lines[i].set_data(
            trails_x[i],
            trails_y[i]
        )

        # -------------------------------------------
        # Update sonar effect
        # -------------------------------------------
        sonar_circles[i].center = (
            positions[i][0],
            positions[i][1]
        )

        sonar_circles[i].radius = (
            2 + abs(np.sin(frame * 0.2)) * 4
        )

    # ===================================================
    # UPDATE BAT POSITIONS
    # ===================================================
    scatter.set_offsets(positions)

    # ===================================================
    # FINAL RESULT
    # ===================================================
    if frame == MAX_ITERATIONS - 1:

        print("\nMejor solución encontrada:", best_position)

        print(
            "Valor mínimo:",
            objective_function(best_position)
        )

    return (
        scatter,
        *trail_lines,
        *sonar_circles
    )

# ===================================================
# RUN ANIMATION
# ===================================================
animation = FuncAnimation(
    fig,
    update,
    frames=MAX_ITERATIONS,
    interval=50,
    blit=True
)

HTML(animation.to_jshtml())