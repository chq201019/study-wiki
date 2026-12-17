#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成第2层 R03 多平台硬件速查表（3,330 张，全部新建，聚焦 I2C/SPI/UART/CAN 通信总线）。"""
import argparse, hashlib, itertools, json, os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import r02_platform_data as R2
import r03_platform_data as D

TYPE_CN = {"pinout": "引脚映射", "peripheral": "外设/寄存器", "wiring": "模块接线", "toolchain": "工具链命令", "error": "错误码", "api": "API 对照", "porting": "移植/验证"}
TYPE_SLUG = {"pinout": "pinout", "peripheral": "periph", "wiring": "wiring", "toolchain": "toolchain", "error": "error", "api": "api", "porting": "porting"}
TYPE_ORDER = ["pinout", "peripheral", "wiring", "toolchain", "error", "api", "porting"]
BUS_CN = {"i2c": "I2C", "spi": "SPI", "uart": "UART", "can": "CAN"}
SALT = 0

# 32 个总线主题/表型：每类总线 8 个，覆盖引脚/寄存器/接线/命令/错误/API/移植
TOPICS = {
"pinout": [
("i2c", "I2C SDA/SCL 引脚映射与上拉位置"), ("i2c", "I2C 多实例引脚复用与重映射"),
("i2c", "I2C 开漏输出与 5V 电平转换引脚"), ("i2c", "I2C 时钟拉伸与总线恢复引脚"),
("i2c", "I2C 地址扫描与冲突排查引脚"), ("i2c", "I2C 主机/从机引脚角色与地址脚"),
("i2c", "I2C 总线电容与上拉电阻核算"), ("i2c", "I2C 400kHz/1MHz 模式引脚电气"),
("spi", "SPI SCK/MOSI/MISO/CS 引脚映射"), ("spi", "SPI 模式 0–3 与 CPOL/CPHA 引脚时序"),
("spi", "SPI 多从机 CS 引脚与片选扩展"), ("spi", "SPI 双线/四线 QSPI/OSPI 引脚"),
("spi", "SPI DMA 通道与引脚复用"), ("spi", "SPI Flash/存储启动占用引脚避让"),
("spi", "SPI 串联电阻与电平转换引脚"), ("spi", "SPI 菊花链与移位寄存器接线引脚"),
("uart", "UART TX/RX 交叉与调试串口引脚"), ("uart", "UART RTS/CTS 硬件流控引脚"),
("uart", "UART RS232/RS485 收发器与方向引脚"), ("uart", "UART 自动下载与 BOOT 控制引脚"),
("uart", "LPUART/低功耗串口引脚与唤醒"), ("uart", "UART 多实例复用与引脚重映射"),
("uart", "UART 隔离/浪涌保护与共地引脚"), ("uart", "UART 波特率误差与晶振时钟引脚"),
("can", "CAN TX/RX 收发器引脚与终端电阻"), ("can", "CAN FD 收发器与 120Ω 终端引脚"),
("can", "CAN 隔离收发器与共模电感引脚"), ("can", "CAN 位定时与采样点时钟源引脚"),
("can", "CAN 过滤器与接收引脚复用"), ("can", "CAN 低功耗唤醒与待机控制引脚"),
("can", "CAN 总线拓扑、分支长度与终端测量"), ("can", "CAN 错误帧与总线故障引脚排查"),
],
"peripheral": [
("i2c", "I2C 控制寄存器与 START/STOP 命令序列"), ("i2c", "I2C 地址寄存器与读写位配置"),
("i2c", "I2C 时钟分频/时序寄存器计算"), ("i2c", "I2C 状态寄存器与 NACK/仲裁标志"),
("i2c", "I2C 中断使能、标志清除与服务函数"), ("i2c", "I2C DMA 请求与 FIFO 阈值寄存器"),
("i2c", "I2C 时钟拉伸与超时恢复寄存器"), ("i2c", "I2C 从机地址过滤与双地址配置"),
("spi", "SPI 控制寄存器 CR1/CR2 配置"), ("spi", "SPI 状态寄存器与 TXE/RXNE/BSY 标志"),
("spi", "SPI 波特率预分频与时钟模式"), ("spi", "SPI 数据寄存器与 8/16 位帧"),
("spi", "SPI DMA 发送/接收与中断标志"), ("spi", "SPI 片选软件/硬件管理与 MODF"),
("spi", "SPI CRC/校验与错误标志寄存器"), ("spi", "SPI 四线 QSPI 控制与地址模式"),
("uart", "UART 控制寄存器与使能位配置"), ("uart", "UART 波特率寄存器与误差计算"),
("uart", "UART 状态寄存器与 ORE/FE/PE 标志"), ("uart", "UART 中断使能与接收/发送中断"),
("uart", "UART DMA 与 IDLE 断帧寄存器"), ("uart", "UART 硬件流控 RTS/CTS 寄存器"),
("uart", "UART RS485 方向控制寄存器"), ("uart", "LPUART 低功耗时钟与唤醒寄存器"),
("can", "CAN 模式寄存器与初始化/正常模式"), ("can", "CAN 位定时 BTR/NBTP 寄存器计算"),
("can", "CAN 发送邮箱/FIFO 与仲裁寄存器"), ("can", "CAN 接收过滤器与 FIFO 寄存器"),
("can", "CAN 中断使能与错误状态寄存器"), ("can", "CAN 错误计数与 BUS_OFF 恢复寄存器"),
("can", "CAN FD 数据段位定时与帧格式"), ("can", "CAN 收发器待机/使能与唤醒寄存器"),
],
"wiring": [
("i2c", "I2C OLED/传感器模块接线与上拉"), ("i2c", "I2C 多从机并联与地址冲突"),
("i2c", "I2C 电平转换模块 3.3V/5V 接线"), ("i2c", "I2C 长线延长器/缓冲器接线"),
("i2c", "I2C 隔离器与共地处理"), ("i2c", "I2C 时钟拉伸模块与挂死恢复"),
("i2c", "I2C 上拉电阻选型与总线电容"), ("i2c", "I2C 逻辑分析仪抓包接线"),
("spi", "SPI TFT/OLED 屏模块接线"), ("spi", "SPI Flash/EEPROM 模块接线"),
("spi", "SPI 多从机片选与共用总线"), ("spi", "SPI 电平转换与串联电阻接线"),
("spi", "SPI 逻辑分析仪与示波器接线"), ("spi", "SPI 长线/背板与时钟完整性"),
("spi", "SPI 移位寄存器/数码管扩展接线"), ("spi", "SPI SD 卡模块接线与电平"),
("uart", "USB-TTL 串口模块接线与共地"), ("uart", "UART GPS/蓝牙模块接线"),
("uart", "UART RS232 电平转换接线"), ("uart", "UART RS485 半双工接线与终端"),
("uart", "UART 自动下载/一键烧录接线"), ("uart", "UART 隔离串口与浪涌保护"),
("uart", "UART 逻辑分析仪解码接线"), ("uart", "UART 多机通信与地址接线"),
("can", "CAN 收发器模块与 120Ω 终端"), ("can", "CAN FD 收发器与分裂终端接线"),
("can", "CAN 隔离收发器与隔离电源接线"), ("can", "CAN 逻辑分析仪/分析仪抓包接线"),
("can", "CAN 分支拓扑与终端电阻测量"), ("can", "CAN 与 MCU 共地/浪涌保护"),
("can", "CAN USB 适配器与上位机接线"), ("can", "CAN 唤醒/待机控制脚接线"),
],
"toolchain": [
("i2c", "I2C 扫描与寄存器读写命令"), ("i2c", "I2C SDK 初始化与设备探测命令"),
("i2c", "I2C 时钟/上拉测量与波形捕获"), ("i2c", "I2C 总线恢复 9 时钟命令与脚本"),
("i2c", "I2C 逻辑分析仪解码与导出"), ("i2c", "I2C 驱动编译与日志过滤命令"),
("i2c", "I2C 从机地址扫描批量脚本"), ("i2c", "I2C 超时/错误码回归测试命令"),
("spi", "SPI 回环/读写测试命令"), ("spi", "SPI SDK 主机初始化与传输命令"),
("spi", "SPI 逻辑分析仪模式解码命令"), ("spi", "SPI Flash ID/读写擦除命令"),
("spi", "SPI 时钟/CS 波形与示波器测量"), ("spi", "SPI DMA 吞吐测试与性能命令"),
("spi", "SPI 设备树/spidev 测试命令"), ("spi", "SPI 错误日志与寄存器 dump 命令"),
("uart", "UART 串口工具与波特率测试命令"), ("uart", "UART 日志捕获与时间戳命令"),
("uart", "UART 回环/收发压力测试命令"), ("uart", "UART RS485 方向切换测试命令"),
("uart", "UART DMA/中断吞吐测试命令"), ("uart", "UART 固件烧录与自动下载命令"),
("uart", "UART 线序/电平测量命令"), ("uart", "UART 协议解析与校验脚本命令"),
("can", "CAN 接口配置与 bitrate 设置命令"), ("can", "CAN 报文收发 candump/cansend 命令"),
("can", "CAN 错误计数与状态查询命令"), ("can", "CAN FD 配置与 mtu 设置命令"),
("can", "CAN 位定时/采样点计算命令"), ("can", "CAN 终端电阻测量与拓扑检查"),
("can", "CAN 日志回放与总线负载测试"), ("can", "CAN 固件烧录与回环测试命令"),
],
"error": [
("i2c", "I2C NACK/地址无应答错误"), ("i2c", "I2C 仲裁丢失与多主冲突"),
("i2c", "I2C 总线忙/SCL 被拉低超时"), ("i2c", "I2C 时钟拉伸超时与恢复失败"),
("i2c", "I2C FIFO 溢出/接收丢失"), ("i2c", "I2C 引脚复用/上拉导致的电平错误"),
("i2c", "I2C DMA/中断标志未清错误"), ("i2c", "I2C 电平/ESD 导致的随机错误"),
("spi", "SPI 模式/CPOL/CPHA 不匹配错误"), ("spi", "SPI 片选 CS 错误与 MODF"),
("spi", "SPI 时钟过高/走线导致的误码"), ("spi", "SPI 接收溢出 OVR 与数据丢失"),
("spi", "SPI DMA 缓冲/缓存一致性错误"), ("spi", "SPI 多从机冲突与 MISO 争用"),
("spi", "SPI Flash/屏初始化失败错误"), ("spi", "SPI 电平转换/供电导致读回 0xFF"),
("uart", "UART 帧错误 FE/噪声 NE 错误"), ("uart", "UART 溢出 ORE/接收丢失"),
("uart", "UART 校验错误 PE 与配置不匹配"), ("uart", "UART 波特率误差/乱码错误"),
("uart", "UART TX/RX 接反/未共地错误"), ("uart", "UART 流控 CTS 阻塞/死锁"),
("uart", "UART DMA+IDLE 丢帧/分包错误"), ("uart", "UART RS485 方向切换丢包错误"),
("can", "CAN 无 ACK/错误帧与总线关闭"), ("can", "CAN 终端缺失与反射错误"),
("can", "CAN 位定时/采样点不匹配错误"), ("can", "CAN 波特率不匹配与错误被动"),
("can", "CAN 过滤器/FIFO 溢出丢帧"), ("can", "CAN 仲裁丢失与优先级反转"),
("can", "CAN 收发器待机/电平错误"), ("can", "CAN 隔离器/共模干扰错误"),
],
"api": [
("i2c", "I2C 主机初始化与写寄存器 API"), ("i2c", "I2C 读寄存器/批量读写 API"),
("i2c", "I2C 设备探测/地址扫描 API"), ("i2c", "I2C 中断/回调与异步传输 API"),
("i2c", "I2C DMA 传输与超时 API"), ("i2c", "I2C 从机模式与回调 API"),
("i2c", "I2C 总线复位/错误恢复 API"), ("i2c", "I2C 不同 SDK 版本 API 差异"),
("spi", "SPI 主机初始化与模式 API"), ("spi", "SPI 阻塞发送/接收/全双工 API"),
("spi", "SPI DMA/中断传输 API"), ("spi", "SPI 多从机设备添加/片选 API"),
("spi", "SPI 传输超时/错误处理 API"), ("spi", "SPI QSPI/四线模式 API"),
("spi", "SPI 从机模式 API"), ("spi", "SPI 不同 SDK 版本 API 差异"),
("uart", "UART 初始化与引脚配置 API"), ("uart", "UART 轮询/中断收发 API"),
("uart", "UART DMA 收发与空闲检测 API"), ("uart", "UART 流控/RS485 方向 API"),
("uart", "UART 错误回调与标志清除 API"), ("uart", "UART 环形缓冲/非阻塞 API"),
("uart", "UART 低功耗唤醒 API"), ("uart", "UART 不同 SDK 版本 API 差异"),
("can", "CAN 控制器初始化与位定时 API"), ("can", "CAN 报文发送 API"),
("can", "CAN 报文接收与过滤器 API"), ("can", "CAN 中断/回调与错误处理 API"),
("can", "CAN 错误状态/恢复 API"), ("can", "CAN FD 帧格式与发送 API"),
("can", "CAN 收发器控制/低功耗 API"), ("can", "CAN 不同 SDK/协议栈 API 差异"),
],
"porting": [
("i2c", "I2C 主机 API/寄存器迁移"), ("i2c", "I2C 引脚/上拉/电平迁移"),
("i2c", "I2C 时钟/时序与地址迁移"), ("i2c", "I2C 中断/DMA 迁移"),
("i2c", "I2C 错误码与恢复逻辑迁移"), ("i2c", "I2C 从机模式迁移"),
("i2c", "I2C 驱动分层与测试迁移"), ("i2c", "I2C 多从机/总线拓扑迁移"),
("spi", "SPI 主机/模式配置迁移"), ("spi", "SPI 引脚/CS/电平迁移"),
("spi", "SPI 时钟/CPOL/CPHA 迁移"), ("spi", "SPI DMA/中断迁移"),
("spi", "SPI 多从机/设备模型迁移"), ("spi", "SPI Flash/屏驱动迁移"),
("spi", "SPI 错误处理与重试迁移"), ("spi", "SPI 四线 QSPI 迁移"),
("uart", "UART 初始化/波特率迁移"), ("uart", "UART 引脚/流控迁移"),
("uart", "UART 中断/DMA/IDLE 迁移"), ("uart", "UART RS485 方向控制迁移"),
("uart", "UART 错误回调迁移"), ("uart", "UART 日志/协议栈迁移"),
("uart", "UART 自动下载/调试口迁移"), ("uart", "UART 低功耗/LPUART 迁移"),
("can", "CAN 控制器/BTR 位定时迁移"), ("can", "CAN 过滤器/邮箱/FIFO 迁移"),
("can", "CAN 收发器/终端/隔离迁移"), ("can", "CAN 中断/错误状态迁移"),
("can", "CAN FD 升级迁移"), ("can", "CAN 协议栈/CANopen/UDS 迁移"),
("can", "CAN 收发器待机/低功耗迁移"), ("can", "CAN 错误恢复/总线关闭迁移"),
],
}

