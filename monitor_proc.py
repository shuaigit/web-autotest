# monitor_proc.py
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)
import telnetlib3 as telnetlib
import time
import re
from ip import IP  # 确保你有一个 ip.py 定义了 IP
from my_log import logger

# 配置参数
HOST = IP
PORT = 23
USERNAME = b"root"
PASSWORD = b"123456"
Statistics_CMD = b"cat /proc/ax_proc/vin/statistics"  
Attr_CMD = b"cat /proc/ax_proc/vin/attr" 
AIISP_CMD = b"cat /proc/ax_proc/vin/ai_isp"
PROMPT = b"# "

# Telnet 登录
def login_telnet():
    try:
        tn = telnetlib.Telnet(HOST, PORT, timeout=10)
        # print(f"Telnet 连接成功: {HOST}")

        tn.read_until(b"AXERA login:", timeout=5)
        tn.write(USERNAME + b"\n")

        tn.read_until(b"Password:", timeout=5)
        tn.write(PASSWORD + b"\n")

        output = tn.read_until(PROMPT, timeout=10)
        if b"incorrect" in output:
            print("Telnet 登录失败：用户名或密码错误")
            return None

        # print("Telnet 登录成功")
        return tn
    except Exception as e:
        print(f"Telnet 连接异常: {e}")
        return None

# 执行命令
def run_command(tn, CMD):
    try:
        tn.write(b"\n")
        time.sleep(0.1)
        tn.read_very_eager()  # 清空缓冲

        tn.write(CMD + b"\n")
        time.sleep(1)

        output = tn.read_very_eager().decode('utf-8', errors='ignore')
        return output.strip()
    except Exception as e:
        print(f"执行命令失败: {e}")
        return ""

# 检测帧率和断流情况
def check_fps(tn,MIN_FPS,MAX_FPS):
    previous_seq_dict = {}
    output = run_command(tn, Statistics_CMD)
    if not output:
        print("异常：命令无输出")
        return False  # 退出
    lines = output.splitlines()
    in_chn_section = False
    found_data = False
    for line in lines:
        line = line.strip()
        if line == "[CHN]":
            in_chn_section = True
            continue
        if in_chn_section:
            if "Pipe ChnId" in line:
                continue
            if line.startswith("[") and line.endswith("]") and line != "[CHN]":
                break  # 结束 CHN 段落
            match = re.match(r'^(0\b)\s+\d+\s+\d+\s+\d+\s+(\d+)\s+([\d.]+)', line)
            if match:
                chnid = match.group(1)
                seqnum = int(match.group(2))
                fps = float(match.group(3))
                # 检查 FPS
                if not (MIN_FPS <= fps <= MAX_FPS):
                    logger.error(f"FAIL: CHN{chnid} OutFps = {fps}，不在预期范围 [{MIN_FPS}, {MAX_FPS}]，程序停止")
                    return False
                # 检查 SeqNum 是否递增
                prev = previous_seq_dict.get(chnid)
                if prev is not None:
                    if seqnum <= prev:
                        logger.error(f"断流: CHN{chnid} OutSeqNum 未递增 {prev} → {seqnum}，程序停止")
                        return False
                previous_seq_dict[chnid] = seqnum
                logger.info(f"解析成功: CHN{chnid}, SeqNum={seqnum}, Fps={fps}")
                found_data = True
    if not found_data:
        print("异常：未找到有效数据")
        return False
    return True  # 继续下一次检测

