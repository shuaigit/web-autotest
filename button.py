import sys
from time import sleep
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from open_chrome import driver
from monitor_proc import *
from monitor_proc_cam1 import *
from ip import IP
from selenium.webdriver.common.action_chains import ActionChains
from my_log import logger

# 设置网址
url = "http://" + IP + ":8080/"

# 登录浏览器
def login_browser():
    driver.get(url)
    print(f"Open url: {url}")
    driver.set_window_size(1920, 1080)
    driver.set_window_position(-3000, 0)
    login_button = driver.find_element(By.CLASS_NAME, 'login-button')
    login_button.click()
    print("Login")
    sleep(5)
    print("Wait 5 Seconds")
    current_url = driver.current_url
    print("Current_url: ", current_url)
    if current_url == url + "#/preview":
        print("Login SUCESS")
    else:
        print("Login FAIL")
    sleep(3)
    return

# 进入 Configure - Camera 页面
def camera_button():
    # 切换 Configure 页面
    configure_button = driver.find_element(By.XPATH, '//li[text()="Configure"]')
    configure_button.click()
    print("Click Configure")
    sleep(3)
    # 切换至 Camera 页面
    Camera_button = driver.find_element(By.XPATH, '//span[contains(text(), "Camera")]')
    Camera_button.click()
    print("Click Camera\n")
    sleep(3)

# 进入 Configure - Image 页面
def image_button():
    # 切换 Configure 页面
    configure_button = driver.find_element(By.XPATH, '//li[text()="Configure"]')
    configure_button.click()
    print("Click Configure")
    sleep(3)
    # 切换至 Image 页面
    Image_button = driver.find_element(By.XPATH, '//span[contains(text(), "Image")]')
    Image_button.click()
    print("Click Image\n")
    sleep(3)

# ctrl+c 退出程序
def signal_handler(sig, frame):
    print("CTRL+C Pressed, Exiting...")
    sys.exit(0)

# 点击 OK 按钮
def click_ok_button():
    try:
        ok_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//button/span[text()="OK"]'))
        )
        ok_button.click()
        print("Sucess Changed")
        sleep(8)
    except Exception as e:
        print(f"click_ok_button error: {e}")

# 定位并点击 Work Mode 下拉框
def click_work_mode_dropdown():
    work_mode_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH,
            '//label[text()="Work Mode:"]/following-sibling::div//input[@placeholder="Select"]'))
    )
    work_mode_button.click()

# 选择 HDR 模式
def select_hdr():
    hdr_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//ul/li/span[text()="HDR"]'))
    )
    hdr_option.click()
    print("Change To HDR")

# 选择 SDR 模式
def select_sdr():
    sdr_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//ul/li/span[text()="SDR"]'))
    )
    sdr_option.click()
    print("Change To SDR")

# 定位并点击 Camera FPS 下拉框
def click_camera_fps_dropdown():
    camera_fps_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH,
            '//label[text()="Camera FPS:"]/following-sibling::div//input[@placeholder="Select"]'))
    )
    camera_fps_button.click()

# 选择 25 FPS
def select_25():
    option_25 = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//ul/li/span[text()="25"]'))
    )
    option_25.click()
    print("Change To 25")

# 选择 30 FPS
def select_30():
    option_30 = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//ul/li/span[text()="30"]'))
    )
    option_30.click()
    print("Change To 30")

# 定位并点击 Day/Night Mode 下拉框
def click_day_night_mode_dropdown():
    day_night_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH,
            '//label[text()="Day/Night Mode:"]/following-sibling::div//input[@placeholder="Select"]'))
    )
    day_night_button.click()

# 选择 Day 模式
def select_day():
    day_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//ul/li/span[text()="Day Mode"]'))
    )
    day_option.click()
    print("Change To Day")

# 选择 Night 模式
def select_night():
    night_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//ul/li/span[text()="Night Mode"]'))
    )
    night_option.click()
    print("Change To Night")

# 定位并点击 Rotation 下拉框
def click_rotation_dropdown():
    rotation_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH,
            '//label[text()="Rotation:"]/following-sibling::div//input[@placeholder="Select"]'))
    )
    rotation_button.click()

# 选择90度旋转
def select_90_rotation():
    rotation_90 = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//ul/li/span[text()="90°"]'))
    )
    rotation_90.click()
    print("Change To 90°")