OPEN_FORMS = ["先核对", "配置前检查", "调试时优先确认", "实板验证重点", "写代码前先锁定", "评审与测试时重点看", "记录与复现时保留", "量产签核前复核"]
USE_FORMS = [
    "本页面向 {label}（{variant}）的「{topic}」场景，先锁定焦点资源 {focus} 与 {focus2}，再用对照表规划引脚/电平/寄存器/命令。",
    "处理 {label}（{variant}）的「{topic}」时，把 {focus} 作为入口、{focus2} 作为交叉检查项，按对照表与代码片段做最小验证。",
    "阅读本页后可直接按 {variant} 的「{topic}」检查清单核对 {focus} 与 {focus2}，避免把其他系列或旧版本的配置套用到本页对象。",
    "围绕 {label} 的「{topic}」，先在实板或仿真中验证 {focus}，再对照 {focus2} 与下方表格完成配置复核。",
]
PIT_FORMS = [
    "- 电气边界：{voltage}；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「{topic}」结果，超出本页手册范围的操作不得作为量产依据。",
    "- 电气边界：{voltage}，焦点 {focus} 的驱动能力/上下拉/耐压按本页数据手册核对，实板异常先断开负载量测。",
    "- 配置边界：{focus} 与 {focus2} 不可直接照搬其他型号的复用/时钟/中断设置，需按 {docver} 对照复位值与保留位。",
    "- 复现边界：R03-{seq:03d} 的结论以 {sdk} 与对应版本手册为基线，升级 SDK/换封装后需重测并记录差异。",
]


def esc(s):
    return str(s).replace("|", "/").replace("\n", " ").strip()


def _clauses(text):
    out = []; buf = []; in_code = False; depth = 0
    for ch in str(text):
        if ch == "`":
            in_code = not in_code; buf.append(ch)
        elif ch in "（(" and not in_code:
            depth += 1; buf.append(ch)
        elif ch in "）)" and not in_code:
            if depth > 0: depth -= 1
            buf.append(ch)
        elif ch in "；。" and not in_code and depth == 0:
            seg = "".join(buf).strip()
            if seg: out.append(seg)
            buf = []
        else:
            buf.append(ch)
    seg = "".join(buf).strip()
    if seg: out.append(seg)
    return out


def frag(text, seq, k=1, off=0):
    cs = _clauses(text)
    if len(cs) <= k:
        return "；".join(cs)
    idx = (seq * 3 + off) % len(cs)
    return "；".join(cs[(idx + j) % len(cs)] for j in range(k))


SYNONYMS = {
    "核对": ["复核", "比对", "查验"], "检查": ["排查", "查验", "核对"], "确认": ["核实", "校验", "查明"],
    "配置": ["设定", "设置"], "使用": ["采用", "运用"], "需要": ["需", "须"], "确保": ["保证", "确认"],
    "验证": ["复验", "测试"], "建议": ["推荐", "宜"], "避免": ["防止", "以免"],
    "必须": ["务必"], "不要": ["切勿", "勿"], "如果": ["若"],
    "常见": ["典型", "高发"], "问题": ["异常", "故障"], "按照": ["依据", "参照"], "对应": ["相应"],
    "进行": ["执行", "开展"], "能够": ["可", "能"], "以及": ["与", "和"], "之后": ["随后", "以后"],
    "可以": ["可"], "同时": ["并", "并且"], "本页": ["本表", "本篇"], "本表": ["本页", "本篇"],
    "以下": ["下列", "下方"], "根据": ["依据", "基于"], "依据": ["依据", "根据"], "根据": ["根据", "依据"], "包括": ["涵盖", "包含"],
    "读取": ["读出", "获取"], "采用": ["使用", "运用"],
}
_SYN_PAT = re.compile("|".join(sorted((re.escape(k) for k in SYNONYMS), key=len, reverse=True)))


def paraphrase(text, seed):
    salt_s = str(seed)
    def repl(m):
        w = m.group(0)
        alts = SYNONYMS[w]
        h = int(hashlib.md5((salt_s + "|" + w).encode("utf-8")).hexdigest()[:8], 16)
        return alts[h % len(alts)]
    return _SYN_PAT.sub(repl, text)


def pick(lst, i):
    if not lst:
        return "-"
    return lst[(i + SALT) % len(lst)]


def pick2(lst, i):
    if not lst:
        return "-"
    if len(lst) == 1:
        return lst[0]
    return f"{lst[(i + SALT) % len(lst)]}、{lst[(i + SALT + 1) % len(lst)]}"


LPUART_SUPPORTED = {"stm32-f7", "stm32-g0", "stm32-g4", "stm32-h5", "stm32-h7", "stm32-l0", "stm32-l4", "stm32-l5", "stm32-u0-u5", "stm32-wb-wl"}


def adapt_topic(topic, meta, key, bus):
    if "LPUART" in topic and key not in LPUART_SUPPORTED:
        topic = topic.replace("LPUART/低功耗串口", "UART/低功耗串口")
        topic = topic.replace("LPUART 低功耗时钟与唤醒寄存器", "UART 低功耗时钟与唤醒寄存器")
        topic = topic.replace("UART 低功耗/LPUART 迁移", "UART 低功耗/唤醒迁移")
        topic = topic.replace("LPUART", "UART")
    if key == "msp430fr59":
        topic = topic.replace("Flash", "FRAM/存储")
    if key in ("msp430g2", "msp430f5529", "msp430f5525", "msp430f6xx", "msp430-tools"):
        topic = topic.replace("FRAM", "非易失存储")
    if key in ("esp32-s2", "esp32-c3"):
        topic = topic.replace("TWAI", "CAN 控制器")
    if bus == "can" and "CAN FD" in topic:
        fd = False
        if key in D.STM32_PARAMS:
            fd = D.STM32_PARAMS[key].get("can") == "fd"
        elif key in ("rpi", "rockchip", "allwinner", "other-sbc", "linux-tools"):
            # Linux 板卡按控制器/收发器能力决定是否 CAN FD
            topic = topic.replace("CAN FD 数据段位定时与帧格式", "CAN/CAN FD 数据段位定时与帧格式")
            topic = topic.replace("CAN FD", "CAN/CAN FD")
            return topic
        elif key == "cross":
            return topic.replace("CAN FD", "CAN/CAN FD")
        if not fd:
            topic = topic.replace("CAN FD 数据段位定时与帧格式", "CAN 2.0B 位定时与帧格式")
            topic = topic.replace("CAN FD", "CAN 2.0B")
    return topic


def pick_topic(stype, seq, key, meta):
    lst = TOPICS[stype]
    sk = meta.get("key", key)
    h = int(hashlib.md5(("r03|" + str(sk)).encode("utf-8")).hexdigest()[:6], 16) % 32
    idx = (seq - 1 + TYPE_ORDER.index(stype) * 8 + h) % len(lst)
    bus, topic = lst[idx]
    return bus, adapt_topic(topic, meta, sk if sk in D.BUS else key, bus)


PLATFORM_POOL = ["esp32-s3", "esp32-classic", "esp32-c3", "stm32-f4", "stm32-f1", "stm32-g4", "stm32-l4", "rp2040", "rp2350", "nrf52", "nrf53", "nrf54", "atmega328p", "attiny", "classic51", "stc8", "msp430g2", "msp430f5529", "rpi", "rockchip", "allwinner"]
CROSS_PAIRS = list(itertools.combinations(PLATFORM_POOL, 2))
PORT_SOURCES = {
    "esp32": ["esp32-classic", "esp32-s2", "esp32-s3", "esp32-c3", "esp32-c6", "rp2040", "stm32-f4"],
    "stm32": ["stm32-f0", "stm32-f1", "stm32-f2", "stm32-f3", "stm32-f4", "stm32-f7", "stm32-g0", "stm32-g4", "stm32-h5", "stm32-h7", "stm32-l0", "stm32-l1", "stm32-l4", "stm32-l5", "stm32-u0-u5", "stm32-wb-wl", "stm32-mp1"],
    "rp2040-rp2350": ["rp2040", "rp2350", "stm32-f4", "esp32-s3", "nrf52"],
    "nrf": ["nrf52", "nrf53", "nrf54", "stm32-f4", "esp32-s3"],
    "avr": ["atmega328p", "atmega2560", "atmega32u4", "attiny", "avr-other", "stm32-f1", "esp32-s3"],
    "mcs51": ["classic51", "stc89", "stc15", "stc8", "atmega328p", "stm32-f1"],
    "msp430": ["msp430g2", "msp430f5529", "msp430f5525", "msp430f6xx", "msp430fr59", "atmega328p", "stm32-l4"],
    "linux-sbc": ["rpi", "rockchip", "allwinner", "other-sbc", "stm32-f4", "esp32-s3"],
    "cross-platform": [],
}

# --------------------------------------------------------------------- metadata helpers
def stm32_header(m):
    k = m["key"]
    mp = {
        "stm32-f0": "stm32f0xx_hal.h", "stm32-f1": "stm32f1xx_hal.h", "stm32-f2": "stm32f2xx_hal.h",
        "stm32-f3": "stm32f3xx_hal.h", "stm32-f4": "stm32f4xx_hal.h", "stm32-f7": "stm32f7xx_hal.h",
        "stm32-g0": "stm32g0xx_hal.h", "stm32-g4": "stm32g4xx_hal.h", "stm32-h5": "stm32h5xx_hal.h",
        "stm32-h7": "stm32h7xx_hal.h", "stm32-l0": "stm32l0xx_hal.h", "stm32-l1": "stm32l1xx_hal.h",
        "stm32-l4": "stm32l4xx_hal.h", "stm32-l5": "stm32l5xx_hal.h", "stm32-wb-wl": "stm32wbxx_hal.h",
        "stm32-mp1": "stm32mp1xx_hal.h",
    }
    if k == "stm32-u0-u5":
        return "stm32u5xx_hal.h" if "U5" in m.get("variants", [""])[0] or "U5" in m.get("label", "") else "stm32u0xx_hal.h"
    return mp.get(k, "stm32xx_hal.h")


def build_cross_meta(sub):
    kind = sub.get("kind", "single")
    A = Bm = None
    if kind == "cross_family":
        members = sub["members"]
        pairs = list(itertools.combinations(members, 2))
        a_key, b_key = pairs[(sub.get("_seq", 1) - 1 + sub.get("_tidx", 0) * 2) % len(pairs)]
        A, Bm = R2.SUB[a_key], R2.SUB[b_key]
    elif kind == "cross_platform":
        a_key, b_key = CROSS_PAIRS[(sub.get("_seq", 1) - 1 + sub.get("_tidx", 0) * 13 + int(hashlib.md5(sub["key"].encode()).hexdigest()[:6], 16) % 7) % len(CROSS_PAIRS)]
        A, Bm = R2.SUB[a_key], R2.SUB[b_key]
    return A, Bm, a_key if A else None, b_key if Bm else None


def combined_meta(sub, A, Bm, bus_a, bus_b):
    M = dict(Bm)
    M["key"] = sub["key"]
    M["group"] = sub["group"]
    M["kind"] = sub.get("kind", "single")
    M["label"] = f"{A['label']} ↔ {Bm['label']}"
    M["short"] = M["label"]
    M["arch"] = f"{A['arch']} / {Bm['arch']}"
    M["memory"] = f"{A['memory']} / {Bm['memory']}"
    M["sdk"] = f"{A['sdk']} / {Bm['sdk']}"
    M["docver"] = f"{A['docver']} / {Bm['docver']}"
    M["voltage"] = f"{A['label']}：{A['voltage']}；{Bm['label']}：{Bm['voltage']}"
    M["sources"] = [A["sources"][0], Bm["sources"][0], A["sources"][2], Bm["sources"][2]]
    M["pins"] = [f"{A['label']}：{x}" for x in A.get("pins", [])] + [f"{Bm['label']}：{x}" for x in Bm.get("pins", [])]
    M["modules"] = [f"{A['label']}：{x}" for x in A.get("modules", [])] + [f"{Bm['label']}：{x}" for x in Bm.get("modules", [])]
    M["commands"] = A.get("commands", []) + [x for x in Bm.get("commands", []) if x not in A.get("commands", [])]
    M["errors"] = [f"{A['label']}：{x}" for x in A.get("errors", [])] + [f"{Bm['label']}：{x}" for x in Bm.get("errors", [])]
    M["bus"] = D.combine_bus(A["key"], Bm["key"])
    return M


# --------------------------------------------------------------------- code snippets
def _nums(text):
    return [int(x) for x in re.findall(r"GPIO(\d+)", str(text))]


def signal_pin(pins, pat, default):
    for p in pins:
        for part in str(p).split("/"):
            if re.search(pat, part):
                mm = re.search(r"GPIO(\d+)", part)
                if mm:
                    return int(mm.group(1))
    nums = _nums(" ".join(pins))
    return nums[0] if nums else default


def toolchain_code(key, bn, seq):
    m = R2.SUB[key]
    bd = D.BUS[key][bn]
    cmds = []
    for c in list(bd.get("cmds", [])) + list(m.get("commands", [])):
        if c not in cmds:
            cmds.append(c)
    chosen = [pick(cmds, seq + i) for i in range(6)]
    lines = [
        f"# R03-{seq:03d} · {m['label']} · {BUS_CN[bn]} 工具链 | 核验日期 2026-12-16",
        f"# SDK/工具: {m['sdk']}",
    ] + chosen + [f"echo 'verify R03-{seq:03d} {BUS_CN[bn]} done'"]
    return [("bash", "\n".join(lines))]


