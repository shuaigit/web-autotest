# serial_control.py
import serial
from monitor_proc import *
from time import *
import datetime

# 配置参数
BAUDRATE = 115200  # 根据你的设备调整，常见为 115200
# BAUDRATE = 921600
TIMEOUT = 1        # 读取超时（秒）
SAMPLE_SDR = 'sample_vin -c1 -m1 -e1'
SAMPLE_HDR = 'sample_vin -c1 -m1 -e2'
SAMPLE_SDR_AI = 'sample_vin -c1 -m1 -e1 -a1'
SAMPLE_HDR_AI = 'sample_vin -c1 -m1 -e2 -a1'
KILL_SAMPLE = 'pkill -9 sample_vin'
CTRL_C = '\x03'    # Ctrl+C 的 ASCII 控制字符

def send_command(ser, CMD):
    ser.write((CMD + '\n').encode('utf-8'))
    if CMD == CTRL_C:
        print("发送 Ctrl+C 退出")
    else:
        print(f"发送: {CMD}")

def read_until(ser, expected, timeout):
    start_time = time()
    while (time() - start_time) < timeout:
        if ser.in_waiting > 0:
            try:
                line = ser.readline().decode('utf-8', errors='replace').strip()
                if line:  # 非空行才打印
                    print(f"{line}")
                if expected in line:
                    return True
            except Exception as e:
                print(f"解码错误: {e}")
                continue
        sleep(0.1)
    return False

def ser_open(PORT_SERIAL):
    ser = serial.Serial(
        port=PORT_SERIAL,
        baudrate=BAUDRATE,
        bytesize=serial.EIGHTBITS,
        parity=serial.PARITY_NONE,
        stopbits=serial.STOPBITS_ONE,
        timeout=TIMEOUT,
        xonxoff=False,
        rtscts=False,
        dsrdtr=False
    )
    print(f"串口 {PORT_SERIAL} 打开成功")
    sleep(3)  # 等待串口稳定
    return ser

def sample_ctrl_c(ser, CMD, count, count_list):
    send_command(ser, CMD)
    result = read_until(ser, "NT Ctrl Listen Port 8082", timeout=15)
    if not result:
        count_list.append(f"{count}_sample")
        print(f"未检测到 'NT Ctrl Listen Port 8082'，可能启动失败")
    sleep(15)
    is_interrupted = monitor_fps(29.5,30.5)
    if is_interrupted:
        count_list.append(f"{count}_fps")
        print(f"第 {count} 次执行出现断流，共出现 {len(count_list)} 次")
    send_command(ser, CTRL_C)
    result = read_until(ser, "Sample Completed", timeout=10)
    if not result:
        count_list.append(f"{count}_ctrl_c")
        print(f"未检测到 'Sample Completed'，可能 Ctrl+C 失败")
    sleep(15)
    
def sample_kill(ser, CMD, count, count_list):
    send_command(ser, CMD)
    result = read_until(ser, "NT Ctrl Listen Port 8082", timeout=15)
    if not result:
        count_list.append(f"{count}_sample")
        print(f"未检测到 'NT Ctrl Listen Port 8082'，可能启动失败")
    sleep(15)
    is_interrupted = monitor_fps(29.5,30.5)
    if is_interrupted:
        count_list.append(count)
        print(f"第 {count} 次执行出现断流，共出现 {len(count_list)} 次")
    send_command(ser, KILL_SAMPLE)
    sleep(1)
    send_command(ser, KILL_SAMPLE)
    result = read_until(ser, "Killed", timeout=10)
    if not result:
        count_list.append(f"{count}_kill")
        print(f"未检测到 'Killed'，可能 kill 失败")
    sleep(15)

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
        while times < 1000:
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
        while times < 1000:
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
        while times < 1000:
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
        while times < 1000:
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
        while times < 1000:
            if count_list != []:
                # print(f"出现异常：{count_list}")
                print(f"\n出现异常次数: {len(count_list)}")

            print(f"\n第 {count} 次执行SAMPLE_HDR_AI CTRL_C")
            sample_ctrl_c(ser, SAMPLE_HDR_AI, count, count_list)
            count += 1
            times += 1

        vin_function_30_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        send_command(ser, "/opt/vin_function --gtest_filter=NormalTest.TC_30")
        sleep(5)
        read_until(ser, "PASSED", timeout=28800)
        send_command(ser, CTRL_C)
        sleep(15)

        vin_function_300_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # 注意要先上传vin_function,test1.bin,test2.bin到/opt目录下
        send_command(ser, "/opt/vin_function --gtest_filter=NormalTest.TC_300")
        sleep(5)
        read_until(ser, "PASSED", timeout=28800)
        send_command(ser, CTRL_C)
        sleep(15)
        vin_function_last_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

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
            print("KILL_SAMPLE_time 执行时间: ",KILL_SAMPLE_time)
            print("SAMPLE_SDR_time 执行时间: ",SAMPLE_SDR_time)
            print("SAMPLE_HDR_time 执行时间: ",SAMPLE_HDR_time)
            print("SAMPLE_SDR_AI_time 执行时间: ",SAMPLE_SDR_AI_time)
            print("SAMPLE_HDR_AI_time 执行时间: ",SAMPLE_HDR_AI_time)
            print("vin_function_30_time 执行时间: ",vin_function_30_time)
            print("vin_function_300_time 执行时间: ",vin_function_300_time)
            print("vin_function_last_time 执行时间: ",vin_function_last_time)
        except Exception as e:
            print(f"关闭串口时发生异常: {e}")

            