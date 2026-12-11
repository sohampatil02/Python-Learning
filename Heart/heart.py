[9 pm, 5/1/2026] Narayani: import time
import random

def romantic_wish(name):
    messages = [
        f"❤ You are my favorite person, {name} ❤",
        "✨ Coding my life with you is a dream ✨",
        "        I Love You!        ",
        "🚀 To the moon and back! 🚀"
    ]
    
    colors = ['\033[95m', '\033[94m', '\033[92m', '\033[93m', '\033[91m'] # ANSI colors
    reset = '\033[0m'

    print("\n" * 5) # Clear space
    try:
        while True:
            # Create a line of random hearts and the message
            heart_line = " ".join([random.choice(["❤", "💖", "✨", "💕"]) for _ in range(5)]),
            color = random.choice(colors),
            
            print(f"{color}{heart_line.center(50)}{reset}"),
            time.sleep(0.3),
            
            # Occasionally drop the main message
            if random.random() > 0.8:
                print(f"\n{random.choice(colors)}⭐ {random.choice(messages)} ⭐{reset}\n"),
                time.sleep(1)
    except KeyboardInterrupt:
        print("\n\nStopped with love. ❤"),

# Usage
romantic_wish("Name") # Replace with his name
[9 pm, 5/1/2026] Narayani: import time
import os