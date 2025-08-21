import json
import time
import random
from copy import deepcopy
from datetime import datetime

def current_millis():
    return int(round(time.time() * 1000))

def randomize_value(current_value):
    if isinstance(current_value, bool):
        return current_value if random.random() > 0.3 else not current_value
    elif isinstance(current_value, int):
        variation = max(1, int(abs(current_value) * 0.1))
        return current_value + random.randint(-variation, variation)
    elif isinstance(current_value, float):
        variation = abs(current_value) * 0.1
        return round(current_value + random.uniform(-variation, variation), 2)
    elif isinstance(current_value, str):
        return current_value
    else:
        return current_value

def update_payload(payload, increment_timestamp=True):
    updated = deepcopy(payload)
    if increment_timestamp:
        updated['timestamp'] += 1000
    # Update signals with randomized values based on current value and type
    for signal, val_obj in updated['signals'].items():
        val_obj['value'] = randomize_value(val_obj['value'])
    return updated

# Load original payloads
with open('sample_mqtt_payloads.json', 'r') as f:
    original_payloads = json.load(f)

new_file_path = 'updated_payloads.json'

# Initialize payloads with current timestamp once and save
initial_timestamp = current_millis()
for payload in original_payloads:
    payload['timestamp'] = initial_timestamp

# Write initial payloads to new file
with open(new_file_path, 'w') as f:
    json.dump(original_payloads, f, indent=2)

def update_existing_payloads():
    while True:
        with open(new_file_path, 'r') as f:
            data = json.load(f)

        # Increment timestamp on subsequent updates
        updated_data = [update_payload(pl) for pl in data]

        with open(new_file_path, 'w') as f:
            json.dump(updated_data, f, indent=2)

        time.sleep(1)

if __name__ == '__main__':
    update_existing_payloads()
