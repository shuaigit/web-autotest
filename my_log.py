# my_log.py
import logging
import colorlog
import os

# 创建logs目录
if not os.path.exists('logs'):
    os.makedirs('logs')

# 创建带颜色的格式器
formatter = colorlog.ColoredFormatter(
    "%(log_color)s%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt='%Y-%m-%d %H:%M:%S',
    log_colors={
        'DEBUG': 'cyan',
        'INFO': 'green',
        'WARNING': 'yellow',
        'ERROR': 'red',
        'CRITICAL': 'red,bg_white',
    }
)

# 控制台处理器
console_handler = colorlog.StreamHandler()
console_handler.setFormatter(formatter)

# 文件处理器
file_handler = logging.FileHandler('logs/app.log', encoding='utf-8')
file_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_handler.setFormatter(file_formatter)

# 创建全局日志记录器
logger = colorlog.getLogger()
logger.setLevel(logging.INFO)
logger.addHandler(console_handler)
logger.addHandler(file_handler)

# 现在你可以直接使用 logger.info() 等
if __name__ == "__main__":
    logger.info("应用程序启动")
    logger.warning("这是一个警告")
    logger.error("这是一个错误")
    logger.debug("这是调试信息")
