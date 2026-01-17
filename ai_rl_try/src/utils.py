def calculate_reward(failure_detected, execution_time, max_time=120):
    detection_score = 1.0 if failure_detected else 0.0
cost_penalty = execution_time / max_time
return detection_score - cost_penalty