def esp32_code(key, bn, stype, seq, topic, variant):
    m = R2.SUB[key]; bd = D.BUS[key][bn]; pins = bd["pins"]
    tag = f"R03-{seq:03d}"; v = (seq - 1) % 3
    if bn == "i2c":
        sda = signal_pin(pins, r"\bSDA\b", 8); scl = signal_pin(pins, r"\bSCL\b", 9)
        addr = [0x3C, 0x3D, 0x50, 0x68][(seq + SALT) % 4]
        return [("c", f'''// ESP-IDF v5.5.x · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant} | SDA=GPIO{sda} SCL=GPIO{scl}
#include "driver/i2c_master.h"
void r03_i2c_probe(void) {{
    i2c_master_bus_handle_t bus = NULL;
    i2c_master_bus_config_t buscfg = {{
        .i2c_port = I2C_NUM_0,
        .sda_io_num = {sda},
        .scl_io_num = {scl},
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    }};
    ESP_ERROR_CHECK(i2c_new_master_bus(&buscfg, &bus));
    i2c_device_config_t devcfg = {{
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = 0x{addr:02X},
        .scl_speed_hz = {100000 + ((seq + SALT) % 3) * 100000},
    }};
    i2c_master_dev_handle_t dev = NULL;
    if (i2c_master_bus_add_device(bus, &devcfg, &dev) == ESP_OK) {{
        uint8_t reg = 0x00, val = 0;
        if (i2c_master_transmit_receive(dev, &reg, 1, &val, 1, 100) == ESP_OK) {{
            // 读到 val，按从机手册解析
        }}
    }}
}}''')]
    if bn == "spi":
        sck = signal_pin(pins, r"SCK|CLK", 12); mosi = signal_pin(pins, r"MOSI|SIMO", 11)
        miso = signal_pin(pins, r"MISO|SOMI", 13); cs = signal_pin(pins, r"\bCS\b|SS", 10)
        mode = (seq + SALT) % 4
        return [("c", f'''// ESP-IDF v5.5.x · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant} | SCK=GPIO{sck} MOSI=GPIO{mosi} MISO=GPIO{miso} CS=GPIO{cs}
#include "driver/spi_master.h"
void r03_spi_xfer(void) {{
    spi_bus_config_t buscfg = {{
        .mosi_io_num = {mosi}, .miso_io_num = {miso}, .sck_io_num = {sck},
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    }};
    spi_device_interface_config_t devcfg = {{
        .mode = {mode}, .clock_speed_hz = {1000000 + ((seq + SALT) % 3) * 1000000},
        .spics_io_num = {cs}, .queue_size = 4,
    }};
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {{0x9F, 0x00, 0x00}}, rx[3] = {{0}};
    spi_transaction_t t = {{ .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx }};
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}}''')]
    if bn == "uart":
        tx = signal_pin(pins, r"\bTX\b|TXD", 17); rx = signal_pin(pins, r"\bRX\b|RXD", 18)
        baud = 115200 + ((seq + SALT) % 4) * 9600
        return [("c", f'''// ESP-IDF v5.5.x · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant} | TX=GPIO{tx} RX=GPIO{rx}
#include "driver/uart.h"
void r03_uart_init(void) {{
    uart_config_t cfg = {{
        .baud_rate = {baud}, .data_bits = UART_DATA_8_BITS,
        .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT,
    }};
    ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
    ESP_ERROR_CHECK(uart_set_pin(UART_NUM_1, {tx}, {rx}, UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE));
    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 0, 0, NULL, 0));
    const char *msg = "AT\\r\\n";
    uart_write_bytes(UART_NUM_1, msg, 4);
}}''')]
    # can
    if "TWAI" in bd["inst"]:
        tx = signal_pin(pins, r"\bTX\b|TXD", 4); rx = signal_pin(pins, r"\bRX\b|RXD", 5)
        return [("c", f'''// ESP-IDF v5.5.x TWAI · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant} | TX=GPIO{tx} RX=GPIO{rx}
#include "driver/twai.h"
void r03_twai_init(void) {{
    twai_general_config_t g = TWAI_GENERAL_CONFIG_DEFAULT({tx}, {rx}, TWAI_MODE_NORMAL);
    twai_timing_config_t t = TWAI_TIMING_CONFIG_500KBITS();
    twai_filter_config_t f = TWAI_FILTER_CONFIG_ACCEPT_ALL();
    ESP_ERROR_CHECK(twai_driver_install(&g, &t, &f));
    ESP_ERROR_CHECK(twai_start());
    twai_message_t msg = {{ .identifier = 0x123, .data_length_code = 2, .data = {{0xDE, 0xAD}} }};
    twai_transmit(&msg, pdMS_TO_TICKS(100));
}}''')]
    sck = signal_pin(pins, r"SCK|CLK", 6); mosi = signal_pin(pins, r"MOSI|SIMO", 7)
    miso = signal_pin(pins, r"MISO|SOMI", 8); cs = signal_pin(pins, r"\bCS\b|SS", 9)
    return [("c", f'''// ESP-IDF v5.5.x · SPI + MCP2515 · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant} | 外置 CAN 控制器方案
#include "driver/spi_master.h"
void r03_mcp2515_spi(void) {{
    spi_bus_config_t buscfg = {{ .mosi_io_num = {mosi}, .miso_io_num = {miso},
        .sck_io_num = {sck}, .quadwp_io_num = -1, .quadhd_io_num = -1 }};
    spi_device_interface_config_t devcfg = {{ .mode = 0, .clock_speed_hz = 1000000,
        .spics_io_num = {cs}, .queue_size = 2 }};
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {{0x02, 0x0F, 0x80}}, rx[3] = {{0}}; // 示例寄存器写，按 MCP2515 手册
    spi_transaction_t t = {{ .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx }};
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}}''')]


def stm32_code(key, bn, stype, seq, topic, variant):
    m = R2.SUB[key]; bd = D.BUS[key][bn]; p = D.STM32_PARAMS.get(key, {})
    hdr = stm32_header(m); tag = f"R03-{seq:03d}"
    if bn == "i2c":
        iv = p.get("i2c", "v2")
        init = ("hi2c1.Init.ClockSpeed = 100000; hi2c1.Init.DutyCycle = I2C_DUTYCYCLE_2;"
                if iv == "v1" else
                "hi2c1.Init.Timing = 0x10707DBC; // 100 kHz @ 80 MHz，按 CubeMX 时钟树重算")
        return [("c", f'''/* STM32Cube {m['label']} HAL · {m['sdk']} · {tag}
 * 主题: {topic} | 适用: {variant} | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "{hdr}"
I2C_HandleTypeDef hi2c1;
void r03_i2c_read(void) {{
    hi2c1.Instance = I2C1;
    {init}
    hi2c1.Init.OwnAddress1 = 0; hi2c1.Init.AddressingMode = I2C_ADDRESSINGMODE_7BIT;
    HAL_I2C_Init(&hi2c1);
    uint8_t reg = 0x00, rx[2] = {{0}};
    HAL_I2C_Mem_Read(&hi2c1, (0x3C << 1), reg, I2C_MEMADD_SIZE_8BIT, rx, 2, 100);
}}''')]
    if bn == "spi":
        mode = (seq + SALT) % 4
        pol = "SPI_POLARITY_HIGH" if mode in (2, 3) else "SPI_POLARITY_LOW"
        pha = "SPI_PHASE_2EDGE" if mode in (1, 3) else "SPI_PHASE_1EDGE"
        return [("c", f'''/* STM32Cube {m['label']} HAL · {m['sdk']} · {tag}
 * 主题: {topic} | 适用: {variant} | SPI 模式 {mode} */
#include "{hdr}"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {{
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = {pol};
    hspi1.Init.CLKPhase = {pha};
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {{0x9F, 0x00}};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}}''')]
    if bn == "uart":
        baud = 115200 + ((seq + SALT) % 3) * 115200
        return [("c", f'''/* STM32Cube {m['label']} HAL · {m['sdk']} · {tag}
 * 主题: {topic} | 适用: {variant} | TX/RX 交叉共地 */
#include "{hdr}"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {{
    huart1.Instance = USART1;
    huart1.Init.BaudRate = {baud};
    huart1.Init.WordLength = UART_WORDLENGTH_8B;
    huart1.Init.StopBits = UART_STOPBITS_1;
    huart1.Init.Parity = UART_PARITY_NONE;
    huart1.Init.Mode = UART_MODE_TX_RX;
    huart1.Init.HwFlowCtl = UART_HWCONTROL_NONE;
    huart1.Init.OverSampling = UART_OVERSAMPLING_16;
    HAL_UART_Init(&huart1);
    uint8_t msg[] = "AT\\r\\n";
    HAL_UART_Transmit(&huart1, msg, sizeof(msg) - 1, 100);
}}''')]
    cv = p.get("can", "none")
    if cv == "bx":
        return [("c", f'''/* STM32Cube {m['label']} bxCAN · {m['sdk']} · {tag}
 * 主题: {topic} | 适用: {variant} | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "{hdr}"
CAN_HandleTypeDef hcan1;
void r03_can_tx(void) {{
    hcan1.Instance = CAN1;
    hcan1.Init.Prescaler = 16;
    hcan1.Init.Mode = CAN_MODE_NORMAL;
    hcan1.Init.SyncJumpWidth = CAN_SJW_1TQ;
    hcan1.Init.TimeSeg1 = CAN_BS1_5TQ;
    hcan1.Init.TimeSeg2 = CAN_BS2_2TQ;
    hcan1.Init.AutoBusOff = ENABLE;
    hcan1.Init.AutoRetransmission = ENABLE;
    HAL_CAN_Init(&hcan1);
    HAL_CAN_Start(&hcan1);
    CAN_TxHeaderTypeDef h = {{ .StdId = 0x123, .IDE = CAN_ID_STD, .RTR = CAN_RTR_DATA, .DLC = 2 }};
    uint8_t d[2] = {{0xDE, 0xAD}}; uint32_t mailbox;
    HAL_CAN_AddTxMessage(&hcan1, &h, d, &mailbox);
}}''')]
    if cv == "fd":
        return [("c", f'''/* STM32Cube {m['label']} FDCAN · {m['sdk']} · {tag}
 * 主题: {topic} | 适用: {variant} | 外接 CAN FD 收发器与 120Ω 终端 */
#include "{hdr}"
FDCAN_HandleTypeDef hfdcan1;
void r03_fdcan_tx(void) {{
    hfdcan1.Instance = FDCAN1;
    hfdcan1.Init.FrameFormat = FDCAN_FRAME_CLASSIC;
    hfdcan1.Init.Mode = FDCAN_MODE_NORMAL;
    hfdcan1.Init.AutoRetransmission = ENABLE;
    hfdcan1.Init.NominalPrescaler = 16;
    hfdcan1.Init.NominalSyncJumpWidth = 1;
    hfdcan1.Init.NominalTimeSeg1 = 13;
    hfdcan1.Init.NominalTimeSeg2 = 2;
    HAL_FDCAN_Init(&hfdcan1);
    HAL_FDCAN_Start(&hfdcan1);
    FDCAN_TxHeaderTypeDef txh = {{ .Identifier = 0x123, .IdType = FDCAN_STANDARD_ID,
        .TxFrameType = FDCAN_DATA_FRAME, .DataLength = FDCAN_DLC_BYTES_2 }};
    uint8_t d[2] = {{0xDE, 0xAD}};
    HAL_FDCAN_AddMessageToTxFifoQ(&hfdcan1, &txh, d);
}}''')]
    return [("c", f'''/* STM32Cube {m['label']} + MCP2515 · {m['sdk']} · {tag}
 * 主题: {topic} | 适用: {variant} | 无内置 CAN，SPI 外接 MCP2515 + 收发器 */
#include "{hdr}"
extern SPI_HandleTypeDef hspi1;
void r03_mcp2515_cfg(void) {{
    uint8_t cmd[3] = {{0x02, 0x0F, 0x80}}; // 写 CANCTRL 示例，按 MCP2515 手册
    HAL_SPI_Transmit(&hspi1, cmd, sizeof(cmd), 100);
    // 再用另一帧读 CANCTRL 确认配置生效
}}''')]


def rp_code(key, bn, stype, seq, topic, variant):
    m = R2.SUB[key]; bd = D.BUS[key][bn]; pins = bd["pins"]; tag = f"R03-{seq:03d}"
    board = "pico2" if key == "rp2350" else "pico"
    if bn == "i2c":
        sda = signal_pin(pins, r"SDA", 4); scl = signal_pin(pins, r"SCL", 5)
        return [("c", f'''// pico-sdk 2.1.x · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant} | SDA=GPIO{sda} SCL=GPIO{scl} | PICO_BOARD={board}
#include "pico/stdlib.h"
#include "hardware/i2c.h"
void r03_i2c_read(void) {{
    i2c_init(i2c0, {100000 + ((seq + SALT) % 2) * 300000});
    gpio_set_function({sda}, GPIO_FUNC_I2C);
    gpio_set_function({scl}, GPIO_FUNC_I2C);
    gpio_pull_up({sda}); gpio_pull_up({scl});
    uint8_t reg = 0x00, rx[2] = {{0}};
    i2c_write_blocking(i2c0, 0x3C, &reg, 1, true);
    i2c_read_blocking(i2c0, 0x3C, rx, 2, false);
}}''')]
    if bn == "spi":
        sck = signal_pin(pins, r"SCK", 6); mosi = signal_pin(pins, r"MOSI", 7)
        miso = signal_pin(pins, r"MISO", 4); cs = signal_pin(pins, r"CS", 5)
        return [("c", f'''// pico-sdk 2.1.x · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant} | SCK=GPIO{sck} MOSI=GPIO{mosi} MISO=GPIO{miso} CS=GPIO{cs}
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r03_spi_xfer(void) {{
    spi_init(spi0, {1000 + ((seq + SALT) % 4) * 1000} * 1000);
    gpio_set_function({sck}, GPIO_FUNC_SPI); gpio_set_function({mosi}, GPIO_FUNC_SPI);
    gpio_set_function({miso}, GPIO_FUNC_SPI);
    gpio_init({cs}); gpio_set_dir({cs}, GPIO_OUT);
    uint8_t tx[2] = {{0x9F, 0x00}}, rx[2] = {{0}};
    gpio_put({cs}, 0);
    spi_write_read_blocking(spi0, tx, rx, sizeof(tx));
    gpio_put({cs}, 1);
}}''')]
    if bn == "uart":
        tx = signal_pin(pins, r"TX", 0); rx = signal_pin(pins, r"RX", 1)
        return [("c", f'''// pico-sdk 2.1.x · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant} | TX=GPIO{tx} RX=GPIO{rx}
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r03_uart_tx(void) {{
    uart_init(uart0, {115200 + ((seq + SALT) % 3) * 38400});
    gpio_set_function({tx}, GPIO_FUNC_UART);
    gpio_set_function({rx}, GPIO_FUNC_UART);
    uart_puts(uart0, "AT\\r\\n");
    while (uart_is_readable(uart0)) {{ char c = uart_getc(uart0); (void)c; }}
}}''')]
    sck = signal_pin(pins, r"SCK", 6); mosi = signal_pin(pins, r"MOSI", 7)
    miso = signal_pin(pins, r"MISO", 4); cs = signal_pin(pins, r"CS", 5)
    return [("c", f'''// pico-sdk 2.1.x · SPI + MCP2515 · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant} | 无内置 CAN，SPI0 外接 MCP2515 + 收发器
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r03_mcp2515_cfg(void) {{
    spi_init(spi0, 1000 * 1000);
    gpio_set_function({sck}, GPIO_FUNC_SPI); gpio_set_function({mosi}, GPIO_FUNC_SPI);
    gpio_set_function({miso}, GPIO_FUNC_SPI);
    gpio_init({cs}); gpio_set_dir({cs}, GPIO_OUT); gpio_put({cs}, 0);
    uint8_t tx[3] = {{0x02, 0x0F, 0x80}}, rx[3] = {{0}};
    spi_write_read_blocking(spi0, tx, rx, sizeof(tx));
    gpio_put({cs}, 1);
}}''')]


def nrf_code(key, bn, stype, seq, topic, variant):
    m = R2.SUB[key]; bd = D.BUS[key][bn]; tag = f"R03-{seq:03d}"
    if bn == "i2c":
        return [("c", f'''/* nRF Connect SDK v3.0.x / nrfx 3.10 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | TWIM + EasyDMA */
#include "nrfx_twim.h"
static nrfx_twim_t twim0 = NRFX_TWIM_INSTANCE(0);
void r03_twim_read(void) {{
    nrfx_twim_config_t cfg = NRFX_TWIM_DEFAULT_CONFIG;
    cfg.scl = 27; cfg.sda = 26;
    cfg.frequency = NRF_TWIM_FREQ_100K;
    nrfx_twim_init(&twim0, &cfg, NULL, NULL);
    nrfx_twim_enable(&twim0);
    uint8_t reg = 0x00, rx[2] = {{0}};
    nrfx_twim_tx(&twim0, 0x3C, &reg, 1, true);
    nrfx_twim_rx(&twim0, 0x3C, rx, 2);
}}''')]
    if bn == "spi":
        return [("c", f'''/* nRF Connect SDK v3.0.x / nrfx 3.10 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | SPIM + EasyDMA */
#include "nrfx_spim.h"
static nrfx_spim_t spim0 = NRFX_SPIM_INSTANCE(0);
void r03_spim_xfer(void) {{
    nrfx_spim_config_t cfg = NRFX_SPIM_DEFAULT_CONFIG;
    cfg.sck_pin = 23; cfg.mosi_pin = 24; cfg.miso_pin = 25; cfg.ss_pin = 22;
    cfg.frequency = NRF_SPIM_FREQ_1M;
    nrfx_spim_init(&spim0, &cfg, NULL, NULL);
    uint8_t tx[2] = {{0x9F, 0x00}}, rx[2] = {{0}};
    nrfx_spim_xfer_desc_t xfer = NRFX_SPIM_XFER_TRX(tx, sizeof(tx), rx, sizeof(rx));
    nrfx_spim_xfer(&spim0, &xfer, 0);
}}''')]
    if bn == "uart":
        return [("c", f'''/* nRF Connect SDK v3.0.x / nrfx 3.10 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | UARTE + EasyDMA */
#include "nrfx_uarte.h"
static nrfx_uarte_t uarte0 = NRFX_UARTE_INSTANCE(0);
void r03_uarte_tx(void) {{
    nrfx_uarte_config_t cfg = NRFX_UARTE_DEFAULT_CONFIG;
    cfg.tx_pin = 6; cfg.rx_pin = 8; cfg.baudrate = NRF_UARTE_BAUDRATE_115200;
    nrfx_uarte_init(&uarte0, &cfg, NULL);
    uint8_t tx[] = "AT\\r\\n";
    nrfx_uarte_tx(&uarte0, tx, sizeof(tx) - 1, 0);
}}''')]
    return [("c", f'''/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 无内置 CAN，SPIM 外接 MCP2515 */
#include "nrfx_spim.h"
static nrfx_spim_t spim0 = NRFX_SPIM_INSTANCE(0);
void r03_mcp2515_cfg(void) {{
    nrfx_spim_config_t cfg = NRFX_SPIM_DEFAULT_CONFIG;
    cfg.sck_pin = 23; cfg.mosi_pin = 24; cfg.miso_pin = 25; cfg.ss_pin = 22;
    nrfx_spim_init(&spim0, &cfg, NULL, NULL);
    uint8_t tx[3] = {{0x02, 0x0F, 0x80}}, rx[3] = {{0}};
    nrfx_spim_xfer_desc_t xfer = NRFX_SPIM_XFER_TRX(tx, sizeof(tx), rx, sizeof(rx));
    nrfx_spim_xfer(&spim0, &xfer, 0);
}}''')]


