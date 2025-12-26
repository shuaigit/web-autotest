# open_AxPQTool.py
import pyautogui
from time import sleep

"""
为了电脑不要休眠
10分钟点击一次
"""

if __name__ == "__main__":
    count = 0
    print("为了电脑不要休眠,300s点击一次")
    while True:
        button = (600, 600)
        pyautogui.click(button)
        print(f"time = {count}")
        sleep(300)
        count += 300
        button = (500, 500)
        pyautogui.click(button)
        print(f"time = {count}")
        sleep(300)
        count += 300
    

    




