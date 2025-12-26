python frtdemo_ax615.py
需要的py:
cpu_loading_itp_ax615.py
ip.py
monitor_proc.py

先在板端执行以下命令：
 mkdir -p  /opt/mount
 /soc/scripts/nfs_load.sh -i
 mount -t nfs -o nolock 10.126.12.203:/data/user_home/t-yangyan /opt/mount
 cp /opt/mount/ax615/mount/lookbusy /opt
 cd /opt
 ./lookbusy -c 85 -r curve&
 /opt/bin/FRTDemo/run.sh -p 0 -s 18 -n 8
 cat /proc/ax_proc/vin/attr
 watch -n1 cat /proc/ax_proc/vin/statistics

注意事项：
1.修改ip
2.板端先执行frtdemo

测试流程：
//板端执行
1.cpuloading：lookbusy -c 85 -r curve&
2.执行frtdemo： /opt/bin/FRTDemo/run.sh -p 0 -s 18 -n 8
//python 执行
3.echo 200 到bw_limit
4.查看帧率降低
5.echo 800 到bw_limit
6.帧率恢复



手动测试步骤：
CPU loadling+ITP 限带宽
 mkdir -p  /opt/mount
 /soc/scripts/nfs_load.sh -i
 mount -t nfs -o nolock 10.126.12.203:/data/user_home/t-yangyan /opt/mount
 cp /opt/mount/ax615/mount/lookbusy /opt
 cd /opt
 ./lookbusy -c 85 -r curve&

 /opt/bin/FRTDemo/run.sh -p 0 -s 18 -n 8
 cat /proc/ax_proc/vin/attr
 watch -n1 cat /proc/ax_proc/vin/statistics

  insmod /soc/ko/ax_bw_limiter.ko
 # 获取各个module的ID获取各个module的ID
 cat /proc/ax_proc/bw_limit/register
 # 注册module,如下注册isp_itp,生成isp_itp节点
 # 第一个参数0为ID号,第二个参数1为使能flag(isp_itp : 7)
 echo 7 1 > /proc/ax_proc/bw_limit/register
 # 命令设置限制带宽值MB/S
 # 使用echo 命令来分别设置不同的带宽限制值，最小带宽限制为4MB/s
 echo 200 > /proc/ax_proc/bw_limit/isp_itp/limiter_val_rd    
 echo 200 > /proc/ax_proc/bw_limit/isp_itp/limiter_val_wr 
 cat /proc/ax_proc/vin/attr
 watch -n1 cat /proc/ax_proc/vin/statistics

 echo 800 > /proc/ax_proc/bw_limit/isp_itp/limiter_val_rd    
 echo 800 > /proc/ax_proc/bw_limit/isp_itp/limiter_val_wr 
 cat /proc/ax_proc/vin/attr
 watch -n1 cat /proc/ax_proc/vin/statistics