# 选择180度旋转
def select_180_rotation():
    rotation_180 = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//ul/li/span[text()="180°"]'))
    )
    rotation_180.click()
    print("Change To 180°")

# 选择270度旋转
def select_270_rotation():
    rotation_270 = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//ul/li/span[text()="270°"]'))
    )
    rotation_270.click()
    print("Change To 270°")

# 选择0度旋转
def select_0_rotation():
    rotation_0 = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//ul/li/span[text()="0°"]'))
    )
    rotation_0.click()
    print("Change To 0°")

# 定位并点击 Mirror
def select_mirror():
    mirror_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH,
            '//label[text()="Mirror:"]/following-sibling::div//span[@class="el-switch__core"]'))
    )
    mirror_button.click()
    print("Click Mirror")

# 定位并点击 Flip
def select_flip():
    flip_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH,
            '//label[text()="Flip:"]/following-sibling::div//span[@class="el-switch__core"]'))
    )
    flip_button.click()
    print("Click Flip")

# 定位并点击 sensor 下拉框
def click_camera_dropdown():
    camera_input = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH,
            '//label[text()="Camera:"]/following-sibling::div//input[@placeholder="Select"]'))
    )
    camera_input.click()
    return camera_input

# 选择 Camera 0
def select_camera_0():
    camera_0 = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//ul/li/span[text()="0"]'))
    )
    camera_0.click()
    print("Change To Camera 0")

# 定位并点击 LDC
def select_ldc():
    ldc_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH,
            '//label[text()="LDC:"]/following-sibling::div//span[@class="el-switch__core"]'))
    )
    ldc_button.click()
    print("Click LDC")

# ezoom 滑块
def select_ezoom(target):
    print(f"Set ezoom to {target}")
    runway = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".el-slider.ezoom_slider .el-slider__runway"))
    )
    width = runway.size['width']
    target_offset = int((target - 1) / 7 * width)
    actions = ActionChains(driver)
    actions.move_to_element_with_offset(runway, 0, 0)
    actions.click_and_hold().move_by_offset(-width/2 + target_offset, 0).release().perform()
    sleep(3)

# 检查 ezoom 设置是否成功
def check_ezoom(target):
    button = driver.find_element(By.CSS_SELECTOR, ".el-slider__button-wrapper")
    left_style = button.get_attribute("style")
    match = re.search(r'left:\s*([0-9.]+)%', left_style)
    if match:
        percent = float(match.group(1))
        value = 1 + percent / 100 * 7  # 0%~100% → 1~8
        if abs(float(value) - float(target)) > 0.15:
            print(f"ezoom 设置失败: {target}, 实际位置: {value:.2f}")
            return False
        else:
            print(f"ezoom 设置成功: {target}")
            return True
    return True

# 切换cam0
def switch_camera_0():
    click_camera_dropdown()
    select_camera_0()
    click_ok_button()
    sleep(1)

