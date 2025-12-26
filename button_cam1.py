from time import sleep
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from open_chrome import driver
from monitor_proc import *
from monitor_proc_cam1 import *
from button import *

# 选择 Camera 1
def select_camera_1():
    Camera = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//ul/li/span[text()="1"]'))
    )
    Camera.click()
    print("Change To Camera 1")

# 切换cam1
def switch_camera_1():
    click_camera_dropdown()
    select_camera_1()
    click_ok_button()
    sleep(1)

# 执行 sdr/hdr 切换
def switch_hdr_sdr_cam1(count,count_list):
    try:
        # 切换 HDR           
        click_work_mode_dropdown()
        select_hdr()
        click_ok_button()
        is_interrupted = monitor_hdr_cam1()
        if is_interrupted:
            count_list.append(f"{count}_hdr")
            # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        is_interrupted = monitor_fps_cam1(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_hdr_fps")
            # exit(1)

        # 切换 SDR
        click_work_mode_dropdown()
        select_sdr()
        click_ok_button()
        is_interrupted = monitor_sdr_cam1()
        if is_interrupted:
            count_list.append(f"{count}_sdr")
            # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        is_interrupted = monitor_fps_cam1(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_sdr_fps")
            # exit(1)

    except StaleElementReferenceException as e:
        count_list.append(f"{count}_sdr_hdr_exception")
        print("StaleElementReferenceException,retrying...")
    except Exception as e:
        count_list.append(f"{count}_sdr_hdr_exception")
        print(f"error: {e}")

# 执行 25、30 FPS 切换
def switch_fps_25_30_cam1(count,count_list):
    try:
        click_camera_fps_dropdown()
        select_25()
        click_ok_button()
        is_interrupted = monitor_fps_cam1(24.5, 25.5)
        if is_interrupted:
            count_list.append(f"{count}_25_fps")
            # exit(1)

        click_camera_fps_dropdown()
        select_30()
        click_ok_button()
        is_interrupted = monitor_fps_cam1(15, 30.5)
        if is_interrupted:
            click_camera_fps_dropdown()
            select_30()
            click_ok_button()
            is_interrupted = monitor_fps_cam1(15, 30.5)
            if is_interrupted:
                count_list.append(f"{count}_30_fps")
                # exit(1)

    except StaleElementReferenceException as e:
        count_list.append(f"{count}_25_30_exception")
        print("StaleElementReferenceException,retrying...")
    except Exception as e:
        count_list.append(f"{count}_25_30_exception")
        print(f"error: {e}")

# 执行 day night 切换
def switch_day_night_cam1(count,count_list):
    try:     
        click_day_night_mode_dropdown()
        select_night()
        click_ok_button()
        is_interrupted = monitor_fps(15, 30.5)
        is_interrupted = monitor_fps_cam1(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_night_fps")
            # exit(1)

        click_day_night_mode_dropdown()
        select_day()
        click_ok_button()
        is_interrupted = monitor_fps(15, 30.5)
        is_interrupted = monitor_fps_cam1(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_day_fps")
            # exit(1)

    except StaleElementReferenceException as e:
        count_list.append(f"{count}_day_night_exception")
        print("StaleElementReferenceException,retrying...")
    except Exception as e:
        count_list.append(f"{count}_day_night_exception")
        print(f"error: {e}")

# 执行 旋转 切换
def switch_rotation_cam1(count,count_list):
    try:         
        click_rotation_dropdown()
        select_90_rotation()
        click_ok_button()
        is_interrupted = monitor_rotation_90_cam1()
        if is_interrupted:
            count_list.append(f"{count}_90")
            # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        is_interrupted = monitor_fps_cam1(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_90_fps")
            # exit(1)

        click_rotation_dropdown()
        select_180_rotation()
        click_ok_button()
        is_interrupted = monitor_rotation_180_cam1()
        if is_interrupted:
            count_list.append(f"{count}_180")
            # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        is_interrupted = monitor_fps_cam1(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_180_fps")
            # exit(1)

        click_rotation_dropdown()
        select_270_rotation()
        click_ok_button()
        is_interrupted = monitor_rotation_270_cam1()
        if is_interrupted:
            count_list.append(f"{count}_270")
            # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        is_interrupted = monitor_fps_cam1(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_270_fps")
            # exit(1)

        click_rotation_dropdown()
        select_0_rotation()
        click_ok_button()
        is_interrupted = monitor_rotation_0_cam1()
        if is_interrupted:
            count_list.append(f"{count}_0")
            # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        is_interrupted = monitor_fps_cam1(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_0_fps")
            # exit(1)

    except StaleElementReferenceException as e:
        count_list.append(f"{count}_rotation_exception")
        print("StaleElementReferenceException,retrying...")
    except Exception as e:
        count_list.append(f"{count}_rotation_exception")
        print(f"error: {e}")

# 执行模式切换流程
def switch_flip_mirror_cam1(count,count_list):
    try:         
        select_mirror()
        click_ok_button()
        is_interrupted = monitor_mirror_1_cam1()
        if is_interrupted:
            print("retrying mirror_1")
            select_mirror()
            click_ok_button()
            is_interrupted = monitor_mirror_1_cam1()
            if is_interrupted:
                count_list.append(f"{count}_mirror_1")
                # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        is_interrupted = monitor_fps_cam1(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_mirror_1_fps")
            # exit(1)

        select_flip()
        click_ok_button()
        is_interrupted = monitor_flip_1_cam1()
        if is_interrupted:
            print("retrying flip_1")
            select_flip()
            click_ok_button()
            is_interrupted = monitor_flip_1()
            if is_interrupted:
                count_list.append(f"{count}_flip_1")
                # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        is_interrupted = monitor_fps_cam1(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_flip_1_fps")
            # exit(1)

        select_mirror()
        click_ok_button()
        is_interrupted = monitor_mirror_0_cam1()
        if is_interrupted:
            print("retrying mirror_0")
            select_mirror()
            click_ok_button()
            is_interrupted = monitor_mirror_0()
            if is_interrupted:
                count_list.append(f"{count}_mirror_0")
                # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        is_interrupted = monitor_fps_cam1(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_mirror_0_fps")
            # exit(1)

        select_flip()
        click_ok_button()
        is_interrupted = monitor_flip_0_cam1()
        if is_interrupted:
            print("retrying flip_0")
            select_flip()
            click_ok_button()
            is_interrupted = monitor_flip_0()
            if is_interrupted:
                count_list.append(f"{count}_flip_0")
        is_interrupted = monitor_fps(15, 30.5)
        is_interrupted = monitor_fps_cam1(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_flip_0_fps")
            # exit(1)

    except StaleElementReferenceException as e:
        count_list.append(f"{count}_flip_mirror_exception")
        print("StaleElementReferenceException,retrying...")
    except Exception as e:
        count_list.append(f"{count}_flip_mirror_exception")
        print(f"error: {e}")

