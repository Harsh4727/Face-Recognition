import pyautogui
import time


# Paste your essay or paragraph here
text_to_type ="""

#Typehere what you want to paste

"""

# Wait time before typing starts (e.g., gives you time to click into a text field)
time.sleep(10)

# Type it character by character
pyautogui.write(text_to_type, interval=0.02)  # Adjust speed via 'interval'