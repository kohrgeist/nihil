import pygetwindow as gw
import time
import json

previous_window_title = None


while True:
    time.sleep(0.5)
    current_window = gw.getActiveWindow()

    if current_window is None: 
        print("No window open")
        continue

    # current_window is None: "is" it's the same as ==, only the same to "None"
    # "is not" it's the same as !=   

    if previous_window_title != current_window.title:
        print(f"New window detected...\n{current_window.title}")
        previous_window_title = current_window.title