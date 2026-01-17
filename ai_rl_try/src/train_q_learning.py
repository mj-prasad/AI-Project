import json
from collections import defaultdict


ALPHA = 0.1
GAMMA = 0.95
EPOCHS = 50


Q = defaultdict(lambda: defaultdict(float))


with open("../data/experience.json") as f:
    dataset = json.load(f)


for _ in range(EPOCHS):
    for step in dataset:
        state = step["state"]
action = step["action"]
reward = step["reward"]
next_state = step["next_state"]
done = step["done"]


current_q = Q[state][action]


if done or next_state is None:
    target = reward
else:
    max_next_q = max(Q[next_state].values(), default=0)
target = reward + GAMMA * max_next_q


Q[state][action] += ALPHA * (target - current_q)


# Save learned Q-table
with open("q_table.json", "w") as f:
    json.dump(Q, f, indent=2)


print("Training completed. Q-table saved.")