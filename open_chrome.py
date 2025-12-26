from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

# 设置浏览器路径
# driver_path = r'D:/download-install/chromedriver-win32/chromedriver.exe'
# service = Service(driver_path)

# 浏览器配置函数
def get_browser_options():
    options = Options()
    options.add_argument("--start-maximized")  # 窗口最大化
    options.add_experimental_option('excludeSwitches', ['enable-logging'])  # 去除日志干扰
    return options

# 自动下载并使用匹配的 chromedriver
service = Service(ChromeDriverManager().install())
options = get_browser_options()
driver = webdriver.Chrome(service=service, options=options)
