"""Write the 60 Hz Special Contents voice regression input sequence to stdout."""
import json
import sys

messages = []
for tick in range(60, 3541, 30):
    for delay, state in ((0, "pressed"), (3, "released")):
        messages.append({
            "schema": "roukaku.user_input_sequence.v1",
            "session": "special",
            "sequence": len(messages) + 1,
            "tick": tick + delay,
            "event": {
                "type": "keyboard",
                "physical_key": "Enter",
                "logical_key": "Enter",
                "state": state,
                "repeat": False,
            },
        })
json.dump(messages, sys.stdout)
print()
