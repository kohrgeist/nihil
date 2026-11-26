import pygetwindow as gw
import time

while True:
    current_window = gw.getActiveWindow()
    
    if current_window is not None: 
        print(current_window.title)
    else: 
        print("No window open")

    # current_window is None: "is" it's the same as ==, only the same to "None"
    # "is not" it's the same as !=   
    
    time.sleep(0.5)