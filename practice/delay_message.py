import time 
import sys

def typing_effect(message, delay=0.05):
    for char in message:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()  # For newline after the message

typing_effect("I always knew you liked me: I love you ♥♥", delay=0.08)