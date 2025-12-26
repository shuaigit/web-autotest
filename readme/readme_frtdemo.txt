python frtdemo_ax615.py
需要的py:
frtdemo_ax615.py
ip.py
button.py
open_chrome.py
monitor_proc.py

python.exe -m pip install --upgrade pip
pip install selenium
pip install pyserial
pip install pyautogui

测试流程:循环切换frtdemo的功能
1.打开浏览器
2.登录
3.点击配置
4.点击相机
5.切换HDR/SDR(可选择任意切换项目)
6.检测切换是否成功
7.所有项目都检测帧率和断流
8.手动ctrl+c退出程序
ps: 如果检测不符合预期,程序只会记录失败的次数
如果想要失败就停止切换，可以自己修改button.py的switch_hdr_sdr(count,count_list)函数，将# exit(1)的 # 注释符取消

此程序用于测试FRTDemo板端的功能,测试内容包括:
1.HDR/SDR切换
2.25/30FPS切换
3.日/夜间模式切换
4.旋转角度切换
5.镜像/翻转切换
6.LDC开关
7.监控proc

注意:
1.获取ip,并修改到ip.py中
2.必须要先在板端执行frtdemo:(ax615,sc438hai sensor,单摄)
/opt/bin/FRTDemo/run.sh -p 0 -s 18 -n 1
3.运行本程序: python frtdemo_ax615.py
测试内容可选择
switch_hdr_sdr(count, count_list)
switch_fps_25_30(count, count_list)
switch_day_night(count, count_list)    # day和night暂时无法检测
switch_rotation(count, count_list)
switch_flip_mirror(count, count_list)  
switch_ldc()
4.以上switch函数均包含了检测fps的功能,默认帧率29.5-30.5,可根据实际情况修改
5.切换等待时间默认为8秒,可根据实际情况修改button.py中click_ok_button()函数中的sleep时间
5.检测脚本可直接执行:python monitor_fps.py
(根据需求修改主函数,默认帧率检测)
6.点击driver跳转可以修改对应chrome的路径driver_path
注意chromedriver.exe的版本需要和自己的浏览器版本对应
chromedriver.exe下载版本网站: https://googlechromelabs.github.io/chrome-for-testing/