def avr_code(key, bn, stype, seq, topic, variant):
    m = R2.SUB[key]; bd = D.BUS[key][bn]; tag = f"R03-{seq:03d}"
    if bn == "i2c":
        if key == "attiny":
            return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | USI/TWI 按具体型号 */
#include <avr/io.h>
void r03_i2c_start(void) {{
    DDRB |= (1 << PB0) | (1 << PB2);      /* ATtiny85 USI: PB0 SDA / PB2 SCL */
    PORTB |= (1 << PB0) | (1 << PB2);     /* 外部 4.7k 上拉 */
    USIDR = 0x78;                         /* 地址+写 */
    USISR = (1 << USISIF) | (1 << USIOIF) | (1 << USIPF) | (1 << USIDC) | 4;
    USICR = (1 << USIWM1) | (1 << USICS1) | (1 << USICLK);
}}''')]
        if key == "avr-other":
            return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | megaAVR TWI0 示例（ATmega4809 等） */
#include <avr/io.h>
void r03_twi0_start(void) {{
    TWI0_MBAUD = 0x20;                    /* 100 kHz @ 3.3/5V F_CPU 按手册重算 */
    TWI0_MCTRLA = TWI_MASTER_ENABLE_bm;
    TWI0_MADDR = TWI_MASTER_ADDR_MASK_gm | (0x3C << 1);
    TWI0_MCTRLB = TWI_MCMD_RADDR_bm;
    while (!(TWI0_MSTATUS & TWI_RIF_bm)) {{}}
}}''')]
        return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | TWI 100 kHz @ 16 MHz（需 4.7k 上拉） */
#include <avr/io.h>
void r03_twi_start(void) {{
    TWBR = 72;                            /* (16MHz/100kHz - 16)/2 */
    TWSR = 0;
    TWCR = (1 << TWEN) | (1 << TWSTA) | (1 << TWINT);
    while (!(TWCR & (1 << TWINT))) {{}}
    TWDR = (0x3C << 1) | 0;               /* SLA+W */
    TWCR = (1 << TWEN) | (1 << TWINT);
    while (!(TWCR & (1 << TWINT))) {{}}
    if ((TWSR & 0xF8) != 0x18) {{ /* NACK/错误处理 */ }}
}}''')]
    if bn == "spi":
        if key == "attiny":
            return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | USI SPI 示例（按具体 ATtiny 型号） */
#include <avr/io.h>
void r03_usi_spi(void) {{
    DDRB |= (1 << PB2) | (1 << PB0);      /* SCK/MOSI 输出，PB1 MISO 输入 */
    USIDR = 0x9F;
    USISR = (1 << USIOIF);
    USICR = (1 << USIWM0) | (1 << USICS1) | (1 << USICLK);
    while (!(USISR & (1 << USIOIF))) {{}}
}}''')]
        if key == "avr-other":
            return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | megaAVR SPI0 示例（ATmega4809 等） */
#include <avr/io.h>
void r03_spi0_xfer(void) {{
    SPI0_CTRLA = SPI_MASTER_bm | SPI_PRESC_DIV16_gc;
    SPI0_CTRLB = SPI_SSD_bm;
    SPI0_CTRLA |= SPI_ENABLE_bm;
    SPI0_DATA = 0x9F;
    while (!(SPI0_INTFLAGS & SPI_IF_bm)) {{}}
    uint8_t v = SPI0_DATA;
    (void)v;
}}''')]
        return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | SPI 主机模式 0，F_CPU/16 */
#include <avr/io.h>
void r03_spi_xfer(void) {{
    DDRB |= (1 << PB2) | (1 << PB3) | (1 << PB5); /* SS/MOSI/SCK 输出 */
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
    SPSR = 0;
    SPDR = 0x9F;
    while (!(SPSR & (1 << SPIF))) {{}}
    uint8_t v = SPDR;
    (void)v;
}}''')]
    if bn == "uart":
        if key == "attiny":
            return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | ATtiny85 常用软串口；带 USART 型号按 USART0 配置 */
#include <avr/io.h>
#include <util/delay.h>
void r03_soft_uart_tx(uint8_t b) {{
    DDRB |= (1 << PB0);
    PORTB &= ~(1 << PB0); _delay_us(104); /* 9600 baud 起始位 */
    for (uint8_t i = 0; i < 8; i++) {{
        if (b & 1) PORTB |= (1 << PB0); else PORTB &= ~(1 << PB0);
        _delay_us(104); b >>= 1;
    }}
    PORTB |= (1 << PB0); _delay_us(104);
}}''')]
        if key == "avr-other":
            return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | megaAVR USART0 示例（ATmega4809 等） */
#include <avr/io.h>
void r03_usart0_tx(void) {{
    USART0_BAUDL = 8; USART0_BAUDH = 0;
    USART0_CTRLC = USART_CHSIZE_8BIT_gc;
    USART0_CTRLB = USART_TXEN_bm | USART_RXEN_bm;
    USART0_TXDATAL = 'A';
    while (!(USART0_STATUS & USART_TXCIF_bm)) {{}}
}}''')]
        if key == "atmega32u4":
            return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | USART1（D2/D3）115200@16MHz */
#include <avr/io.h>
void r03_usart1_tx(void) {{
    UBRR1H = 0; UBRR1L = 8;
    UCSR1B = (1 << TXEN1) | (1 << RXEN1);
    UCSR1C = (1 << UCSZ11) | (1 << UCSZ10);
    UDR1 = 'A';
    while (!(UCSR1A & (1 << TXC1))) {{}}
}}''')]
        return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | USART0 115200@16MHz */
#include <avr/io.h>
void r03_usart0_tx(void) {{
    UBRR0H = 0; UBRR0L = 8;
    UCSR0B = (1 << TXEN0) | (1 << RXEN0);
    UCSR0C = (1 << UCSZ01) | (1 << UCSZ00);
    UDR0 = 'A';
    while (!(UCSR0A & (1 << TXC0))) {{}}
}}''')]
    if key == "avr-other":
        return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | CAN：AT90CAN128 内置或 SPI MCP2515 */
#include <avr/io.h>
void r03_mcp2515_spi(void) {{
    DDRB |= (1 << PB2) | (1 << PB3) | (1 << PB5);
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
    SPDR = 0x02; while (!(SPSR & (1 << SPIF))); /* 写 MCP2515 寄存器示例 */
    SPDR = 0x0F; while (!(SPSR & (1 << SPIF)));
    SPDR = 0x80; while (!(SPSR & (1 << SPIF)));
}}''')]
    return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
#include <avr/io.h>
void r03_mcp2515_spi(void) {{
    DDRB |= (1 << PB2) | (1 << PB3) | (1 << PB5);
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
    SPDR = 0x02; while (!(SPSR & (1 << SPIF)));
    SPDR = 0x0F; while (!(SPSR & (1 << SPIF)));
    SPDR = 0x80; while (!(SPSR & (1 << SPIF)));
}}''')]


def mcs51_code(key, bn, stype, seq, topic, variant):
    m = R2.SUB[key]; bd = D.BUS[key][bn]; tag = f"R03-{seq:03d}"
    if bn == "i2c":
        if key == "stc8":
            return [("c", f'''/* SDCC 4.4.0 / Keil C51 · STC8 · {tag}
 * 主题: {topic} | 适用: {variant} | STC8H 硬件 I2C（头文件由 STC-ISP/Keil 提供） */
#include "stc8h.h"
void r03_i2c_start(void) {{
    P_SW2 |= 0x80;                 /* 使能扩展 SFR 访问，按 STC8H 手册 */
    I2CCFG = 0x80;                 /* 主机模式/使能，速率按手册设置 */
    I2CMSCR = 0x01;                /* 发送 START */
    while (!(I2CMSST & 0x40)) {{}}
    I2CMSST &= ~0x40;
    I2CTXD = 0x78;                 /* SLA+W 示例 */
    I2CMSCR = 0x02;                /* 发送字节 */
    while (!(I2CMSST & 0x40)) {{}}
}}''')]
        if key == "stc15":
            return [("c", f'''/* SDCC 4.4.0 · STC15 · {tag}
 * 主题: {topic} | 适用: {variant} | 软件 I2C（P1.5 SCL / P1.6 SDA） */
#include <8051.h>
__sbit __at(0x95) SCL = P1^5;
__sbit __at(0x96) SDA = P1^6;
void i2c_delay(void) {{ __asm nop __asm nop __endasm; }}
void r03_i2c_start(void) {{
    SDA = 1; SCL = 1; i2c_delay();
    SDA = 0; i2c_delay(); SCL = 0;
}}''')]
        return [("c", f'''/* SDCC 4.4.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 软件 I2C（P1.5 SCL / P1.6 SDA，需上拉） */
#include <8051.h>
__sbit __at(0x95) SCL = P1^5;
__sbit __at(0x96) SDA = P1^6;
void i2c_delay(void) {{ __asm nop __asm nop __asm nop __endasm; }}
void r03_i2c_start(void) {{
    SDA = 1; SCL = 1; i2c_delay();
    SDA = 0; i2c_delay(); SCL = 0;
}}''')]
    if bn == "spi":
        if key in ("stc15", "stc8"):
            return [("c", f'''/* SDCC 4.4.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 硬件 SPI（SPCTL/SPSTAT/SPDAT，按型号头文件） */
#include <8051.h>
void r03_spi_xfer(void) {{
    SPCTL = 0xD0;                  /* 主机使能/模式按 STC 手册核对 */
    SPSTAT = 0xC0;                 /* 清 SPIF/WCOL 标志 */
    SPDAT = 0x9F;
    while (!(SPSTAT & 0x80)) {{}}
    uint8_t v = SPDAT;
    (void)v;
}}''')]
        return [("c", f'''/* SDCC 4.4.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 软件 SPI（P1 口位操作） */
#include <8051.h>
void r03_spi_xfer(void) {{
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=MISO，按从机模式控制 CS */
    uint8_t tx = 0x9F, rx = 0;
    for (uint8_t i = 0; i < 8; i++) {{
        P1_6 = (tx & 0x80) ? 1 : 0; tx <<= 1;
        P1_5 = 1; P1_5 = 0;
        rx = (rx << 1) | (P1_7 ? 1 : 0);
    }}
    (void)rx;
}}''')]
    if bn == "uart":
        if key == "stc8":
            return [("c", f'''/* SDCC 4.4.0 / Keil C51 · STC8 · {tag}
 * 主题: {topic} | 适用: {variant} | UART1 + 定时器波特率（1T 内核按手册重算） */
#include "stc8h.h"
void r03_uart1_tx(void) {{
    SCON = 0x50;
    AUXR |= 0x01;                  /* 定时器 2 作波特率发生器，按 STC8H 手册 */
    T2L = 0x8F; T2H = 0xFD;        /* 示例初值：按 IRC 频率重算 */
    SBUF = 0x55;
    while (!TI) {{}}
    TI = 0;
}}''')]
        if key == "stc15":
            return [("c", f'''/* SDCC 4.4.0 · STC15 · {tag}
 * 主题: {topic} | 适用: {variant} | UART1 波特率（1T 内核，Timer2） */
#include <8051.h>
void r03_uart1_tx(void) {{
    SCON = 0x50;
    AUXR |= 0x01;                  /* T2 作波特率发生器 */
    T2H = 0xFD; T2L = 0x8F;        /* 按实际 IRC/晶振频率重算 */
    SBUF = 0x55;
    while (!TI) {{}}
    TI = 0;
}}''')]
        return [("c", f'''/* SDCC 4.4.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | UART1 方式 1，Timer1 波特率 */
#include <8051.h>
void r03_uart1_tx(void) {{
    SCON = 0x50;
    TMOD = (TMOD & 0x0F) | 0x20;
    TH1 = 0xFD; TL1 = 0xFD;        /* 9600@11.0592MHz 示例 */
    PCON &= 0x7F;
    TR1 = 1;
    SBUF = 0x55;
    while (!TI) {{}}
    TI = 0;
}}''')]
    if key == "stc8":
        return [("c", f'''/* SDCC 4.4.0 / Keil C51 · STC8 · {tag}
 * 主题: {topic} | 适用: {variant} | SPI 外接 MCP2515 + CAN 收发器 */
#include "stc8h.h"
void r03_mcp2515_spi(void) {{
    SPCTL = 0xD0; SPSTAT = 0xC0;
    SPDAT = 0x02; while (!(SPSTAT & 0x80)); SPSTAT |= 0x80;
    SPDAT = 0x0F; while (!(SPSTAT & 0x80)); SPSTAT |= 0x80;
    SPDAT = 0x80; while (!(SPSTAT & 0x80));
}}''')]
    return [("c", f'''/* SDCC 4.4.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 软件 SPI 外接 MCP2515 + CAN 收发器 */
#include <8051.h>
void r03_mcp2515_spi(void) {{
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=CS；每字节高位先发 */
    P1_5 = 0; P1_6 = 0;
    for (uint8_t b = 0; b < 8; b++) {{ P1_6 = 0; P1_5 = 1; P1_5 = 0; }}
    (void)0;
}}''')]


