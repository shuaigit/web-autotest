from monitor_proc import *
from time import sleep

"""
readme_cpu_loading_itp.txt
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
1.修改ip.py中的IP
2.先在板端执行以下命令:
cp /opt/mount/ax615/mount/lookbusy /opt
umount /opt/mount
cd /opt
./lookbusy -c 85 -r curve&
cp /opt/mount/ax615/mount/cat_osmem.sh /opt/
/opt/cat_osmem.sh
echo "trace on" > /proc/ax_proc/syncagent”
/opt/bin/FRTDemo/run.sh -p 0 -s 18 -n 8
cp /opt/mount/ax615/mount/cpuload.sh /opt/
/opt/cpuload.sh
python cpu_loading_itp_ax615.py
"""

if __name__ == "__main__":
    tn = login_telnet()
    if not tn:
        print("无法登录设备，程序退出")
        exit(1)
    run_command(tn, b"insmod /soc/ko/ax_bw_limiter.ko")
    sleep(1)
    run_command(tn, b"echo 7 1 > /proc/ax_proc/bw_limit/register")
    sleep(1)
    try:
        count = 1
        count_list = []
        while True:
            if count_list != []:
                # print(f"\n\n异常: {count_list}")
                print(f"len(count_list): {len(count_list)}")
            print(f"\n第{count}次切换到200")
            run_command(tn, b"echo 200 > /proc/ax_proc/bw_limit/isp_itp/limiter_val_rd")
            sleep(1)
            run_command(tn, b"echo 200 > /proc/ax_proc/bw_limit/isp_itp/limiter_val_wr")
            sleep(30)
            is_interrupted = monitor_fps(10,25.5)
            if is_interrupted:
                count_list.append(f"{count}_200")
            print(f"\n第{count}次切换到800")
            run_command(tn, b"echo 800 > /proc/ax_proc/bw_limit/isp_itp/limiter_val_rd")
            sleep(1)
            run_command(tn, b"echo 800 > /proc/ax_proc/bw_limit/isp_itp/limiter_val_wr")
            sleep(30)
            is_interrupted = monitor_fps(15,30.5)
            if is_interrupted:
                count_list.append(f"{count}_800")
            count += 1
    except KeyboardInterrupt:
        print("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        print(f"发生异常: {e}")
    finally:
        # 关闭 Telnet 连接
        try:
            tn.close()
            if count_list != []:
                print(f"\n\n异常: {count_list}")
                print(f"len(count_list): {len(count_list)}")
        except:
            print("Telnet 关闭连接时出错")