# 检测 SnsMode
def check_sns_mode(tn, EXPECTED_VALUE):
    output = run_command(tn, Attr_CMD)
    if not output:
        print("异常：命令无输出")
        return False

    # 查找 VIN PIPE ATTR 段落
    pipe_attr_section = None
    lines = output.splitlines()
    in_pipe_section = False

    for line in lines:
        if "VIN PIPE ATTR" in line:
            in_pipe_section = True
            continue
        if in_pipe_section:
            if line.strip() == "":
                break  # 空行表示段落结束
            if line.startswith("Pipe "):  # 匹配标题行
                continue
            if re.match(r'^0\b', line.strip()): # 匹配数据行（以数字开头）
                pipe_attr_section = line.strip()
                continue

    if not pipe_attr_section:
        print("未找到 VIN PIPE ATTR 的数据行")
        return False

    # 按空白字符分割字段
    parts = re.split(r'\s+', pipe_attr_section)
    if len(parts) < 9:
        print(f"字段数量不足，无法解析 SnsMode: {pipe_attr_section}")
        return False

    sns_mode = parts[10]  # SnsMode 是第11列（索引10）
    if EXPECTED_VALUE == "SDR":
        expected_sns = "Linear"
    elif EXPECTED_VALUE == "HDR":
        expected_sns = "2Dol"
    if sns_mode != expected_sns:
        logger.error(f"SnsMode 检测失败: PIPE 中为 '{sns_mode}'，预期应为 '{expected_sns}' (因模式={EXPECTED_VALUE})")
        return False
    if sns_mode == expected_sns:
        logger.info(f"SnsMode 检测通过: '{sns_mode}' 符合预期 (模式={EXPECTED_VALUE})")
        return True
    else:
        logger.error(f"SnsMode 检测失败: 实际为 '{sns_mode}'，预期应为 '{expected_sns}' (因模式={EXPECTED_VALUE})")
        return False

# 检测 Mirror
def check_mirror(tn, EXPECTED_VALUE):
    output = run_command(tn, Attr_CMD)
    if not output:
        print("异常：命令无输出")
        return False
    lines = output.splitlines()
    in_pipe_section = False
    for line in lines:
        line = line.strip()
        # 进入 VIN PIPE ATTR 段落
        if "VIN PIPE ATTR" in line:
            in_pipe_section = True
            continue
        if in_pipe_section and "pipe" in line and "Mirror" in line :
            continue    
        if in_pipe_section and re.match(r'^\d', line):
            parts = re.split(r'\s+', line)
            if len(parts) >= 17:  # Mirror 是第18列（索引 17）
                try:
                    mirror_value = int(parts[17])
                    if EXPECTED_VALUE == "Mirror_0":
                        expected_value = 0
                    elif EXPECTED_VALUE == "Mirror_1":
                        expected_value = 1
                    if expected_value is None:
                        print(f"不支持的预期状态: {EXPECTED_VALUE}")
                        return False

                    if mirror_value == expected_value:
                        print(f"Mirror 检测通过: 当前值 = {mirror_value}，符合预期 ({EXPECTED_VALUE})")
                        return True
                    else:
                        print(f"Mirror 检测失败: 当前值 = {mirror_value}，预期应为 {expected_value} ({EXPECTED_VALUE})")
                        return False
                except ValueError:
                    print(f"无法解析 Mirror 值: {parts[17]}")
                    return False
            else:
                print(f"数据字段不足，无法解析 Mirror: {line}")
                return False
    return True    

# 检测 Flip
def check_flip(tn, EXPECTED_VALUE):
    output = run_command(tn, Attr_CMD)
    if not output:
        print("异常：命令无输出")
        return False

    lines = output.splitlines()
    in_chn_section = False
    current_pipe = None  # 新增：记录当前 PIPE 编号

    # 映射 EXPECTED_VALUE 到整数值
    expected_map = {
        "Flip_0": 0,
        "Flip_1": 1
    }
    if EXPECTED_VALUE not in expected_map:
        print(f"不支持的预期状态: {EXPECTED_VALUE}")
        return False
    expected_value = expected_map[EXPECTED_VALUE]

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # 进入 VIN CHN ATTR 段落
        if "VIN CHN ATTR" in line:
            in_chn_section = True
            continue

        if not in_chn_section:
            continue

        # 检测 [PIPE X]
        if line.startswith("[PIPE"):
            match = re.search(r'\[PIPE\s+(\d+)\]', line)
            if match:
                current_pipe = int(match.group(1))
            else:
                current_pipe = None
            continue

        # 跳过表头行（包含 Chn, Enable, Width 等）
        if "Chn" in line and "Enable" in line and "Width" in line:
            continue

        # 只处理当前是 PIPE 0 的数据行
        if current_pipe == 0 and re.match(r'^\d+\b', line):
            parts = re.split(r'\s+', line)
            if len(parts) >= 13:  # Flip 是第13列（索引12）
                try:
                    flip_value = int(parts[12])
                    if flip_value == expected_value:
                        print(f"Flip 检测通过: 当前值 = {flip_value}，符合预期 ({EXPECTED_VALUE})")
                        return True
                    else:
                        print(f"Flip 检测失败: 当前值 = {flip_value}，预期应为 {expected_value} ({EXPECTED_VALUE})")
                        return False
                except ValueError:
                    print(f"无法解析 Flip 值: {parts[12]}")
                    return False
            else:
                print(f"数据字段不足，无法解析 Flip: {line}")
                return False

    # 如果遍历完都没找到 PIPE 0 的数据行
    print("未找到 [PIPE 0] 的有效数据行")
    return False

