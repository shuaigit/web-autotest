# serial_control.py
from serial_config import *


"""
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
"""
# 反复执行sample_vin命令, 检测是否断流
if __name__ == "__main__":
    try:
        PORT_SERIAL = 'COM4'
        count = 1
        count_list = []

        # 打开串口
        ser = ser_open(PORT_SERIAL)

        # 执行 kill sample_vin命令  
        # 一晚 300 ,周末 1000 
        KILL_SAMPLE_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        times = 0
        while times < 300:
            if count_list != []:
                # print(f"出现异常：{count_list}")
                print(f"\n出现异常次数: {len(count_list)}")

            print(f"\n第 {count} 次执行 SAMPLE_SDR KILL")
            sample_kill(ser, SAMPLE_SDR + "&", count, count_list)
            count += 1
            times += 1

        # 执行 sample_vin sdr ctrl_c 命令
        SAMPLE_SDR_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        times = 0
        while times < 300:
            if count_list != []:
                # print(f"\n出现异常:{count_list}")
                print(f"\n出现异常次数: {len(count_list)}")

            print(f"\n第 {count} 次执行SAMPLE_SDR CTRL_C")
            sample_ctrl_c(ser, SAMPLE_SDR, count, count_list)
            count += 1
            times += 1

        # 执行 sample_vin hdr ctrl_c 命令
        SAMPLE_HDR_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        times = 0
        while times < 300:
            if count_list != []:
                # print(f"出现异常：{count_list}")
                print(f"\n出现异常次数: {len(count_list)}")

            print(f"\n第 {count} 次执行SAMPLE_HDR CTRL_C")
            # 执行 sample_vin 命令
            sample_ctrl_c(ser, SAMPLE_HDR, count, count_list)
            count += 1
            times += 1

        # 执行 sample_vin sdr ai ctrl_c 命令
        SAMPLE_SDR_AI_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        times = 0
        while times < 300:
            if count_list != []:
                # print(f"出现异常：{count_list}")
                print(f"\n出现异常次数: {len(count_list)}")

            print(f"\n第 {count} 次执行SAMPLE_SDR_AI CTRL_C")
            sample_ctrl_c(ser, SAMPLE_SDR_AI, count, count_list)
            count += 1
            times += 1

        # 执行 sample_vin hdr ai ctrl_c 命令
        SAMPLE_HDR_AI_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        times = 0
        while times < 300:
            if count_list != []:
                # print(f"出现异常：{count_list}")
                print(f"\n出现异常次数: {len(count_list)}")

            print(f"\n第 {count} 次执行SAMPLE_HDR_AI CTRL_C")
            sample_ctrl_c(ser, SAMPLE_HDR_AI, count, count_list)
            count += 1
            times += 1

        # vin_function_30_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # send_command(ser, "/opt/vin_function --gtest_filter=NormalTest.TC_30")
        # sleep(5)
        # read_until(ser, "PASSED", timeout=28800)
        # send_command(ser, CTRL_C)
        # sleep(15)

        # vin_function_300_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # # 注意要先上传vin_function,test1.bin,test2.bin到/opt目录下
        # send_command(ser, "/opt/vin_function --gtest_filter=NormalTest.TC_300")
        # sleep(5)
        # read_until(ser, "PASSED", timeout=28800)
        # send_command(ser, CTRL_C)
        # sleep(15)
        # vin_function_last_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    except serial.SerialException as e:
        print(f"串口错误: {e}")
    except KeyboardInterrupt:
        send_command(ser, CTRL_C)
        print("\n\n用户中断,退出程序")
    except Exception as e:
        print(f"发生异常: {e}")
    finally:
        try:
            if 'ser' in locals() and ser.is_open:
                send_command(ser, CTRL_C)
                send_command(ser, KILL_SAMPLE)
                ser.close()
                print("串口已关闭")
            if count_list != []:
                print(f"出现异常：{count_list}")
                print(f"\n出现异常次数: {len(count_list)}")
            else:
                print(f"\n\n  Sucess! 切换{count}次无异常")
            # print("KILL_SAMPLE_time 执行时间: ",KILL_SAMPLE_time)
            # print("SAMPLE_SDR_time 执行时间: ",SAMPLE_SDR_time)
            # print("SAMPLE_HDR_time 执行时间: ",SAMPLE_HDR_time)
            # print("SAMPLE_SDR_AI_time 执行时间: ",SAMPLE_SDR_AI_time)
            # print("SAMPLE_HDR_AI_time 执行时间: ",SAMPLE_HDR_AI_time)
            # print("vin_function_30_time 执行时间: ",vin_function_30_time)
            # print("vin_function_300_time 执行时间: ",vin_function_300_time)
            # print("vin_function_last_time 执行时间: ",vin_function_last_time)
        except Exception as e:
            print(f"关闭串口时发生异常: {e}")

