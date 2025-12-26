python sample_vin_ax615.py
需要的py
sample_vin_ax615.py
ip.py
monitor_proc.py()

pip install pyserial


测试流程:反复执行sample_vin ctrl_c（或kill）
1.打开串口
2.执行 sample_vin -c1 -m1 -e1（sdr/hdr/t/ai 各执行300次）
3.打开telnet,检测是否断流
4.ctrl+C 退出程序（或者kill 进程）
5.关闭串口

注意:
1.获取ip,并修改到ip.py中
2.要先关闭串口(确认串口未执行程序)