# 检测 Rotation
def check_rotation(tn, EXPECTED_VALUE):
    output = run_command(tn, Attr_CMD)
    if not output:
        print("异常：命令无输出")
        return False

    lines = output.splitlines()
    in_chn_section = False
    current_pipe = None  # 新增：跟踪当前 PIPE

    # 映射预期字符串到旋转值
    rotation_map = {
        "rotation_0": 0,
        "rotation_90": 90,
        "rotation_180": 180,
        "rotation_270": 270
    }

    if EXPECTED_VALUE not in rotation_map:
        print(f"不支持的预期状态: {EXPECTED_VALUE}")
        return False

    expected_value = rotation_map[EXPECTED_VALUE]

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # 进入 VIN CHN ATTR 段落
        if "VIN CHN ATTR" in line:
            in_chn_section = True
            continue

        if not in_chn_section:
            continue

        # 检测 [PIPE X]
        if line.startswith("[PIPE"):
            match = re.search(r'\[PIPE\s+(\d+)\]', line)
            if match:
                current_pipe = int(match.group(1))
            else:
                current_pipe = None
            continue

        # 跳过表头行
        if "Chn" in line and "Enable" in line and "Width" in line:
            continue

        # 只处理 PIPE 0 的数据行
        if current_pipe == 0 and re.match(r'^\d+\b', line):
            parts = re.split(r'\s+', line)
            if len(parts) >= 14:  # Rotation 是索引 13
                try:
                    rotation_value = int(parts[13])
                    if rotation_value == expected_value:
                        print(f"Rotation 检测通过: 当前值 = {rotation_value}，符合预期 ({EXPECTED_VALUE})")
                        return True
                    else:
                        print(f"Rotation 检测失败: 当前值 = {rotation_value}，预期应为 {expected_value} ({EXPECTED_VALUE})")
                        return False
                except ValueError:
                    print(f"无法解析 Rotation 值: {parts[13]}")
                    return False
            else:
                print(f"数据字段不足，无法解析 Rotation: {line}")
                return False

    # 未找到 PIPE 0 的有效数据
    print("未找到 [PIPE 0] 的 Rotation 数据行")
    return False