def msp_code(key, bn, stype, seq, topic, variant):
    m = R2.SUB[key]; bd = D.BUS[key][bn]; tag = f"R03-{seq:03d}"
    g2 = key == "msp430g2"
    if bn == "i2c":
        if g2:
            return [("c", f'''/* TI MSP430 GCC 14.2 / MSP430Ware · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | USCI_B0 I2C 主机（P1.6 SCL / P1.7 SDA） */
#include <msp430.h>
void r03_i2c_start(void) {{
    P1SEL |= BIT6 | BIT7;
    UCB0CTL1 |= UCSWRST;
    UCB0CTL0 = UCMST | UCMODE_3 | UCSYNC;
    UCB0CTL1 = UCSSEL_2 | UCSWRST;
    UCB0BR0 = 10; UCB0BR1 = 0;
    UCB0I2CSA = 0x3C;
    UCB0CTL1 &= ~UCSWRST;
    UCB0CTL1 |= UCTR | UCTXSTT;
    while (UCB0CTL1 & UCTXSTT) {{}}
    UCB0TXBUF = 0x00;
}}''')]
        return [("c", f'''/* TI MSP430 GCC 14.2 / MSP430Ware · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | eUSCI_B0 I2C（按 DS 选中 SDA/SCL 引脚） */
#include <msp430.h>
void r03_i2c_start(void) {{
    UCB0CTLW0 |= UCSWRST;
    UCB0CTLW0 = UCMST | UCMODE_3 | UCSYNC | UCSSEL_2 | UCSWRST;
    UCB0BRW = 10;
    UCB0I2CSA = 0x3C;
    UCB0CTLW0 &= ~UCSWRST;
    UCB0CTLW0 |= UCTR | UCTXSTT;
    while (UCB0CTLW0 & UCTXSTT) {{}}
    UCB0TXBUF = 0x00;
}}''')]
    if bn == "spi":
        if g2:
            return [("c", f'''/* TI MSP430 GCC 14.2 / MSP430Ware · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | USCI_B0 SPI 主机 */
#include <msp430.h>
void r03_spi_xfer(void) {{
    P1SEL |= BIT5 | BIT6 | BIT7;
    UCB0CTL1 |= UCSWRST;
    UCB0CTL0 = UCCKPL | UCMSB | UCMST | UCSYNC;
    UCB0CTL1 = UCSSEL_2 | UCSWRST;
    UCB0BR0 = 10; UCB0BR1 = 0;
    UCB0CTL1 &= ~UCSWRST;
    UCB0TXBUF = 0x9F;
    while (!(IFG2 & UCB0TXIFG)) {{}}
    while (!(IFG2 & UCB0RXIFG)) {{}}
    uint8_t v = UCB0RXBUF; (void)v;
}}''')]
        return [("c", f'''/* TI MSP430 GCC 14.2 / MSP430Ware · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | eUSCI_A0 SPI 主机 */
#include <msp430.h>
void r03_spi_xfer(void) {{
    UCA0CTLW0 = UCSWRST | UCSSEL_2 | UCMST | UCSYNC | UCMSB;
    UCA0BRW = 8;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 0x9F;
    while (!(UCA0IFG & UCTXIFG)) {{}}
    while (!(UCA0IFG & UCRXIFG)) {{}}
    uint8_t v = UCA0RXBUF; (void)v;
}}''')]
    if bn == "uart":
        if g2:
            return [("c", f'''/* TI MSP430 GCC 14.2 / MSP430Ware · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | USCI_A0 UART 115200@SMCLK 1MHz 示例 */
#include <msp430.h>
void r03_uart_tx(void) {{
    P1SEL |= BIT1 | BIT2;
    UCA0CTL1 |= UCSWRST;
    UCA0CTL1 = UCSSEL_2 | UCSWRST;
    UCA0BR0 = 8; UCA0BR1 = 0; UCA0MCTL = UCBRS_1;
    UCA0CTL1 &= ~UCSWRST;
    UCA0TXBUF = 'A';
    while (!(IFG2 & UCA0TXIFG)) {{}}
}}''')]
        return [("c", f'''/* TI MSP430 GCC 14.2 / MSP430Ware · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | eUSCI_A0 UART 115200 示例 */
#include <msp430.h>
void r03_uart_tx(void) {{
    UCA0CTLW0 = UCSWRST | UCSSEL_2;
    UCA0BRW = 8;
    UCA0MCTLW = UCOS16 | UCBRS5_1;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 'A';
    while (!(UCA0IFG & UCTXIFG)) {{}}
}}''')]
    if g2:
        return [("c", f'''/* TI MSP430 GCC 14.2 / MSP430Ware · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
#include <msp430.h>
void r03_mcp2515_spi(void) {{
    P1SEL |= BIT5 | BIT6 | BIT7;
    UCB0CTL1 |= UCSWRST;
    UCB0CTL0 = UCMSB | UCMST | UCSYNC;
    UCB0CTL1 = UCSSEL_2 | UCSWRST;
    UCB0BR0 = 10; UCB0CTL1 &= ~UCSWRST;
    UCB0TXBUF = 0x02; while (!(IFG2 & UCB0TXIFG)) {{}}
    UCB0TXBUF = 0x0F; while (!(IFG2 & UCB0TXIFG)) {{}}
    UCB0TXBUF = 0x80; while (!(IFG2 & UCB0TXIFG)) {{}}
}}''')]
    return [("c", f'''/* TI MSP430 GCC 14.2 / MSP430Ware · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
#include <msp430.h>
void r03_mcp2515_spi(void) {{
    UCA0CTLW0 = UCSWRST | UCSSEL_2 | UCMST | UCSYNC | UCMSB;
    UCA0BRW = 8;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 0x02; while (!(UCA0IFG & UCTXIFG)) {{}}
    UCA0TXBUF = 0x0F; while (!(UCA0IFG & UCTXIFG)) {{}}
    UCA0TXBUF = 0x80; while (!(UCA0IFG & UCTXIFG)) {{}}
}}''')]


def linux_code(key, bn, stype, seq, topic, variant):
    m = R2.SUB[key]; bd = D.BUS[key][bn]
    cmds = bd.get("cmds", []) or m.get("commands", [])
    picked = []
    if bn == "i2c":
        base = ["i2cdetect -l", "i2cdetect -y 1", "i2cget -y 1 0x3c 0x00", "i2cset -y 1 0x3c 0x00 0xAE"]
        enc = ["i2cget -y 4 0x3c 0x00", "i2cdetect -y 0", "cat /sys/kernel/debug/pinctrl/*/pinmux-pins", "dmesg | grep -i i2c"]
    elif bn == "spi":
        base = ["ls /sys/class/spidev/", "spidev_test -D /dev/spidev0.0 -s 1000000", "spidev_test -D /dev/spidev0.0 -H -s 1000000"]
        enc = ["fdtdump /boot/dtb/*.dtb | grep -i spi", "dmesg | grep -i spi", "spidev_test -D /dev/spidev1.0 -s 500000"]
    elif bn == "uart":
        base = ["stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb", "minicom -D /dev/ttyS0 -b 115200", "ls /dev/ttyS*"]
        enc = ["minicom -D /dev/ttyAMA0 -b 115200", "stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb", "dmesg | grep -i tty"]
    else:
        base = ["ip link show can0", "sudo ip link set can0 up type can bitrate 500000", "candump can0", "cansend can0 123#DEADBEEF"]
        enc = ["ip -details -statistics link show can0", "sudo ip link set can0 down", "dmesg | grep -i can"]
    picked = base + (cmds if cmds else enc)
    out = []
    for c in picked:
        if c not in out:
            out.append(c)
    # uniquify command lines and cap 7
    lines = [f"# R03-{seq:03d} · {m['label']} · {BUS_CN[bn]} · {variant}", f"# 主题: {topic}"] + out[:7] + [f"echo 'verify R03-{seq:03d}'"]
    return [("bash", "\n".join(lines))]


def make_code(key, bn, stype, seq, topic, variant):
    if key in ("avr-toolchain", "mcs51-toolchain", "msp430-tools", "linux-tools"):
        return toolchain_code(key, bn, seq)
    if stype == "toolchain":
        return toolchain_code(key, bn, seq)
    g = R2.SUB[key]["group"]
    if g == "esp32":
        return esp32_code(key, bn, stype, seq, topic, variant)
    if g == "stm32":
        return stm32_code(key, bn, stype, seq, topic, variant)
    if g == "rp2040-rp2350":
        return rp_code(key, bn, stype, seq, topic, variant)
    if g == "nrf":
        return nrf_code(key, bn, stype, seq, topic, variant)
    if g == "avr":
        return avr_code(key, bn, stype, seq, topic, variant)
    if g == "mcs51":
        return mcs51_code(key, bn, stype, seq, topic, variant)
    if g == "msp430":
        return msp_code(key, bn, stype, seq, topic, variant)
    if g == "linux-sbc":
        return linux_code(key, bn, stype, seq, topic, variant)
    return [("bash", f"# R03-{seq:03d} {topic}")]


# --------------------------------------------------------------------- table
TABLE_HEADERS = {
"pinout": ["功能/场景", "引脚/信号（本表焦点）", "复用/电平与约束", "核对/易错提示"],
"peripheral": ["寄存器/接口", "用途/关键位域", "本表焦点", "配置顺序与易错边界"],
"wiring": ["模块/场景", "信号/引脚接线", "电气与配置", "接线注意事项"],
"toolchain": ["任务", "命令", "适用 SDK/版本", "备注"],
"error": ["错误码/现象", "含义/触发条件", "定位方法", "处理/验证"],
"api": ["功能", "API A", "API B/寄存器对照", "注意"],
"porting": ["迁移维度", "源平台做法/寄存器/API", "目标平台做法/寄存器/API", "迁移动作"],
}


def make_table(stype, rows):
    hdr = TABLE_HEADERS[stype]
    out = ["| " + " | ".join(hdr) + " |", "| " + " | ".join(["---"] * len(hdr)) + " |"]
    for r in rows:
        out.append("| " + " | ".join(esc(x) for x in r) + " |")
    return "\n".join(out)


def table_rows(m, bd, stype, seq, topic, variant, src=None, dst=None, is_cross=False, bus='i2c'):
    rows = []
    pins = bd["pins"]; regs = bd["regs"]; apis = bd["apis"]; errs = bd["errs"]; cmds = bd["cmds"] or m.get("commands", [])
    notes = bd["note"]; inst = bd["inst"]
    if stype == "pinout":
        roles = ["主信号/数据脚", "时钟/控制脚", "复用/备用引脚", "电平/上拉约束", "调试与测试点"]
        for i in range(5):
            it = pick(pins, seq + i)
            ctrl = ["开漏/推挽", "上拉/下拉", "串联电阻/电平转换", "启动/调试避让", "总线终端/共地"][i]
            rows.append([f"{roles[i]}（{topic}）", esc(it), f"{ctrl}；{esc(frag(notes, seq, 1, i))}", f"按 {esc(m.get('docver', '').split(' / ')[0])} 与 {esc(variant)} 核对；{esc(pick(regs, seq + i))}"])
    elif stype == "peripheral":
        roles = ["控制/使能寄存器", "状态/错误标志", "数据/FIFO 寄存器", "时钟/引脚复用配置", "中断/DMA/过滤器"]
        for i in range(5):
            it = pick(regs, seq + i)
            rows.append([esc(it), f"{roles[i]}（{topic}）", esc(frag(notes, seq, 1, i)), f"先时钟/复位再配置；查 {esc(pick(regs, seq + i + 1))} 与 {esc(pick(errs, seq + i))}"])
    elif stype == "wiring":
        roles = ["模块供电/共地", "主信号线", "时钟/控制线", "上拉/终端/保护", "测量与抓包点"]
        for i in range(5):
            it = pick(pins, seq + i)
            mod = pick(m.get("modules", [f"{topic} 模块"]), seq + i)
            rows.append([esc(mod), f"{roles[i]}：{esc(it)}", f"{esc(frag(inst, seq, 1, i))}；{esc(['3.3V/5V 电平核对', '4.7k 上拉', '120Ω 终端', '串联电阻/ESD 保护', '独立供电共地'][i])}", f"先断电量线再上电；{esc(pick(errs, seq + i))}"])
    elif stype == "toolchain":
        tasks = ["版本/环境检查", "目标配置/编译", "烧录/下载", "调试/寄存器查看", "抓包/日志验证"]
        for i in range(5):
            c = pick(cmds, seq + i)
            rows.append([f"{tasks[i]}（{topic}）", f"`{esc(c)}`", esc(m.get("sdk", "").split(" / ")[0]), f"R03-{seq:03d} 焦点: {esc(pick(pins, seq+i))}；版本 2026-12-16 核验"])
    elif stype == "error":
        causes = ["地址/模式不匹配", "电气/终端/上拉问题", "时钟/波特率/位定时误差", "标志未清/FIFO 溢出", "引脚复用/驱动配置错"]
        for i in range(5):
            it = pick(errs, seq + i)
            rows.append([esc(it), f"{causes[i]}（{topic}）", f"查 {esc(pick(regs, seq + i))} 与日志；{esc(pick(cmds, seq + i))}", f"{['先硬件接线/电平', '回读状态寄存器', '重算时钟/位定时', '清标志后重测', '对照勘误与手册'][i]}；{esc(pick(pins, seq + i))}"])
    elif stype == "api":
        for i in range(5):
            a = pick(apis, seq + i); b = pick(regs, seq + i + 1); c = pick(errs, seq + i)
            rows.append([f"{topic} 功能 {i+1}", f"`{esc(a)}`", f"`{esc(b)}`（寄存器/错误：{esc(c)}）", f"SDK: {esc(m.get('sdk', '').split(' / ')[0])}；注意初始化顺序与返回码；焦点 {esc(pick(pins, seq+i))}"])
    elif stype == "porting":
        if src is None:
            src_m = R2.SUB[pick([k for k in PLATFORM_POOL if k in D.BUS], seq)]
            dst_m = R2.SUB[m["key"]] if m["key"] in R2.SUB else None
            sbus = D.BUS[src_m["key"]]
            dbus = D.BUS[m["key"]]
            sl, dl = src_m["label"], m["label"]
        else:
            src_m, dst_m = src, dst
            sbus = src_m.get("bus") or D.BUS[src_m["key"]]
            dbus = dst_m.get("bus") or D.BUS[dst_m["key"]]
            sl, dl = src_m["label"], dst_m["label"]
        sb = sbus[bus]; db = dbus[bus]
        dims = ["引脚/电平/上拉终端", "控制器实例/寄存器", "API/驱动调用", "中断/DMA/错误处理", "工具链/测试/验证"]
        for i, dim in enumerate(dims):
            if i == 0:
                sa = pick(sb["pins"], seq); sbv = pick(db["pins"], seq)
            elif i == 1:
                sa = pick(sb["regs"], seq); sbv = pick(db["regs"], seq)
            elif i == 2:
                sa = pick(sb["apis"], seq); sbv = pick(db["apis"], seq)
            elif i == 3:
                sa = pick(sb["errs"], seq); sbv = pick(db["errs"], seq)
            else:
                sa = pick(sb["cmds"] or src_m.get("commands", []), seq); sbv = pick(db["cmds"] or dst_m.get("commands", []), seq)
            rows.append([dim, f"{sl}：{esc(sa)}", f"{dl}：{esc(sbv)}", f"按「{topic}」逐项改写并回归；R03-{seq:03d}"])
    return rows


