import pyautogui

def move_mouse(x, y):
    screen_width, screen_height = pyautogui.size()
    pyautogui.moveTo(x * screen_width, y * screen_height)

def click_mouse():
    pyautogui.click()

def scroll_down():
    pyautogui.scroll(-500)

def scroll_up():
    pyautogui.scroll(500)
