python tuning_slow_ax615.py
需要的py:
tuning_slow_ax615.py
ip.py
ui_config.py


测试流程:循环测试tuningtool的慢快门
1.打开AxPQTool.exe
2.输入ip connect
3.进行手动慢快门测试


注意:
1.获取IP,修改ip.py中的
2.必须先在板端执行tuning-server 
tuning-server -p /opt/etc/sc438hai_single_sdr_4lane_entry.ini
tuning-server -p /opt/etc/sc438hai_single_hdr_4lane_entry.ini
3.运行tuning_ax615.py时最好桌面清空,鼠标也不要再碰了