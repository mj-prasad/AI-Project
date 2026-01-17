import json


with open("q_table.json") as f:
    Q = json.load(f)


def choose_best_action(state):
    actions = Q.get(state, {})
if not actions:
    return "run_all_tests" # safe default
return max(actions, key=actions.get)


if __name__ == "__main__":
    print("Decision for payment_change:", choose_best_action("payment_change"))
print("Decision for catalog_change:", choose_best_action("catalog_change"))