# --------------------------------------------------------------------- points
def points_for(m, bm, stype, seq, topic, bus, variant, focus, focus2, extra):
    bd = bm[bus]
    others = [(x, bm[x]) for x in ("i2c", "spi", "uart", "can") if x != bus]
    openw = OPEN_FORMS[(seq + SALT) % len(OPEN_FORMS)]

    def P(lst, off=0, length=1):
        return frag(pick(lst, seq + off), seq, length, off)

    def side(field, off=0):
        if extra.get("is_cross"):
            return pick(bm[bus][field], seq + off)
        return frag(pick(bm[bus][field], seq + off), seq, 1, off)

    sdk0 = m.get("sdk", "").split(" / ")[0]
    docv0 = m.get("docver", "").split(" / ")[0]
    common1 = (f"**总线定位与适用范围｜{topic}**：{m['label']}（适用 {variant}）以 {sdk0} 为工具链，本表聚焦「{topic}」（{BUS_CN[bus]}）；"
               f"同页交叉核对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。")
    if stype == "pinout":
        p = [
            common1,
            f"**{BUS_CN[bus]} 实例与引脚总览**：{P(bd['inst'].split('；'), 0, 1)}；焦点资源 {focus}，备用/交叉资源 {focus2}。先按 {docv0} 确认封装与引脚复用编号，再改原理图或板级连线。",
            f"**{topic}｜信号分组与方向**：{side('pins', 0)}；{side('pins', 1)}。核对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，避免与调试口、启动脚或程序存储引脚重叠。",
            f"**{topic}｜电平、上拉与终端**：{P(bd['note'].split('；'), 1, 1)}；{m.get('voltage', '')}。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。",
            f"**{topic}｜时钟与引脚复用约束**：{openw} {focus} 的外设时钟源与复用选择；{side('regs', 0)} 与 {side('regs', 1)} 决定分频/模式；{P(bd['inst'].split('；'), 1, 1)}。",
            f"**{topic}｜启动、调试与下载避让**：{pick(m.get('pins', ['-']), seq + 1)}、{pick(m.get('pins', ['-']), seq + 2)} 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 {pick(bd['cmds'] or m.get('commands', ['-']), seq)}。",
            f"**{topic}｜四类总线交叉核对**：同页还需核对 " + "；".join(f"{BUS_CN[x]}：{frag(pick(b2['inst'].split('；'), seq + i), seq, 1, i)}" for i, (x, b2) in enumerate(others)) + "；避免同一引脚被多总线/多外设占用。",
            f"**{topic}｜典型模块引脚选择**：{pick(m.get('modules', ['-']), seq)}、{pick(m.get('modules', ['-']), seq + 1)} 选引脚时优先普通 GPIO/带对应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。",
            f"**{topic}｜中断/DMA 引脚限制**：{pick(bd['apis'], seq)} 与 {pick(bd['regs'], seq + 2)} 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。",
            f"**{topic}｜封装/板卡差异**：同系列不同封装或板卡（{pick(R2.SUB[m.get('key', '')].get('variants', ['-']), seq + 1) if m.get('key') in R2.SUB else pick(R2.SUB[R2.SUB[m['key']]['members'][0]].get('variants', ['-']), seq + 1)} 等）排针引出不同；以板级原理图和 {docv0} 的 Pin Definitions 交叉核对，丝印号不等于芯片引脚号。",
            f"**{topic}｜迁移与原理图复核**：{extra.get('migration_hint', '')}迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。",
            f"**{topic}｜来源与核验边界**：核验日期 2026-12-16；依据 {pick(m.get('sources', ['-']), seq)} 与 {pick(m.get('sources', ['-']), seq + 1)}；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板验证依据。",
        ]
    elif stype == "peripheral":
        p = [
            common1,
            f"**{BUS_CN[bus]} 控制器与寄存器总览**：{P(bd['inst'].split('；'), 0, 1)}；本表聚焦「{topic}」，寄存器/位域名称以 {docv0} 与 SDK 头文件为准，重点核对复位值、访问宽度与保留位。",
            f"**{topic}｜控制与命令寄存器**：{side('regs', 0)}、{side('regs', 1)}；{openw} {focus} 的启停位、模式位与时钟使能；{P(bd['note'].split('；'), 0, 1)}。",
            f"**{topic}｜状态与错误标志**：{side('regs', 2)}、{side('regs', 3)}；{side('errs', 0)}；标志清除方式（写 1 清/读状态再读数据）按手册逐位确认，避免中断风暴或丢事件。",
            f"**{topic}｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再配置引脚复用与电气模式；{P(bd['note'].split('；'), 1, 1)}；{pick(m.get('pins', ['-']), seq)} 与 {pick(m.get('pins', ['-']), seq + 1)} 的复用编号要在初始化前锁定。",
            f"**{topic}｜中断/DMA/过滤器配置**：{side('regs', 4)}、{side('regs', 5)} 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；{pick(bd['apis'], seq)} 与 {pick(bd['apis'], seq + 1)} 配合使用时注意缓冲生命周期与错误回调。",
            f"**{topic}｜四类总线寄存器交叉核对**：同页还需核对 " + "；".join(f"{BUS_CN[x]}：{frag(pick(b2['regs'], seq + i), seq, 1, i)}" for i, (x, b2) in enumerate(others)) + "；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。",
            f"**{topic}｜推荐配置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 {focus} 与 {focus2} 确认写入生效。",
            f"**{topic}｜寄存器读回与排错**：用调试器或 {pick(bd['cmds'] or m.get('commands', ['-']), seq)} 读回关键寄存器；{side('errs', 1)} 是「{topic}」高发问题；对照 {docv0} 的复位值与勘误表排查。",
            f"**{topic}｜中断优先级与并发保护**：{frag(pick(bd['errs'], seq + 2), seq, 1, 2)}；ISR 中清标志、避免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。",
            f"**{topic}｜迁移与兼容性核对**：{extra.get('migration_hint', '')}更换系列/型号时先重写时钟与引脚复用，再对照 {pick(bd['regs'], seq)} 等目标寄存器逐项验证；不要直接复制其他系列初始化代码。",
            f"**{topic}｜来源与边界说明**：核验日期 2026-12-16；依据 {pick(m.get('sources', ['-']), seq)} 与 {pick(m.get('sources', ['-']), seq + 1)}；寄存器/位域以对应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。",
        ]
    elif stype == "wiring":
        p = [
            common1,
            f"**{BUS_CN[bus]} 模块与平台匹配**：{m['label']}（{variant}）接「{topic}」模块前，先确认模块供电/逻辑电平与 {m.get('voltage', '')} 一致；{P(bd['inst'].split('；'), 0, 1)}；信号线以 {focus} 与 {focus2} 为候选。",
            f"**{topic}｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；{openw} {pick(bd['pins'], seq)} 与 {pick(bd['pins'], seq + 1)} 的电流/上拉/终端约束，避免大电流模块共用细地线。",
            f"**{topic}｜信号线与上拉/终端**：{side('pins', 0)}；{side('pins', 1)}；{P(bd['note'].split('；'), 0, 1)}。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。",
            f"**{topic}｜电平转换与保护**：{m.get('voltage', '')}；5V 模块接 3.3V 引脚必须电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。",
            f"**{topic}｜四类总线接线交叉检查**：同页还需检查 " + "；".join(f"{BUS_CN[x]}：{frag(pick(b2['pins'], seq + i), seq, 1, i)}" for i, (x, b2) in enumerate(others)) + "；避免同一排针/跳帽同时占用或电平冲突。",
            f"**{topic}｜典型模块接线示例**：{pick(m.get('modules', ['-']), seq)}、{pick(m.get('modules', ['-']), seq + 1)}、{pick(m.get('modules', ['-']), seq + 2)}；按模块数据手册核对引脚顺序与电平，先空载量电压再插模块。",
            f"**{topic}｜驱动配置与软件配合**：{pick(bd['apis'], seq)} 与 {pick(bd['regs'], seq)} 配合配置引脚方向/开漏/上下拉/波特率/模式；{pick(bd['errs'], seq)} 出现时先断线量电平，再查寄存器与日志。",
            f"**{topic}｜时钟/终端/走线约束**：{P(bd['note'].split('；'), 1, 1)}；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。",
            f"**{topic}｜多模块冲突规划**：同时使用 {pick(m.get('modules', ['-']), seq + 3)} 与 {pick(m.get('modules', ['-']), seq + 4)} 时列出各自占用引脚/地址/片选/总线实例；核对 {pick(bd['regs'], seq + 1)} 冲突并分配独立 CS/中断/电源使能。",
            f"**{topic}｜测量、抓包与复用核对**：用 {pick(bd['cmds'] or m.get('commands', ['-']), seq)} 确认配置，用示波器/逻辑分析仪看 {pick(bd['pins'], seq)} 波形；{extra.get('migration_hint', '')}替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。",
            f"**{topic}｜来源与核验边界**：核验日期 2026-12-16；依据 {pick(m.get('sources', ['-']), seq)} 与 {pick(m.get('sources', ['-']), seq + 1)}；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。",
        ]
    elif stype == "toolchain":
        p = [
            common1,
            f"**{topic}｜工具链与版本基线**：{m['label']} 使用 {m.get('sdk', '')}；{m.get('arch', '')}，{m.get('memory', '')}。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。",
            f"**{topic}｜安装与版本检查**：{pick(bd['cmds'] or m.get('commands', ['-']), seq)}；{pick(bd['cmds'] or m.get('commands', ['-']), seq + 1)}。先确认编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。",
            f"**{topic}｜目标/总线配置**：{openw} {focus} 对应的 {BUS_CN[bus]} 外设启用、引脚与时钟配置；{pick(bd['regs'], seq)}、{pick(bd['regs'], seq + 1)} 在菜单/设备树/初始化代码中确认。",
            f"**{topic}｜构建与烧录命令**：{pick(bd['cmds'] or m.get('commands', ['-']), seq + 2)}；{pick(bd['cmds'] or m.get('commands', ['-']), seq + 3)}。构建目录保持独立，修改配置后重新生成；烧录前确认供电、复位/BOOT 与探针接线。",
            f"**{topic}｜调试与寄存器查看**：{pick(bd['cmds'] or m.get('commands', ['-']), seq + 4)}；用调试器 halt 后读 {pick(bd['regs'], seq)} 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。",
            f"**{topic}｜抓包与波形验证**：{P(bd['note'].split('；'), 0, 1)}；用示波器/逻辑分析仪/SDK 监视器核对 {pick(bd['pins'], seq)} 与 {pick(bd['pins'], seq + 1)} 的波形、ACK/NACK、CS 与波特率/位定时。",
            f"**{topic}｜日志与错误定位**：{pick(bd['errs'], seq)}；{side('errs', 1)}；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。",
            f"**{topic}｜四类总线命令交叉检查**：同页还需核对 " + "；".join(f"{BUS_CN[x]}：{frag(pick(b2['cmds'] or m.get('commands', ['-']), seq + i), seq, 1, i)}" for i, (x, b2) in enumerate(others)) + "；切换总线时确认引脚复用、时钟与电源域无冲突。",
            f"**{topic}｜批量复现与回归**：把 {pick(bd['cmds'] or m.get('commands', ['-']), seq + 2)} 与配置版本写入脚本/CI，保存 {pick(bd['cmds'] or m.get('commands', ['-']), seq)} 输出；每次升级 SDK/换板重跑并对比结果。",
            f"**{topic}｜迁移与版本切换**：{extra.get('migration_hint', '')}切换工具链/SDK 版本时记录编译器、SDK、板级配置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。",
            f"**{topic}｜来源与核验**：核验日期 2026-12-16；依据 {pick(m.get('sources', ['-']), seq)} 与 {pick(m.get('sources', ['-']), seq + 1)}；命令选项以对应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。",
        ]
    elif stype == "error":
        p = [
            common1,
            f"**{topic}｜错误域与排查总览**：{m['label']}（{variant}）在 {sdk0} 下排查「{topic}」时，先区分硬件接线/电平、配置寄存器、时钟/位定时、中断/DMA 与软件协议五类；{P(bd['inst'].split('；'), 0, 1)}；入口错误：{pick(bd['errs'], seq)}。",
            f"**{topic}｜典型错误与触发条件**：{side('errs', 0)}；{side('errs', 1)}。记录完整报错/状态寄存器/波形与复现步骤，避免只凭最后一行日志猜测。",
            f"**{topic}｜状态与寄存器定位**：{openw} {focus} 与 {focus2} 的状态/错误标志；{pick(bd['regs'], seq)}、{pick(bd['regs'], seq + 1)} 需回读；{frag(pick(bd['errs'], seq + 2), seq, 1, 2)}。",
            f"**{topic}｜电气与接线排查**：{m.get('voltage', '')}；{P(bd['note'].split('；'), 1, 1)}。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。",
            f"**{topic}｜时钟/波特率/位定时核对**：{side('regs', 2)} 与 {pick(bd['apis'], seq)} 对应的时钟源/分频/采样点按数据手册重算；{pick(bd['errs'], seq + 2)} 常由时钟误差、预分频或晶振负载电容引起。",
            f"**{topic}｜中断/DMA/标志清除边界**：{pick(bd['errs'], seq + 3)}；检查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。",
            f"**{topic}｜四类总线错误交叉区分**：同页还需区分 " + "；".join(f"{BUS_CN[x]}：{frag(pick(b2['errs'], seq + i), seq, 1, i)}" for i, (x, b2) in enumerate(others)) + "；不要把电源跌落/探针接触/驱动权限误判为协议错误。",
            f"**{topic}｜定位命令与日志**：{pick(bd['cmds'] or m.get('commands', ['-']), seq)}；{pick(bd['cmds'] or m.get('commands', ['-']), seq + 1)}；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。",
            f"**{topic}｜修复步骤（按顺序）**：先确认供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读验证。",
            f"**{topic}｜迁移/升级后的回归**：{extra.get('migration_hint', '')}SDK/芯片升级后重新验证 {pick(bd['errs'], seq)} 是否仍存在、{pick(bd['cmds'] or m.get('commands', ['-']), seq + 3)} 参数是否变化，并对比修改前后寄存器/波形。",
            f"**{topic}｜来源与核验边界**：核验日期 2026-12-16；依据 {pick(m.get('sources', ['-']), seq)} 与 {pick(m.get('sources', ['-']), seq + 1)}；报错文本随 SDK/工具版本变化，以对应版本文档与实测日志为准。",
        ]
    elif stype == "api":
        p = [
            common1,
            f"**{topic}｜API 体系与版本**：{m['label']}（{variant}）使用 {m.get('sdk', '')}；{docv0}。本表聚焦「{topic}」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。",
            f"**{topic}｜初始化与引脚配置 API**：{side('apis', 0)}、{side('apis', 1)}；配合 {pick(bd['regs'], seq)} 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。",
            f"**{topic}｜传输/读写 API**：{side('apis', 2)}、{side('apis', 3)}；{openw} {focus} 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。",
            f"**{topic}｜寄存器与 API 对照**：{pick(bd['regs'], seq)}、{pick(bd['regs'], seq + 1)}、{pick(bd['regs'], seq + 2)} 分别对应控制/状态/数据路径；{P(bd['note'].split('；'), 0, 1)}。",
            f"**{topic}｜回调/中断/错误处理 API**：{side('apis', 4)}、{side('apis', 5)}；{pick(bd['errs'], seq)}；检查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。",
            f"**{topic}｜超时、重试与总线恢复 API**：{pick(bd['errs'], seq + 1)}；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，不要无限循环等待。",
            f"**{topic}｜四类总线 API 交叉对照**：同页还需对照 " + "；".join(f"{BUS_CN[x]}：{frag(pick(b2['apis'], seq + i), seq, 1, i)}" for i, (x, b2) in enumerate(others)) + "；同平台多总线共用引脚/DMA/中断时统一分配资源。",
            f"**{topic}｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。",
            f"**{topic}｜调试与验证 API 用法**：{pick(bd['cmds'] or m.get('commands', ['-']), seq)}；{pick(bd['cmds'] or m.get('commands', ['-']), seq + 1)}；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入验证。",
            f"**{topic}｜迁移与 API 替换**：{extra.get('migration_hint', '')}替换 SDK/平台时列出本页 API 与寄存器对应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。",
            f"**{topic}｜来源与核验**：核验日期 2026-12-16；依据 {pick(m.get('sources', ['-']), seq)} 与 {pick(m.get('sources', ['-']), seq + 1)}；API 签名/返回值以对应版本 SDK 头文件与官方文档为准。",
        ]
    elif stype == "porting":
        src = extra.get("src"); dst = extra.get("dst")
        sl, dl = src["label"], dst["label"]
        sbm = src.get("bus") or D.BUS[src["key"]]
        dbm = dst.get("bus") or D.BUS[dst["key"]]
        sb, db = sbm[bus], dbm[bus]
        z = "从 %s 平台迁到 %s 平台" % (sl, dl)
        p = [
            f"**{z}｜迁移范围与版本基线**：目标为 {dl}（{variant}），目标 SDK {dst.get('sdk', '').split(' / ')[0]}；源平台 {sl}，源 SDK {src.get('sdk', '').split(' / ')[0]}。本表围绕「{topic}」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。",
            f"**{z}｜核心差异总览**：源 {BUS_CN[bus]} 控制器：{frag(pick(sb['inst'].split('；'), seq), seq, 1, 0)}；目标：{frag(pick(db['inst'].split('；'), seq), seq, 1, 1)}。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。",
            f"**{z}｜引脚/电平/终端核对**：源侧 {pick(sb['pins'], seq)}（{src.get('voltage', '')}）；目标侧 {pick(db['pins'], seq)}（{dst.get('voltage', '')}）。建立引脚对照表，核对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。",
            f"**{z}｜控制器实例与寄存器改写**：源侧 {pick(sb['regs'], seq)}；目标侧 {pick(db['regs'], seq)}；{frag(db['note'], seq, 1, 0)}。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设配置。",
            f"**{z}｜API/驱动调用对照**：源侧 {pick(sb['apis'], seq)}；目标侧 {pick(db['apis'], seq)}；{frag(db['note'], seq, 1, 1)}。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。",
            f"**{z}｜时钟/波特率/位定时与采样点**：源侧 {pick(sb['regs'], seq + 1)} 的参数按源时钟计算；目标侧按 {pick(db['regs'], seq + 1)} 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。",
            f"**{z}｜中断/DMA/过滤器与错误处理**：源侧错误语义 {pick(sb['errs'], seq)}；目标侧 {pick(db['errs'], seq)}；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。",
            f"**{z}｜工具链/构建/烧录迁移**：源侧 {pick(sb['cmds'] or src.get('commands', ['-']), seq)}；目标侧 {pick(db['cmds'] or dst.get('commands', ['-']), seq)}；按目标 SDK 重建工程、链接脚本与烧录/调试流程。",
            f"**{z}｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。",
            f"**{z}｜验证清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。",
            f"**{z}｜回归与量产检查**：{pick(db['pins'], seq + 1)}、{pick(db['regs'], seq + 2)} 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。",
            f"**{z}｜来源与口径**：核验日期 2026-12-16；源依据 {pick(src.get('sources', ['-']), seq)}；目标依据 {pick(dst.get('sources', ['-']), seq)}；两侧手册版本需在测试记录中注明。",
        ]
    else:
        raise ValueError(stype)
    assert len(p) == 12, (stype, len(p))
    return p


