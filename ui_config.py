# open_AxPQTool.py
# import subprocess
import ctypes
import os
# import sys
import pyautogui
# from PIL import Image
from time import sleep 
from ip import IP
from monitor_proc import *

# 定义可执行文件的路径
exe_path = r"D:\ax615\ax615_dailybuild_test\AxPQTool_V0.9.58\AxPQTool.exe"

def is_admin():
    """检查是否具有管理员权限"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False
    
# 打开 AxPQTool.exe
def open_AxPQTool():
    # 检查文件是否存在
    if not os.path.exists(exe_path):
        print(f"AxPQTool错误: 文件不存在！\n路径: {exe_path}")
        return False
    try:
        # 方法1: 使用 os.startfile (Windows 专用，最简单)
        os.startfile(exe_path)
        # print("AxPQTool.exe 成功启动")
        return True
    # # 兼容非 Windows 系统（此场景不太可能,暂时注释掉）
    # except AttributeError:
    #     try:
    #         subprocess.Popen([exe_path], shell=True)
    #         print(f"AxPQTool成功启动 AxPQTool")
    #         return True
    #     except Exception as e:
    #         print(f"AxPQTool使用 subprocess 启动失败: {e}")
    #         return False
    except Exception as e:
        print(f"AxPQTool启动失败: {e}")
        print("可能的原因: ")
        print("  • 权限不足")
        print("  • 文件被占用或损坏")
        print("  • 需要以管理员身份运行")
        return False

def set_IP():
    # 点击 Tuning 按钮
    tuning_location = (167, 73)  
    pyautogui.click(tuning_location)
    sleep(1)
    print("点击 Tuning 按钮")

    # # 点击 Chip Type 下拉框,选择 AX620L
    # chip_type_dropdown_location = (800, 250)  
    # pyautogui.click(chip_type_dropdown_location)
    # sleep(1)
    # print("点击 Chip Type 下拉框")

    # # 选择 AX615,暂无其他选项
    # ax620l_location = (800, 250)  
    # pyautogui.click(ax620l_location)
    # sleep(1)
    # print("选择 AX615")

    # 在下方框中选择已有的 IP
    ip_list_location = (800, 368)  
    pyautogui.click(ip_list_location)
    sleep(1)
    print("选择已有的 IP")

    # 先点击 - 按钮
    minus_button_location = (885, 345)  
    pyautogui.click(minus_button_location)
    sleep(1)
    print("点击 - 按钮")

    # 点击 Server 输入框
    server_input_location = (650, 345)  
    pyautogui.click(server_input_location)
    sleep(1)
    print("点击 Server 输入框")

    # 删除默认内容 127.0.0.1
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.press('delete')
    sleep(1)
    print("删除输入框内容")

    # 输入新的 IP 地址
    pyautogui.write(IP)
    sleep(1)
    print("输入新的 IP 地址")

    # 点击 + 按钮
    add_button_location = (855, 345)  
    pyautogui.click(add_button_location)
    sleep(1)
    print("点击 + 按钮")

    # # 在下方框中选择刚才输入的 IP
    # ip_list_location = (800, 368)  
    # pyautogui.click(ip_list_location)
    # sleep(1)
    # print("选择刚才输入的 IP")

    # 点击 OK 按钮
    ok_button_location = (790, 477)  
    pyautogui.click(ok_button_location)
    sleep(1)
    print("点击 OK 按钮")
    print("设置 IP 地址成功")

# 点击空白处
def blank_click():
    button = (1000, 60)
    pyautogui.click(button)
    sleep(30)

# 点击按钮
def click_button(button):
    pyautogui.click(button)
    sleep(1)

# 点击 AE 按钮
def set_AE():
    # 点击 Scene 按钮
    button = (36, 421)  
    click_button(button)
    print("点击 AE 按钮")
    blank_click()
    click_button(button)
    blank_click()

# 设置 SLOW SHUTTER MODE
def set_slow_mode():
    print("设置 SLOW SHUTTER MODE")

    # 点击 下拉框
    button = (500, 250)  
    click_button(button)
    print("点击下拉框")
    sleep(30)

    # 选择 SLOW SHUTTER MODE
    button = (500, 290)  
    click_button(button)
    print("选择 SLOW SHUTTER MODE")
    sleep(30)

    # 取消勾选enable
    button = (180, 225)  
    click_button(button)
    print("取消勾选 AE enable")
    sleep(30)

    # 点击 write 按钮
    button = (450, 135)  
    click_button(button)
    click_button(button)
    print("点击 write 按钮")
    blank_click()

    # # 点击 read 按钮
    # button = (370, 135)  
    # click_button(button)
    # print("点击 read 按钮")
    # blank_click()
    # blank_click()

# 设置 intergrationtime
def set_intergrationtime(value):
    # 点击 intergrationtime 输入框
    button = (880, 480)  
    click_button(button)
    print("点击 intergrationtime 输入框")

    # 删除默认内容
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.press('delete')
    sleep(1)
    print("删除输入框内容")

    # 输入新的 intergrationtime
    pyautogui.write(value)
    sleep(1)
    print(f"输入intergrationtime:{value}")

    # 点击 OK 按钮
    button = (800, 540)  
    click_button(button)
    sleep(1)
    
    # 点击 write 按钮
    button = (450, 135)  
    click_button(button)
    click_button(button)
    print("点击 write 按钮")
    blank_click()
    blank_click()

    # # 点击 read 按钮
    # button = (370, 135)  
    # click_button(button)
    # print("点击 read 按钮")
    # blank_click()
    # blank_click()

# 点击 scene 按钮
def set_scene():
    # 点击 Scene 按钮
    button = (45, 373)  
    click_button(button)
    print("点击 Scene 按钮")
    blank_click()
    click_button(button)
    blank_click()

# 设置 manual
def set_manual():
    # 设置 manual
    button = (600, 223)  
    click_button(button)
    print("点击下拉框")
    button = (600, 205)  
    click_button(button)
    print("设置 manual")
    blank_click()
    click_button(button)
    blank_click()

# 设置 AiNr Enable
def set_ainr_enable():
    print("设置 AiNr Enable")

    # 点击 AI 下拉框
    button = (600, 310)  
    click_button(button)
    print("点击 AI 下拉框")
    sleep(3)

    # 选择 AINr enable
    button = (600, 330)  
    click_button(button)
    print("选择 AINr enable")
    sleep(3)
    blank_click()

    # 点击 write 按钮
    button = (450, 135)  
    click_button(button)
    click_button(button)
    print("点击 write 按钮")
    blank_click()
    blank_click()

    # # 点击 read 按钮
    # button = (370, 135)  
    # click_button(button)
    # print("点击 read 按钮")
    # blank_click()
    # blank_click()

# 设置 AiNr Disable
def set_ai_disable():
    print("设置 AiNr Disable")

    # 点击 AI 下拉框
    button = (600, 310)  
    click_button(button)
    print("点击 AI 下拉框")
    sleep(3)

    # 选择 AI disable
    button = (600, 290)  
    click_button(button)
    print("选择 AI disable")
    sleep(3)
    blank_click()

    # 点击 write 按钮
    button = (450, 135)  
    click_button(button)
    click_button(button)
    print("点击 write 按钮")
    blank_click()
    blank_click()

    # # 点击 read 按钮
    # button = (370, 135)  
    # click_button(button)
    # print("点击 read 按钮")
    # blank_click()
    # blank_click()

# 主程序
if __name__ == "__main__":
    # print(pyautogui.position())
    try:
        open_AxPQTool()
        print("等待打开 AxPQTool")
        sleep(30)
        set_IP()
        sleep(5)
        set_scene()
        count = 1
        count_list = []
        while True:
            # 工具容易没有反应，每个按钮sleep 60
            if count_list != []:
                print(f"\n第{count_list}次出现检测异常")
            print(f"\n第{count}次切换T/AI")
            set_ai_disable()
            is_interrupted = monitor_aiisp("AiNr Disable")
            if is_interrupted:
                count_list.append(count)
            set_ainr_enable()            
            monitor_aiisp("AiNr Enable")
            is_interrupted = monitor_aiisp("AiNr Disable")
            if is_interrupted:
                count_list.append(count)
            count += 1
    except KeyboardInterrupt:
        print("用户手动退出")
    except Exception as e:
        print(e) 
    

    




