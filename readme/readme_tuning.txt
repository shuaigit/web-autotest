python tuning_ax615.py
需要的py:
tuning_ax615.py
ip.py
ui_config.py
monitor_proc.py

pip install pyautogui

测试流程:循环测试tuningtool的ainr_enable/ai_disable
1.打开AxPQTool.exe
2.输入ip connect
3.进行ainr_enable/ai_disable切换
4.每个切换函数中的点击都sleep了60秒,防止工具未响应

注意:
1.获取IP,修改ip.py中的IP
2.必须先在板端执行tuning-server 
tuning-server -p /opt/etc/sc438hai_single_sdr_4lane_entry.ini
3.运行tuning_ax615.py时最好桌面清空,鼠标也不要再碰了
4.执行ai,要先修改ini文件
 grep 'bAiIspEnable' /opt/etc/sc438hai_sdr_4lane.ini
 grep 'bAiIspEnable' /opt/etc/sc438hai_hdr_4lane.ini
 sed -i "s/bAiIspEnable = 0/bAiIspEnable = 1/g" /opt/etc/sc438hai_sdr_4lane.ini
 sed -i "s/bAiIspEnable = 0/bAiIspEnable = 1/g" /opt/etc/sc438hai_hdr_4lane.ini
 grep 'bAiIspEnable' /opt/etc/sc438hai_sdr_4lane.ini
 grep 'bAiIspEnable' /opt/etc/sc438hai_hdr_4lane.ini
记得修改回来
 sed -i "s/bAiIspEnable = 1/bAiIspEnable = 0/g" /opt/etc/sc438hai_sdr_4lane.ini
 sed -i "s/bAiIspEnable = 1/bAiIspEnable = 0/g" /opt/etc/sc438hai_hdr_4lane.ini
 grep 'bAiIspEnable' /opt/etc/sc438hai_sdr_4lane.ini
 grep 'bAiIspEnable' /opt/etc/sc438hai_hdr_4lane.ini