# 执行 sdr/hdr 切换
def switch_hdr_sdr(count,count_list):
    try:
        # 切换 HDR           
        click_work_mode_dropdown()
        select_hdr()
        click_ok_button()
        is_interrupted = monitor_hdr()
        if is_interrupted:
            count_list.append(f"{count}_hdr")
            # exit(1)
        is_interrupted = monitor_fps(14, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_hdr_fps")
            # exit(1)

        # 切换 SDR
        click_work_mode_dropdown()
        select_sdr()
        click_ok_button()
        is_interrupted = monitor_sdr()
        if is_interrupted:
            count_list.append(f"{count}_sdr")
            # exit(1)
        is_interrupted = monitor_fps(14, 30.5)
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
def switch_fps_25_30(count,count_list):
    try:
        click_camera_fps_dropdown()
        select_25()
        click_ok_button()
        is_interrupted = monitor_fps(24.5, 25.5)
        if is_interrupted:
            count_list.append(f"{count}_25_fps")
            # exit(1)

        click_camera_fps_dropdown()
        select_30()
        click_ok_button()
        is_interrupted = monitor_fps(15, 30.5)
        if is_interrupted:
            click_camera_fps_dropdown()
            select_30()
            click_ok_button()
            is_interrupted = monitor_fps(15, 30.5)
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
def switch_day_night(count,count_list):
    try:     
        click_day_night_mode_dropdown()
        select_night()
        click_ok_button()
        is_interrupted = monitor_fps(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_night_fps")
            # exit(1)

        click_day_night_mode_dropdown()
        select_day()
        click_ok_button()
        is_interrupted = monitor_fps(15, 30.5)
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
def switch_rotation(count,count_list):
    try:         
        click_rotation_dropdown()
        select_90_rotation()
        click_ok_button()
        is_interrupted = monitor_rotation_90()
        if is_interrupted:
            count_list.append(f"{count}_90")
            # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_90_fps")
            # exit(1)

        click_rotation_dropdown()
        select_180_rotation()
        click_ok_button()
        is_interrupted = monitor_rotation_180()
        if is_interrupted:
            count_list.append(f"{count}_180")
            # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_180_fps")
            # exit(1)

        click_rotation_dropdown()
        select_270_rotation()
        click_ok_button()
        is_interrupted = monitor_rotation_270()
        if is_interrupted:
            count_list.append(f"{count}_270")
            # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_270_fps")
            # exit(1)

        click_rotation_dropdown()
        select_0_rotation()
        click_ok_button()
        is_interrupted = monitor_rotation_0()
        if is_interrupted:
            count_list.append(f"{count}_0")
            # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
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
def switch_flip_mirror(count,count_list):
    try:         
        select_mirror()
        click_ok_button()
        is_interrupted = monitor_mirror_1()
        if is_interrupted:
            print("retrying mirror_1")
            select_mirror()
            click_ok_button()
            is_interrupted = monitor_mirror_1()
            if is_interrupted:
                count_list.append(f"{count}_mirror_1")
                # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_mirror_1_fps")
            # exit(1)

        select_flip()
        click_ok_button()
        is_interrupted = monitor_flip_1()
        if is_interrupted:
            print("retrying flip_1")
            select_flip()
            click_ok_button()
            is_interrupted = monitor_flip_1()
            if is_interrupted:
                count_list.append(f"{count}_flip_1")
                # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_flip_1_fps")
            # exit(1)

        select_mirror()
        click_ok_button()
        is_interrupted = monitor_mirror_0()
        if is_interrupted:
            print("retrying mirror_0")
            select_mirror()
            click_ok_button()
            is_interrupted = monitor_mirror_0()
            if is_interrupted:
                count_list.append(f"{count}_mirror_0")
                # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_mirror_0_fps")
            # exit(1)

        select_flip()
        click_ok_button()
        is_interrupted = monitor_flip_0()
        if is_interrupted:
            print("retrying flip_0")
            select_flip()
            click_ok_button()
            is_interrupted = monitor_flip_0()
            if is_interrupted:
                count_list.append(f"{count}_flip_0")
        is_interrupted = monitor_fps(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_flip_0_fps")
            # exit(1)

    except StaleElementReferenceException as e:
        count_list.append(f"{count}_flip_mirror_exception")
        print("StaleElementReferenceException,retrying...")
    except Exception as e:
        count_list.append(f"{count}_flip_mirror_exception")
        print(f"error: {e}")

# 执行LDC开关流程
def switch_ldc(count,count_list):
    try:         
        select_ldc()
        click_ok_button()
        is_interrupted = monitor_fps(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_ldc_1_fps")
            # exit(1)
        select_ldc()
        click_ok_button()
        is_interrupted = monitor_fps(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_ldc_0_fps")
            # exit(1)


    except StaleElementReferenceException as e:
        print("StaleElementReferenceException,retrying...")
    except Exception as e:
        print(f"error: {e}")

# 执行cropresize反复开关流程
def switch_ezoom(count,count_list):
    try:
        select_ezoom(7)
        check_ezoom(7)
        is_interrupted = monitor_crop_1()
        if is_interrupted:
            count_list.append(f"{count}_ezoom_7")
            # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_ezoom_fps")
            # exit(1)

        select_ezoom(1)
        check_ezoom(1)
        is_interrupted = monitor_crop_0()
        if is_interrupted:
            count_list.append(f"{count}_ezoom_1")
            # exit(1)
        is_interrupted = monitor_fps(15, 30.5)
        if is_interrupted:
            count_list.append(f"{count}_ezoom_fps")
            # exit(1)

    except StaleElementReferenceException as e:
        print("StaleElementReferenceException,retrying...")
    except Exception as e:
        print(f"error: {e}")

