import signal
from open_chrome import driver
from button import *
from button_cam1 import *
import datetime
from my_log import logger

"""
注意:readme_frtdemo.txt中有详细的说明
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
1.必须要先在板端执行frtdemo:(ax615,os04d10 sensor,单摄)
vi /opt/bin/FRTDemo/config/ipc/sensor/os04d10.json
/opt/bin/FRTDemo/run.sh -p 0 -s 17 -n 1
2.获取ip,并修改到ip.py中的IP
3.修改open_chrome.py的driver_path为自己的chromedriver路径(对应版本)
"""

# 循环混合测试所有功能
if __name__ == "__main__":
    count = 1
    count_list = []

    # 注册 Ctrl+C 信号处理
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    # 打开浏览器
    print("Open Chrome Browser")
    driver

    try:
        login_browser()
        camera_button()

        while True:
            if count_list != []:
                # print(f"\n\n异常: {count_list}")
                print(f"\n异常:次数: {len(count_list)}")
                # exit(1)

            # 切换cam1
            # switch_camera_1()

            logger.info(f"第{count}次切换hdr/sdr")
            # switch_hdr_sdr_cam1(count,count_list)
            switch_hdr_sdr(count, count_list)

            '''
            print(f"\n第{count}次切换25/30fps")
            switch_fps_25_30_cam1(count,count_list)

            print(f"\n第{count}次切换day/night")
            switch_day_night_cam1(count,count_list)

            print(f"\n第{count}次切换rotation")
            switch_rotation_cam1(count,count_list)

            print(f"\n第{count}次切换flip/mirror")
            switch_flip_mirror_cam1(count,count_list)

            # 切换cam0
            switch_camera_0()

            print(f"\n第{count}次切换hdr/sdr")
            switch_hdr_sdr(count, count_list)

            print(f"\n第{count}次切换25/30fps")
            switch_fps_25_30(count, count_list)

            print(f"\n第{count}次切换day/night")
            switch_day_night(count, count_list)

            print(f"\n第{count}次切换rotation")
            switch_rotation(count, count_list)

            print(f"\n第{count}次切换flip/mirror")
            switch_flip_mirror(count, count_list)
            '''

            count += 1

    except KeyboardInterrupt:
        logger.info("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        print(f"error: {e}")
    finally:
        if count_list != []:
            logger.error(f"\n\n异常: {count_list}")
            logger.error(f"len(count_list): {len(count_list)}")
        else:
            logger.info(f"\n\n  Sucess! 切换{count}次无异常")
        driver.quit()

# # 分别测试各个功能
# if __name__ == "__main__":
#     count = 1
#     count_list = []
#     count_list_cam1 = []

#     # 注册 Ctrl+C 信号处理
#     signal.signal(signal.SIGINT, signal_handler)
#     signal.signal(signal.SIGTERM, signal_handler)
    
#     # 打开浏览器
#     print("Open Chrome Browser")
#     driver
#     # chrome下载路径:https://googlechromelabs.github.io/chrome-for-testing/

#     try:
#         login_browser()

#         # cropresize(ezoom)反复开关
#         ezoom_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
#         times = 0
#         # while times < 500:
#         #     if count_list != []:
#         #         # print(f"\n\n异常: {count_list}")
#         #         print(f"\n出现异常次数: {len(count_list)}")
#         #         # exit(1)
#         #     print(f"\n第{count}次开关cropresize")
#         #     switch_ezoom(count,count_list)
#         #     count += 1
#         #     times += 1

#         camera_button()

#         # 切换hdr/sdr
#         hdr_sdr_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
#         times = 0
#         while times < 600:
#         # while True:
#             if count_list != []:
#                 # print(f"\n\n异常: {count_list}")
#                 print(f"\n出现异常次数: {len(count_list)}")
#                 print(f"\n出现异常次数(cam1): {len(count_list_cam1)}")
#                 # exit(1)

#             print(f"\n第{count}次切换hdr/sdr")
#             switch_camera_0()
#             switch_hdr_sdr(count, count_list)
#             switch_camera_1()
#             switch_hdr_sdr_cam1(count, count_list_cam1)

#             count += 1
#             times += 1

#         # 切换day/night
#         day_night_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
#         times = 0
#         while times < 600:
#             if count_list != []:
#                 # print(f"\n\n异常: {count_list}")
#                 print(f"\n出现异常次数: {len(count_list)}")
#                 print(f"\n出现异常次数(cam1): {len(count_list_cam1)}")
#                 # exit(1)

#             print(f"\n第{count}次切换day/night")
#             switch_camera_0()
#             switch_day_night(count, count_list)
#             switch_camera_1()
#             switch_day_night_cam1(count, count_list_cam1)

#             count += 1
#             times += 1

#         # 切换rotation
#         rotation_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
#         times = 0
#         while times < 300:
#         # while True:
#             if count_list != []:
#                 # print(f"\n\n异常: {count_list}")
#                 print(f"\n出现异常次数: {len(count_list)}")
#                 print(f"\n出现异常次数(cam1): {len(count_list_cam1)}")
#                 # exit(1)

#             print(f"\n第{count}次切换rotation")
#             switch_camera_0()
#             switch_rotation(count, count_list)
#             switch_camera_1()
#             switch_rotation_cam1(count, count_list_cam1)

#             count += 1
#             times += 1

#         # 切换flip/mirror
#         flip_mirror_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
#         times = 0
#         while times < 300:
#         # while True:
#             if count_list != []:
#                 # print(f"\n\n异常: {count_list}")
#                 print(f"\n出现异常次数: {len(count_list)}")
#                 print(f"\n出现异常次数(cam1): {len(count_list_cam1)}")
#                 # exit(1)

#             print(f"\n第{count}次切换flip/mirror")
#             switch_camera_0()
#             switch_flip_mirror(count, count_list)
#             switch_camera_1()
#             switch_flip_mirror_cam1(count, count_list_cam1)

#             count += 1
#             times += 1

#         # 切换25/30fps
#         fps_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
#         times = 0
#         while times < 600:
#         # while True:
#             if count_list != []:
#                 # print(f"\n\n异常: {count_list}")
#                 print(f"\n出现异常次数: {len(count_list)}")
#                 print(f"\n出现异常次数(cam1): {len(count_list_cam1)}")
#                 # exit(1)

#             print(f"\n第{count}次切换25/30fps")
#             switch_camera_0()
#             switch_fps_25_30(count, count_list)
#             switch_camera_1()
#             switch_fps_25_30_cam1(count, count_list_cam1)

#             count += 1
#             times += 1

#         # LDC反复开关
#         ldc_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
#         times = 0
#         image_button()
#         while times < 500:
#             if count_list != []:
#                 # print(f"\n\n异常: {count_list}")
#                 print(f"\n出现异常次数: {len(count_list)}")
#                 print(f"\n出现异常次数(cam1): {len(count_list_cam1)}")
#                 # exit(1)
#             print(f"\n第{count}次开关LDC")
#             switch_ldc(count,count_list)
#             count += 1
#             times += 1
#         select_ldc()
#         click_ok_button()
#         ldc_time_last = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
#     except KeyboardInterrupt:
#         print("\n\n检测已手动停止 (Ctrl+C)")
#     except Exception as e:
#         print(f"error: {e}")
#     finally:
#         if count_list != []:
#             print(f"\n\n异常: {count_list}")
#             print(f"\n异常(cam1): {count_list_cam1}")
#             print(f"\n出现异常次数: {len(count_list)}")
#             print(f"\n出现异常次数(cam1): {len(count_list_cam1)}")
#         else:
#             print(f"\n\n  Sucess! 切换{count}次无异常")
#         driver.quit()
#         print(f"\nezoom_time: {ezoom_time}")
#         print(f"\nhdr_sdr_time: {hdr_sdr_time}")
#         print(f"\nfps_time: {fps_time}")
#         print(f"\nday_night_time: {day_night_time}")
#         print(f"\nrotation_time: {rotation_time}")
#         print(f"\nflip_mirror_time: {flip_mirror_time}")
#         print(f"\nldc_time: {ldc_time}")
#         print(f"\nldc_time: {ldc_time_last}")

# # crop,LDC反复开关,注意先自己手动调整好LDC的参数
# if __name__ == "__main__":
#     count = 1
#     count_list = []

#     # 注册 Ctrl+C 信号处理
#     signal.signal(signal.SIGINT, signal_handler)
#     signal.signal(signal.SIGTERM, signal_handler)
    
#     # 打开浏览器
#     print("Open Chrome Browser")
#     driver

#     try:
#         login_browser()

#         # # cropresize(ezoom)反复开关
#         # times = 0
#         # while times < 500:
#         #     if count_list != []:
#         #         # print(f"\n\n异常: {count_list}")
#         #         print(f"\n出现异常次数: {len(count_list)}")
#         #         # exit(1)
#         #     print(f"\n第{count}次开关cropresize")
#         #     switch_ezoom(count,count_list)
#         #     count += 1
#         #     times += 1

#         image_button()
#         # LDC反复开关
#         ldc_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
#         times = 0
#         image_button()
#         while times < 500:
#             if count_list != []:
#                 # print(f"\n\n异常: {count_list}")
#                 print(f"\n出现异常次数: {len(count_list)}")
#                 # exit(1)
#             print(f"\n第{count}次开关LDC")
#             switch_ldc(count,count_list)
#             count += 1
#             times += 1
#         select_ldc()
#         click_ok_button()
            
#     except KeyboardInterrupt:
#         print("\n\n检测已手动停止 (Ctrl+C)")
#     except Exception as e:
#         print(f"error: {e}")
#     finally:
#         if count_list != []:
#             print(f"\n\n异常: {count_list}")
#             print(f"\n出现异常次数: {len(count_list)}")
#         else:
#             print(f"\n\n  Sucess! 切换{count}次无异常")
#         driver.quit()
#         print(ldc_time)