# 检测 Crop
def check_crop(tn, EXPECTED_VALUE):
    output = run_command(tn, Attr_CMD)
    if not output:
        print("异常：命令无输出")
        return False

    lines = output.splitlines()
    in_chn_section = False
    current_pipe = None  # ← 关键：跟踪当前 PIPE

    # 映射预期值
    crop_map = {
        "Crop_0": 0,
        "Crop_1": 1
    }
    if EXPECTED_VALUE not in crop_map:
        print(f"不支持的预期状态: {EXPECTED_VALUE}")
        return False
    expected_value = crop_map[EXPECTED_VALUE]

    for line in lines:
        line = line.strip()
        if not line:
            continue

        if "VIN CHN ATTR" in line:
            in_chn_section = True
            continue

        if not in_chn_section:
            continue

        # 捕获 [PIPE X]
        if line.startswith("[PIPE"):
            match = re.search(r'\[PIPE\s+(\d+)\]', line)
            if match:
                current_pipe = int(match.group(1))
            else:
                current_pipe = None
            continue

        # 跳过表头
        if "Chn" in line and "Enable" in line and "Width" in line:
            continue

        # 只处理 PIPE 0 的数据行
        if current_pipe == 0 and re.match(r'^\d+\b', line):
            parts = re.split(r'\s+', line)
            if len(parts) >= 15:  # 至少要有 CropEn（索引14）
                try:
                    # CropEn 是第15列 → 索引 14
                    crop_en_value = int(parts[14])
                    if crop_en_value == expected_value:
                        print(f"CropEn 检测通过: 当前值 = {crop_en_value}，符合预期 ({EXPECTED_VALUE})")
                        return True
                    else:
                        print(f"CropEn 检测失败: 当前值 = {crop_en_value}，预期应为 {expected_value} ({EXPECTED_VALUE})")
                        return False
                except ValueError:
                    print(f"无法解析 CropEn 值: {parts[14]}")
                    return False
            else:
                print(f"数据字段不足，无法解析 CropEn: {line}")
                return False

    print("未找到 [PIPE 0] 的 CropEn 数据行")
    return False

# 检测 aiisp
def check_aiisp(tn,EXPECTED_VALUE):
    output = run_command(tn, AIISP_CMD)
    if not output:
        print("异常：命令无输出")
        return False
    lines = output.splitlines()
    result_lines = []
    for line in lines:
        line = line.strip()
        result_lines.append(line)
        if line.endswith("#"):
            break
        print(line)
    if "axmodel" in "\n".join(output.splitlines()[:10]):
        key_axmodel = "AiNr Enable"
    else:
        key_axmodel = "AiNr Disable"
    if key_axmodel == EXPECTED_VALUE:
        pass
    else:
        print(f"{key_axmodel},检测失败,预期应为{EXPECTED_VALUE}")
    return True