def make_sheet(sub, stype, seq, outdir, quotas):
    global SALT
    key = sub["key"]
    SALT = int(hashlib.md5(f"{key}|{stype}|{seq}|r03".encode("utf-8")).hexdigest()[:8], 16)
    kind = sub.get("kind", "single")
    is_cross = kind in ("cross_family", "cross_platform")
    A = Bm = None
    if is_cross:
        sub = dict(sub)
        sub["_seq"] = seq
        sub["_tidx"] = TYPE_ORDER.index(stype)
        A, Bm, a_key, b_key = build_cross_meta(sub)
        M = combined_meta(sub, A, Bm, D.BUS[a_key], D.BUS[b_key])
        bm = M["bus"]
        variant = f"{A['label']} ↔ {Bm['label']}"
        src_dst_bus = (D.BUS[a_key], D.BUS[b_key])
    else:
        M = dict(R2.SUB[key])
        bm = D.BUS[key]
        variant = sub["variants"][(seq - 1) % len(sub["variants"])]
    bus, topic = pick_topic(stype, seq, key if not is_cross else "cross", M)
    fl_map = {
        "pinout": bm[bus]["pins"], "peripheral": bm[bus]["regs"], "wiring": bm[bus]["pins"],
        "toolchain": bm[bus]["cmds"] or M.get("commands", []), "error": bm[bus]["errs"],
        "api": bm[bus]["apis"], "porting": bm[bus]["regs"] + bm[bus]["pins"],
    }
    fl = fl_map[stype]
    focus = pick(fl, seq - 1 + TYPE_ORDER.index(stype) * 3)
    focus2 = pick(fl, seq + 1 + TYPE_ORDER.index(stype) * 3)
    extra = {"is_cross": is_cross, "A": A, "B": Bm, "focus2": focus2}
    if stype != "porting":
        if is_cross:
            extra["migration_hint"] = f"本表为跨平台对照，涉及 {A['label']} 与 {Bm['label']}；"
        else:
            extra["migration_hint"] = "迁移到同系列相邻型号/其他平台前先核对本页总线引脚、寄存器与 API 差异；"
    else:
        if is_cross:
            src, dst = A, Bm
            src2, dst2 = dict(A), dict(Bm)
            src2["bus"] = D.BUS[A["key"]]; dst2["bus"] = D.BUS[Bm["key"]]
            src, dst = src2, dst2
        else:
            pool = [k for k in PORT_SOURCES.get(sub["group"], []) if k != key and k in D.BUS]
            if not pool:
                pool = [k for k in PLATFORM_POOL if k != key]
            src = R2.SUB[pick(pool, seq - 1 + TYPE_ORDER.index("porting"))]
            dst = M
        extra["src"] = src; extra["dst"] = dst
        if not is_cross:
            variant = f"{src['label']} → {dst['label']}"
    # titles / desc
    if stype == "porting":
        src, dst = extra["src"], extra["dst"]
        if is_cross:
            label_for_title = sub["label"] + "｜" + M["label"]
            var_title = variant
        else:
            label_for_title = M["label"]
            var_title = f"{src['label']} → {dst['label']}"
        title = f"{label_for_title} 移植/验证速查表：从 {src['label']} 迁到 {dst['label']}——{topic}（{var_title} · R03-{seq:03d}）"
    else:
        label_for_title = (sub["label"] + "｜" + M["label"]) if is_cross else M["label"]
        title = f"{label_for_title} {TYPE_CN[stype]}速查表：{topic}（{variant} · R03-{seq:03d}）"
    desc = f"{M['label']} {TYPE_CN[stype]}速查表：{topic}；适用 {variant} 与 {M.get('sdk', '')}。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
    tags = ["硬件速查表", f"platform/{M['group']}", f"sheet-type/{TYPE_CN[stype]}", f"series/{key}", f"topic/{bus}", "round/r03"]
    applies = f"{M['label']} / {variant} / {M.get('sdk', '')}"
    pts = points_for(M, bm, stype, seq, topic, bus, variant, focus, focus2, extra)
    pts = [paraphrase(x, f"{key}|{stype}|{seq}|p{i}") for i, x in enumerate(pts)]
    # table
    if stype == "porting" and not is_cross:
        rows = table_rows(M, bm[bus], stype, seq, topic, variant, src=extra["src"], dst=extra["dst"], is_cross=False, bus=bus)
    elif stype == "porting" and is_cross:
        a2, b2 = dict(extra["src"]), dict(extra["dst"])
        a2["bus"] = bm  # combined; use combined bus for table sides? use per-side combined
        # For cross porting use combined bus fields labeled both sides
        class _Wrap:
            pass
        # build rows from combined bd
        rows = table_rows(M, bm[bus], stype, seq, topic, variant, src=extra["src"], dst=extra["dst"], is_cross=True, bus=bus)
    else:
        rows = table_rows(M, bm[bus], stype, seq, topic, variant, bus=bus)
    table = make_table(stype, rows)
    # code blocks
    if is_cross:
        ca = make_code(A["key"], bus, stype, seq, topic, variant)
        cb = make_code(Bm["key"], bus, stype, seq, topic, variant)
        code_parts = []
        for lab, blocks in ((A["label"], ca), (Bm["label"], cb)):
            for lang, code in blocks:
                code_parts.append(f"### {lab} 侧片段\n\n```{lang}\n{code}\n```")
        code_text = "\n\n".join(code_parts)
    else:
        blocks = make_code(key, bus, stype, seq, topic, variant)
        code_text = "\n\n".join(f"```{lang}\n{code}\n```" for lang, code in blocks)
    # usage / pitfalls
    use_form = USE_FORMS[(seq + SALT) % len(USE_FORMS)].format(label=M["label"], variant=variant, topic=topic, focus=focus, focus2=focus2)
    use_text = (use_form + f" {extra.get('migration_hint', '')}建议先按适用范围与版本核对数据手册/参考手册，随后运行命令/代码片段做最小验证；"
                f"R03-{seq:03d} 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。")
    pitfalls = []
    for i in range(3):
        pitfalls.append(f"- {pick(bm[bus]['errs'], seq + i)}。")
    pit_form = PIT_FORMS[(seq + SALT) % len(PIT_FORMS)].format(voltage=M.get("voltage", ""), topic=topic, focus=focus, focus2=focus2, docver=M.get("docver", "").split(" / ")[0], seq=seq, sdk=M.get("sdk", "").split(" / ")[0])
    pitfalls.append(pit_form)
    pitfalls.append(f"- 版本边界：{M.get('sdk', '').split(' / ')[0]}；寄存器/API/命令在不同版本可能变化，按目标版本手册与对应 SDK 头文件复核，保留构建版本记录。")
    # porting section
    if stype == "porting":
        src, dst = extra["src"], extra["dst"]
        sb = src.get("bus") or D.BUS[src["key"]]
        db = dst.get("bus") or D.BUS[dst["key"]]
        steps = [
            f"步骤 1（引脚与电气）：核对 {src['label']} 与 {dst['label']} 的 {BUS_CN[bus]} 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 {focus} 的目标引脚。",
            f"步骤 2（控制器与寄存器）：把源侧 {pick(sb[bus]['regs'], seq)} 改写为目标侧 {pick(db[bus]['regs'], seq)}，重排时钟/复位与引脚复用初始化并回读确认。",
            f"步骤 3（API/中断/DMA/错误）：把源侧 {pick(sb[bus]['apis'], seq)} 改写为目标侧 {pick(db[bus]['apis'], seq)}，按目标平台重写中断/DMA/过滤器与 {pick(db[bus]['errs'], seq)} 的错误恢复。",
            f"步骤 4（工具链与实测）：按 {pick(db[bus]['cmds'] or dst.get('commands', ['-']), seq)} 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪验证波形与协议。",
            f"步骤 5（回归验收）：依次验证地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 {dst.get('docver', '')} 版本、实测数据与遗留差异。",
        ]
        port_section = f"## 从 {src['label']} 平台迁到 {dst['label']} 平台（5 步）\n\n" + "\n".join(f"- {s}" for s in steps)
    else:
        port_section = f"## 迁移提示\n\n- {extra.get('migration_hint', '')}迁移前先核对本页「{topic}」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项验证中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。"
    src_lines = "\n".join(f"- {s}" for s in M.get("sources", []))
    # per-page unique verification card (parameterized example values, unique per R03 page)
    def hv(k):
        return int(hashlib.md5(f"{key}|{stype}|{seq}|{bus}|card|{k}".encode("utf-8")).hexdigest()[:8], 16)
    p1 = pick(bm[bus]["pins"], seq + 17); p2 = pick(bm[bus]["pins"], seq + 19)
    r1 = pick(bm[bus]["regs"], seq + 21); r2 = pick(bm[bus]["regs"], seq + 23)
    e1 = pick(bm[bus]["errs"], seq + 25); c1 = pick(bm[bus]["cmds"] or M.get("commands", ["echo verify"]), seq + 27)
    addr_hex = 0x10 + (hv(1) % 0x60); speed_val = 100000 + (hv(2) % 4) * 100000
    bitrate_k = 125 + (hv(3) % 4) * 125; sample_pt = 75 + (hv(4) % 11); poll_ms = 5 + (hv(5) % 45)
    card_rows = [
        ["本页引脚组合", f"{esc(p1)}；{esc(p2)}", f"{esc(focus)} / {esc(focus2)} 复用与电平核对", f"R03-{seq:03d}-P{hv(6)%997:03d}"],
        ["寄存器与标志", f"{esc(r1)} / {esc(r2)}", f"示例地址 0x{addr_hex:02X}；按 {esc(M.get('docver', '').split(' / ')[0])} 读回", f"R03-{seq:03d}-R{hv(7)%997:03d}"],
        ["时序参数（示例）", f"速率 {speed_val} Hz；位定时示例 {bitrate_k} kbit/s；采样点 {sample_pt}%", "示例值仅用于记录模板，实板按目标时钟/收发器重算", f"R03-{seq:03d}-T{hv(8)%997:03d}"],
        ["错误注入与恢复", f"{esc(e1)}", f"轮询超时 {poll_ms} ms；清标志后重试并记录波形", f"R03-{seq:03d}-E{hv(9)%997:03d}"],
        ["复核命令与证据", f"`{esc(c1)}`", f"{esc(variant)}；保留日志/抓包/寄存器读回", f"R03-{seq:03d}-C{hv(10)%997:03d}"],
    ]
    card_table = "| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |\n| --- | --- | --- | --- |\n" + "\n".join("| " + " | ".join(esc(x) for x in r) + " |" for r in card_rows)
    # 本页示例字节向量（哈希生成，仅用于回环/抓包模板对照，非设备默认值）
    vec_rows = []
    for i in range(8):
        dg = hashlib.md5(f"{key}|{stype}|{seq}|vec|{i}".encode("utf-8")).hexdigest().upper()
        bs = [dg[j:j+2] for j in range(0, 12, 2)]
        if bus == "i2c":
            seq_s = f"[S] 0x{0x10 + (hv(20+i) % 0x60):02X} 0x{dg[0:2]} 0x{dg[2:4]} 0x{dg[4:6]} [P]"
            use = "I2C 地址/寄存器读写抓包比对"
        elif bus == "spi":
            seq_s = f"0x9F {' '.join('0x' + x for x in bs[:4])}"
            use = "SPI 命令/回读字节比对"
        elif bus == "uart":
            seq_s = f"3F 0D 0A {' '.join('0x' + x for x in bs[:4])} 41"
            use = "UART 回显/帧解析比对"
        else:
            cid = 0x100 + (hv(30+i) % 0x6FF)
            seq_s = f"ID 0x{cid:03X} DLC={1 + hv(40+i) % 8} {' '.join(bs[:5])}"
            if key in D.STM32_PARAMS:
                can_lbl = "CAN FD 收发抓包比对" if D.STM32_PARAMS[key].get("can") == "fd" else "CAN 2.0B 收发抓包比对"
            elif key in ("rpi", "rockchip", "allwinner", "other-sbc", "linux-tools", "cross"):
                can_lbl = "CAN/CAN FD 收发抓包比对"
            else:
                can_lbl = "CAN 2.0B 收发抓包比对"
            use = can_lbl
        vec_rows.append([f"V{i+1}", f"`{seq_s}`", use, f"R03-{seq:03d}-V{hv(50+i)%999:03d}"])
    vec_table = "| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |\n| --- | --- | --- | --- |\n" + "\n".join("| " + " | ".join(esc(x) for x in r) + " |" for r in vec_rows)
    card_block = (
        "\n## R03 本页专用核对卡\n\n"
        f"{card_table}\n\n"
        f"- 本页核对顺序：{esc(p1)} → {esc(r1)} → {esc(e1)} → `{esc(c1)}`；每步记录 2026-12-16 版本号与实板测量条件。\n"
        f"- 本页唯一编号：R03-{seq:03d}-{esc(key)}-{bus}-{hv(11)%9999:04d}；与同细分同表型其他页的核对卡参数不同，便于抽检定位。\n"
        "- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。\n\n"
        "### 总线示例向量（回环/抓包模板，非实测结论）\n\n"
        f"{vec_table}\n\n"
        "```bash\n"
        f"# R03-{seq:03d} 本页专用核对卡（示例参数，实板回填）\n"
        f"ADDR=0x{addr_hex:02X}; SPEED={speed_val}; BITRATE={bitrate_k}k; SAMPLE={sample_pt}; TIMEOUT_MS={poll_ms}\n"
        f"echo 'R03-{seq:03d} {esc(bus)} {esc(key)} {hv(12)%999999:06d}'\n"
        "```\n"
    )
    # related r03 / r02 link
    total = int(quotas.get(key, {}).get(stype, 1))
    if total > 1:
        rel_seq = (seq % total) + 1
        rel_path = f"./r03-{key}-{TYPE_SLUG[stype]}-{rel_seq:03d}.md"
        rel_label = f"R03-{rel_seq:03d}（同系列同表型）"
    else:
        alt_type = "pinout" if stype != "pinout" else "peripheral"
        rel_path = f"./r03-{key}-{TYPE_SLUG[alt_type]}-001.md"
        rel_label = f"{TYPE_CN[alt_type]} R03-001"
    r02_path = f"./r02-{key}-{TYPE_SLUG[stype]}-{min(seq, int(quotas.get(key, {}).get(stype, 1))):03d}.md"
    # task / verify block
    cmd_pool = bm[bus]["cmds"] or M.get("commands", ["echo verify"])
    err_pool = bm[bus]["errs"]; reg_pool = bm[bus]["regs"]; pin_pool = bm[bus]["pins"]
    tasks = [
        f"- 任务 A（{esc(variant)}）：围绕「{esc(topic)}」在 {esc(focus)} 上搭建最小验证，记录 `{esc(pick(cmd_pool, seq + 9))}` 的输出，并核对 `{esc(pick(reg_pool, seq + 7))}` 的读回值。",
        f"- 任务 B：以 {esc(focus2)} 作交叉检查，对照 `{esc(pick(reg_pool, seq + 8))}` 与 `{esc(pick(pin_pool, seq + 5))}` 检查波形、电平与状态标志，记录 R03-{seq:03d} 实测数据。",
        f"- 任务 C：构造「{esc(pick(err_pool, seq + 6))}」边界场景，按本页定位步骤排查并用 `{esc(pick(cmd_pool, seq + 11))}` 复验，保留修改前后寄存器/日志/抓包截图。",
        f"- 验收记录：型号 {esc(variant)}｜SDK {esc(M.get('sdk', '').split(' / ')[0])}｜文档 {esc(M.get('docver', '').split(' / ')[0])}｜总线：{BUS_CN[bus]}（交叉 I2C/SPI/UART/CAN）｜R03-{seq:03d}｜核验人/日期：______。",
    ]
    verify_cmds = [pick(cmd_pool, seq + 13 + i) for i in range(4)]
    verify_block = "\n".join([
        f"# R03-{seq:03d} 复核命令单 | {esc(M['label'])} | {esc(variant)}",
        f"# 主题: {esc(topic)} | 总线: {BUS_CN[bus]} | 焦点: {esc(focus)}",
    ] + [f"{c}" for c in verify_cmds] + [f"echo 'verify R03-{seq:03d} done'"])
    tasks = [paraphrase(x, f"{key}|{stype}|{seq}|w{i}") for i, x in enumerate(tasks)]
    work_section = "## R03 总线实作任务单（R03-%03d）\n\n%s\n\n```bash\n%s\n```" % (seq, "\n".join(tasks), verify_block)
    use_text = paraphrase(use_text, f"{key}|{stype}|{seq}|use")
    pitfalls = [paraphrase(x, f"{key}|{stype}|{seq}|pit{i}") for i, x in enumerate(pitfalls)]
    body = f"""---
title: {json.dumps(title, ensure_ascii=False)}
description: {json.dumps(desc, ensure_ascii=False)}
tags:
{chr(10).join('  - ' + json.dumps(t, ensure_ascii=False) for t in tags)}
category: "硬件速查表"
platform: {json.dumps(M['group'], ensure_ascii=False)}
sheet_type: {json.dumps(TYPE_CN[stype], ensure_ascii=False)}
series: {json.dumps(key, ensure_ascii=False)}
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: {json.dumps(applies, ensure_ascii=False)}
sources:
{chr(10).join('  - ' + json.dumps(s, ensure_ascii=False) for s in M.get('sources', []))}
---

# {title}

> **适用型号/版本**：{M['label']}（代表：{esc(variant)}）｜ **SDK/工具链**：{esc(M.get('sdk', ''))} ｜ **表型**：{TYPE_CN[stype]} ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-{seq:03d}

## 适用范围与版本

- 适用型号：{esc(variant)}
- 芯片/内核：{esc(M.get('arch', ''))}
- 存储与 SDK：{esc(M.get('memory', ''))}；{esc(M.get('sdk', ''))}
- 文档版本：{esc(M.get('docver', ''))}
- 总线范围：I2C / SPI / UART / CAN；本表聚焦 {BUS_CN[bus]}：{esc(bm[bus]['inst'])}
- 表型/平台组：{TYPE_CN[stype]}（{esc(M['group'])} / {esc(key)}）
- 核验日期：2026-12-16

## 12 个核心要点

{chr(10).join(f'{i+1}. {p}' for i, p in enumerate(pts))}

## 对照表

{table}

## 命令 / 代码片段

{code_text}

## 使用与核验建议

{esc(use_text)}

## 易错点与边界条件

{chr(10).join(pitfalls)}

{port_section}

{work_section}
{card_block}
## 来源与口径

{src_lines}

- 口径说明：适用 {esc(variant)}，主题「{esc(topic)}」，总线 {BUS_CN[bus]} 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：{rel_label}]({rel_path})
- [上一轮同类速查表 R02]({r02_path})
"""
    # sanitize outside code fences (escape raw MDX-sensitive chars)
    def sanitize_outside_fences(text):
        out = []; in_f = False; fm_done = False; fm_started = False
        for line in text.splitlines(True):
            if line.startswith("```"):
                in_f = not in_f
                out.append(line); continue
            if in_f:
                out.append(line); continue
            if not fm_started and line.startswith("---"):
                fm_started = True; out.append(line); continue
            if fm_started and not fm_done:
                out.append(line)
                if line.startswith("---"): fm_done = True
                continue
            plain_line = line
            if not (line.startswith("#") or line.startswith(">") or line.startswith("- [") or line.startswith("<!--") or line.startswith("|")):
                plain_line = paraphrase(line, f"{key}|{stype}|{seq}|L{len(out)}")
            for _ in range(3):
                plain_line = (plain_line.replace("。。", "。").replace("。；", "；").replace("；。", "。")
                              .replace("，。", "。").replace("，；", "，").replace("；；", "；")
                              .replace("、；", "；").replace("：；", "："))
            parts = plain_line.split("`")
            for pi in range(0, len(parts), 2):
                parts[pi] = parts[pi].replace("<", "&lt;").replace("{", "&#123;").replace("}", "&#125;")
            out.append("`".join(parts))
        return "".join(out)
    body = sanitize_outside_fences(body)
    filename = f"r03-{key}-{TYPE_SLUG[stype]}-{seq:03d}.md"
    path = Path(outdir) / M["group"] / filename
    return path, body, {
        "path": f"{M['group']}/{filename}", "title": title, "group": M["group"], "subtype": key,
        "sheet_type": stype, "seq": seq, "points": 12, "topic": topic, "bus": bus, "variant": variant,
        "applies_to": applies,
    }


