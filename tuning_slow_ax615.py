# open_AxPQTool.py
from ui_config import *

"""
注意:readme_tuning.txt中有详细的说明
insmod /soc/ko/sdhci-axera.ko
/soc/scripts/sd_load.sh
mount /dev/mmcblk0p1 /mnt
/etc/init.d/logservice restart
vi /etc/logservice.conf
LOG_SERVICE_path = /opt/data 改为 /mnt
LOG_SERVICE_filesizemax = 32 改为 200
LOG_SERVICE_volume = 256 改为 30000
mkdir -p /opt/mount
/soc/scripts/nfs_load.sh -i
mount -t nfs -o nolock 10.126.12.203:/data/user_home/t-yangyan /opt/mount
1.必须先在板端执行tuning-server 
tuning-server -p /opt/etc/sc438hai_single_sdr_4lane_entry.ini
2.获取IP,修改ip.py中的IP
3.exe_path(ui_config.py中)路径要改成自己的路径
4.运行tuning_ax615.py时最好桌面清空(文件全都最小化),鼠标也不要再碰了
"""

# 慢快门测试
if __name__ == "__main__":
    # print(pyautogui.position())
    try:
        open_AxPQTool()
        print("等待打开 AxPQTool")
        sleep(30)
        set_IP()
        sleep(5)
        set_AE()
        set_slow_mode()
        while True:
            print("慢快门测试中...")
            set_intergrationtime("150000")
            set_intergrationtime("10000")
    except KeyboardInterrupt:
        print("用户手动退出")
    except Exception as e:
        print(e) 
    

    