# 登录设备并检测 SDR 模式
def monitor_sdr():
    times = 0
    is_interrupted = False
    tn = login_telnet()
    if not tn:
        print("无法登录设备，程序退出")
        exit(1)
    try:
        while times in range(0, 1):
            times += 1
            if not check_sns_mode(tn, "SDR"):
                is_interrupted = True
                break
    except KeyboardInterrupt:
        print("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        is_interrupted = True
        print(f"发生异常: {e}")
    finally:
        # 关闭 Telnet 连接
        try:
            tn.close()
            # print("Telnet 连接已关闭")
        except:
            print("Telnet 关闭连接时出错")
    return is_interrupted

# 登录设备并检测 HDR 模式
def monitor_hdr():
    times = 0
    is_interrupted = False
    tn = login_telnet()
    if not tn:
        print("无法登录设备，程序退出")
        exit(1)
    try:
        while times in range(0, 1):
            times += 1
            if not check_sns_mode(tn, "HDR"):
                is_interrupted = True
                break
    except KeyboardInterrupt:
        print("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        is_interrupted = True
        print(f"发生异常: {e}")
    finally:
        # 关闭 Telnet 连接
        try:
            tn.close()
            # print("Telnet 连接已关闭")
        except:
            print("Telnet 关闭连接时出错")
    return is_interrupted

# 登录设备并检测 Mirror_0
def monitor_mirror_0():
    times = 0
    is_interrupted = False
    tn = login_telnet()
    if not tn:
        print("无法登录设备，程序退出")
        exit(1)
    try:
        while times in range(0, 1):
            times += 1
            if not check_mirror(tn, "Mirror_0"):
                is_interrupted = True
                break
    except KeyboardInterrupt:
        print("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        is_interrupted = True
        print(f"发生异常: {e}")
    finally:
        # 关闭 Telnet 连接
        try:
            tn.close()
            # print("Telnet 连接已关闭")
        except:
            print("Telnet 关闭连接时出错")
    return is_interrupted

# 登录设备并检测 Mirror_1
def monitor_mirror_1():
    times = 0
    is_interrupted = False
    tn = login_telnet()
    if not tn:
        print("无法登录设备，程序退出")
        exit(1)
    try:
        while times in range(0, 1):
            times += 1
            if not check_mirror(tn, "Mirror_1"):
                is_interrupted = True
                break
    except KeyboardInterrupt:
        print("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        is_interrupted = True
        print(f"发生异常: {e}")
    finally:
        # 关闭 Telnet 连接
        try:
            tn.close()
            # print("Telnet 连接已关闭")
        except:
            print("Telnet 关闭连接时出错")
    return is_interrupted

# 登录设备并检测 Flip_0
def monitor_flip_0():
    times = 0
    is_interrupted = False
    tn = login_telnet()
    if not tn:
        print("无法登录设备，程序退出")
        exit(1)
    try:
        while times in range(0, 1):
            times += 1
            if not check_flip(tn, "Flip_0"):
                is_interrupted = True
                break
    except KeyboardInterrupt:
        print("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        is_interrupted = True
        print(f"发生异常: {e}")
    finally:
        # 关闭 Telnet 连接
        try:
            tn.close()
            # print("Telnet 连接已关闭")
        except:
            print("Telnet 关闭连接时出错")
    return is_interrupted

# 登录设备并检测 Flip_1
def monitor_flip_1():
    times = 0
    is_interrupted = False  
    tn = login_telnet()
    if not tn:
        print("无法登录设备，程序退出")
        exit(1)
    try:
        while times in range(0, 1):
            times += 1
            if not check_flip(tn, "Flip_1"):
                is_interrupted = True
                break
    except KeyboardInterrupt:
        print("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        is_interrupted = True
        print(f"发生异常: {e}")
    finally:
        # 关闭 Telnet 连接
        try:
            tn.close()
            # print("Telnet 连接已关闭")
        except:
            print("Telnet 关闭连接时出错")
    return is_interrupted

# 登录设备并检测 rotation_0
def monitor_rotation_0():
    times = 0
    is_interrupted = False
    tn = login_telnet()
    if not tn:
        print("无法登录设备，程序退出")
        exit(1)
    try:
        while times in range(0, 1):
            times += 1
            if not check_rotation(tn, "rotation_0"):
                is_interrupted = True
                break
    except KeyboardInterrupt:
        print("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        is_interrupted = True
        print(f"发生异常: {e}")
    finally:
        # 关闭 Telnet 连接
        try:
            tn.close()
            # print("Telnet 连接已关闭")
        except:
            print("Telnet 关闭连接时出错")
    return is_interrupted

# 登录设备并检测 rotation_90
def monitor_rotation_90():
    times = 0
    is_interrupted = False
    tn = login_telnet()
    if not tn:
        print("无法登录设备，程序退出")
        exit(1)
    try:
        while times in range(0, 1):
            times += 1
            if not check_rotation(tn, "rotation_90"):
                is_interrupted = True
                break
    except KeyboardInterrupt:
        print("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        is_interrupted = True
        print(f"发生异常: {e}")
    finally:
        # 关闭 Telnet 连接
        try:
            tn.close()
            # print("Telnet 连接已关闭")
        except:
            print("Telnet 关闭连接时出错")
    return is_interrupted

# 登录设备并检测 rotation_180
def monitor_rotation_180():
    times = 0
    is_interrupted = False
    tn = login_telnet()
    if not tn:
        print("无法登录设备，程序退出")
        exit(1)
    try:
        while times in range(0, 1):
            times += 1
            if not check_rotation(tn, "rotation_180"):
                is_interrupted = True
                break
    except KeyboardInterrupt:
        print("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        is_interrupted = True
        print(f"发生异常: {e}")
    finally:
        # 关闭 Telnet 连接
        try:
            tn.close()
            # print("Telnet 连接已关闭")
        except:
            print("Telnet 关闭连接时出错")
    return is_interrupted

# 登录设备并检测 rotation_270
def monitor_rotation_270():
    times = 0
    is_interrupted = False
    tn = login_telnet()
    if not tn:
        print("无法登录设备，程序退出")
        exit(1)
    try:
        while times in range(0, 1):
            times += 1
            if not check_rotation(tn, "rotation_270"):
                is_interrupted = True
                break
    except KeyboardInterrupt:
        print("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        is_interrupted = True
        print(f"发生异常: {e}")
    finally:
        # 关闭 Telnet 连接
        try:
            tn.close()
            # print("Telnet 连接已关闭")
        except:
            print("Telnet 关闭连接时出错")
    return is_interrupted

# 登录设备并检测 Crop_0
def monitor_crop_0():
    times = 0
    is_interrupted = False
    tn = login_telnet()
    if not tn:
        print("无法登录设备，程序退出")
        exit(1)
    try:
        while times in range(0, 1):
            times += 1
            if not check_crop(tn, "Crop_0"):
                is_interrupted = True
                break
    except KeyboardInterrupt:
        print("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        is_interrupted = True
        print(f"发生异常: {e}")
    finally:
        # 关闭 Telnet 连接
        try:
            tn.close()
            # print("Telnet 连接已关闭")
        except:
            print("Telnet 关闭连接时出错")
    return is_interrupted

# 登录设备并检测 Crop_1
def monitor_crop_1():
    times = 0
    is_interrupted = False
    tn = login_telnet()
    if not tn:
        print("无法登录设备，程序退出")
        exit(1)
    try:
        while times in range(0, 1):
            times += 1
            if not check_crop(tn, "Crop_1"):
                is_interrupted = True
                break
    except KeyboardInterrupt:
        print("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        is_interrupted = True
        print(f"发生异常: {e}")
    finally:
        # 关闭 Telnet 连接
        try:
            tn.close()
            # print("Telnet 连接已关闭")
        except:
            print("Telnet 关闭连接时出错")
    return is_interrupted

# 登录设备并检测 fps
def monitor_fps(MIN_FPS, MAX_FPS):
    times = 0
    is_interrupted = False
    tn = login_telnet()
    if not tn:
        print("无法登录设备，程序退出")
        exit(1)
    try:
        while times in range(0, 5):
            times += 1
            if not check_fps(tn, MIN_FPS, MAX_FPS):
                print("FPS 检测失败")
                is_interrupted = True
                # break
    except KeyboardInterrupt:
        print("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        is_interrupted = True
        print(f"发生异常: {e}")
    finally:
        # 关闭 Telnet 连接
        try:
            tn.close()
            # print("Telnet 连接已关闭")
        except:
            print("Telnet 关闭连接时出错")
    return is_interrupted

# 登录设备并检测 aiisp
def monitor_aiisp(EXPECTED_VALUE):
    is_interrupted = False
    tn = login_telnet()
    if not tn:
        print("无法登录设备，程序退出")
        exit(1)
    try:
        if not check_aiisp(tn,EXPECTED_VALUE):
            is_interrupted = True
            exit(1)
    except KeyboardInterrupt:
        print("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        is_interrupted = True
        print(f"发生异常: {e}")
    finally:
        # 关闭 Telnet 连接
        try:
            tn.close()
            # print("Telnet 连接已关闭")
        except:
            print("Telnet 关闭连接时出错")
    return is_interrupted

if __name__ == "__main__":
    tn = login_telnet()
    if not tn:
        print("无法登录设备，程序退出")
        exit(1)
    try:
        count = 1
        count_list = []
        while True:
        # while len(count_list) < 100:
            if count_list != []:
                # print(f"\n第{count_list}次出现检测异常")
                print(f"\n出现异常次数: {len(count_list)}")
            print(f"\n第{count}次检测")
            is_interrupted = monitor_fps(0, 30.5)
            if is_interrupted:
                count_list.append(f"{count}")
            count += 1
            tn.close()
    except KeyboardInterrupt:
        print("\n\n检测已手动停止 (Ctrl+C)")
    except Exception as e:
        print(f"发生异常: {e}")
    finally:
        # 关闭 Telnet 连接
        try:
            tn.close()
            if count_list != []:
                print(f"\n第{count_list}次出现检测异常")
                print(f"\n出现异常次数: {len(count_list)}")
            # print("Telnet 连接已关闭")
        except:
            print("Telnet 关闭连接时出错")



    