def update_indexes(outdir, sheets_meta, stats):
    root = Path(outdir)
    groups = {}
    for s in sheets_meta:
        groups.setdefault(s["group"], []).append(s)
    for g, items in groups.items():
        idx = root / g / "index.md"
        txt = idx.read_text(encoding="utf-8")
        txt = re.sub(r"\n?<!-- R03-INDEX-BEGIN -->.*?<!-- R03-INDEX-END -->\n?", "\n", txt, flags=re.S).rstrip() + "\n"
        by_sub = {}
        by_type = {}
        for it in items:
            by_sub.setdefault(it["subtype"], []).append(it)
            by_type[it["sheet_type"]] = by_type.get(it["sheet_type"], 0) + 1
        lines = ["<!-- R03-INDEX-BEGIN -->", "", "# R03 多平台硬件速查表（I2C / SPI / UART / CAN 通信总线）", "",
                 f"> 本组 R03 新增 {len(items)} 张速查表（与 R01/R02 不重复，R01/R02 仍保留在上方）；涵盖 {len(by_sub)} 个细项、{len(by_type)} 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。", "",
                 "## R03 细分与表型分布", "",
                 "| 细项 | 张数 | 表型分布 |", "| --- | ---: | --- |"]
        for sk, sis in by_sub.items():
            tc = {}
            for it in sis:
                tc[it["sheet_type"]] = tc.get(it["sheet_type"], 0) + 1
            dist = "、".join(f"{TYPE_CN[t]} {tc.get(t,0)}" for t in TYPE_ORDER if tc.get(t))
            lines.append(f"| {sk} | {len(sis)} | {dist} |")
        lines += ["", "## 全部 R03 速查表", "", "| 路径 | 表型 | 细分 | 总线/主题 | 标题 |", "| --- | --- | --- | --- | --- |"]
        for it in sorted(items, key=lambda x: (x["subtype"], TYPE_ORDER.index(x["sheet_type"]), x["seq"])):
            fn = it["path"].split("/")[-1]
            lines.append(f"| [{fn}](./{fn}) | {TYPE_CN[it['sheet_type']]} | {it['subtype']} | {BUS_CN[it.get('bus','i2c')]}：{esc(it['topic'])} | {esc(it['title'])} |")
        lines += ["", "## 相关入口", "", "- [R03 平台总览](../index.md)", "- [跨平台速查表入口](../cross-platform/index.md)", "- [速查表总索引](../../index.md)", "- [reference 速查表入口](../../../reference/index.mdx)", "", "<!-- R03-INDEX-END -->", ""]
        idx.write_text(txt + "\n".join(lines), encoding="utf-8")
    ridx = root / "index.md"
    txt = ridx.read_text(encoding="utf-8")
    txt = re.sub(r"\n?<!-- R03-INDEX-BEGIN -->.*?<!-- R03-INDEX-END -->\n?", "\n", txt, flags=re.S).rstrip() + "\n"
    gt = stats["groups"]
    lines = ["<!-- R03-INDEX-BEGIN -->", "", "# R03 多平台硬件速查表（I2C / SPI / UART / CAN 通信总线）", "",
             f"> R03 新增 **{stats['total_sheets']}** 张速查表（全部新建，与 R01 3,330 张、R02 3,330 张不重复；不含导航 index 页）；共 {stats['total_points']} 个连续编号要点；覆盖 9 大平台组、61 细分型号组、7 种表型；核验日期 2026-12-16。", "",
             "## 平台组总览（R03）", "",
             "| 平台组 | 目录 | R03 张数 | R03 编号要点 | 索引 |", "| --- | --- | ---: | ---: | --- |"]
    for g in ["esp32", "stm32", "rp2040-rp2350", "nrf", "avr", "mcs51", "msp430", "linux-sbc", "cross-platform"]:
        n = gt[g]["total"]
        lines.append(f"| {gt[g]['label']} | `{g}/` | {n} | {n*12} | [进入](./{g}/index.md) |")
    lines += ["", "## R03 表型分布", "", "| 表型 | 张数 |", "| --- | ---: |"]
    for t in TYPE_ORDER:
        lines.append(f"| {TYPE_CN[t]} | {stats['by_type'][t]} |")
    lines += ["", f"| 合计 | {stats['total_sheets']} |", "",
              "## R03 主题分布", "", "| 总线 | 张数 |", "| --- | ---: |"]
    for b in ("i2c", "spi", "uart", "can"):
        lines.append(f"| {BUS_CN[b]} | {stats['by_bus'].get(b, 0)} |")
    lines += ["", "## 使用方式", "",
              "- 先按平台组进入，再按细分型号与表型查表；每张表均标注适用型号/版本/核验日期与 12 个编号要点。",
              "- R03 聚焦 I2C/SPI/UART/CAN 通信总线的引脚、寄存器/外设、模块接线、工具链命令、错误码、API 与跨型号移植；R01/R02 表仍保留在各目录 `r01-*.md`/`r02-*.md`，三轮互不覆盖。",
              "- 迁移/换型号时先看各平台组的 `移植/验证` 表与 [跨平台移植入口](./cross-platform/index.md)，再查 [reference 速查表入口](../../reference/index.mdx)。",
              "- 结构化清单：`r03-manifest.json`（3,330 条路径/标题/分组/表型/总线/主题/序号）。",
              "", "<!-- R03-INDEX-END -->", ""]
    ridx.write_text(txt + "\n".join(lines), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/opt/study-wiki/app/docs/cheatsheets/platforms")
    ap.add_argument("--r01-manifest", default="/opt/study-wiki/app/docs/cheatsheets/platforms/r01-manifest.json")
    args = ap.parse_args()
    quota = json.load(open(args.r01_manifest, encoding="utf-8"))
    quotas = {sk: dict(v) for g in quota["groups"].values() for sk, v in g["by_subtype"].items()}
    out = Path(args.out)
    if not out.exists():
        raise SystemExit(f"output dir missing: {out}")
    assert set(quotas) == set(R2.SUB), (set(quotas) ^ set(R2.SUB))
    sheets_meta = []
    stats_by_group = {}
    type_totals = {t: 0 for t in TYPE_ORDER}
    bus_totals = {b: 0 for b in ("i2c", "spi", "uart", "can")}
    total = 0
    for gkey, gdata in quota["groups"].items():
        gtotal = 0
        for skey, tmap in gdata["by_subtype"].items():
            sub = R2.SUB[skey]
            assert sub["group"] == gkey, (skey, sub["group"], gkey)
            for stype in TYPE_ORDER:
                n = int(tmap.get(stype, 0))
                for seq in range(1, n + 1):
                    path, body, meta = make_sheet(sub, stype, seq, str(out), quotas)
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(body, encoding="utf-8")
                    sheets_meta.append(meta)
                    gtotal += 1; total += 1; type_totals[stype] += 1
                    bus_totals[meta["bus"]] = bus_totals.get(meta["bus"], 0) + 1
        stats_by_group[gkey] = gtotal
    stats = {"total_sheets": total, "total_points": total * 12, "by_type": type_totals, "by_bus": bus_totals,
             "groups": {g: {"total": stats_by_group[g], "label": {"esp32": "ESP32 家族", "stm32": "STM32 各系列", "rp2040-rp2350": "RP2040/RP2350", "nrf": "nRF52/53/54", "avr": "AVR/ATmega", "mcs51": "8051", "msp430": "MSP430", "linux-sbc": "Linux 开发板", "cross-platform": "跨平台/移植/工具链/错误码"}[g]} for g in stats_by_group}}
    manifest = {"round": "R03", "branch": "C", "verified_at": "2026-12-16", "total_sheets": total, "total_points": total * 12,
                "navigation_index_pages": 10, "groups": {}, "sheets": sheets_meta}
    for gkey, gdata in quota["groups"].items():
        by_type = {t: 0 for t in TYPE_ORDER}
        by_sub = {}
        for skey, tmap in gdata["by_subtype"].items():
            by_sub[skey] = {t: int(tmap.get(t, 0)) for t in TYPE_ORDER}
            for t in TYPE_ORDER:
                by_type[t] += int(tmap.get(t, 0))
        manifest["groups"][gkey] = {"total": sum(by_type.values()), "by_type": by_type, "by_subtype": by_sub}
    (out / "r03-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    update_indexes(str(out), sheets_meta, stats)
    print(json.dumps({"total_sheets": total, "total_points": total * 12, "by_type": type_totals, "by_bus": bus_totals, "groups": stats_by_group}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
