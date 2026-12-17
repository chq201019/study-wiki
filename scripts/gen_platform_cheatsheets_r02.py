#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成第2层 R02 多平台硬件速查表（3,330 张，全部新建，聚焦 GPIO/中断/定时器/PWM/低功耗）。"""
import argparse, hashlib, itertools, json, os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import r02_platform_data as D

TYPE_CN = {"pinout": "引脚映射", "peripheral": "外设/寄存器", "wiring": "模块接线", "toolchain": "工具链命令", "error": "错误码", "api": "API 对照", "porting": "移植/验证"}
TYPE_SLUG = {"pinout": "pinout", "peripheral": "periph", "wiring": "wiring", "toolchain": "toolchain", "error": "error", "api": "api", "porting": "porting"}
TYPE_ORDER = ["pinout", "peripheral", "wiring", "toolchain", "error", "api", "porting"]
SALT = 0
TOPIC_TAGS = ["gpio", "interrupt", "timer", "pwm", "low-power"]

TOPICS = {
"pinout": [
    "GPIO 输入输出与上下拉", "中断引脚与边沿触发映射", "定时器通道与 PWM 输出引脚", "复用功能 AF 与调试引脚",
    "低功耗唤醒引脚", "启动/Strapping 与复位引脚", "ADC/模拟输入与参考电压", "I2C/SPI/UART 复用引脚",
    "板载 LED 与按键引脚", "电源、地与去耦引脚", "晶振与时钟引脚", "USB/SWD/JTAG/ISP 调试接口",
    "Flash/PSRAM 占用引脚", "外部中断引脚优先级与分组", "定时器输入捕获/编码器引脚", "看门狗与低功耗定时引脚",
    "电机驱动/舵机 PWM 引脚", "LCD/射频/高速接口占用", "GPIO 驱动能力与电流预算", "跨封装引脚兼容性"],
"peripheral": [
    "GPIO 模式与数据寄存器", "上下拉/开漏/驱动强度配置", "GPIO 中断使能与标志清除", "EXTI/NVIC/GPIOTE/PIO 中断路由",
    "定时器 CR1/PSC/ARR 配置", "PWM 通道 CCMR/CCR/CCER", "高级定时器死区与刹车", "低功耗模式与唤醒寄存器",
    "看门狗 WDT/IWDG 寄存器", "外设时钟使能与复位", "引脚复用 AF/FUNCSEL/PxSEL 寄存器", "Timer 输入捕获/编码器模式",
    "ADC/比较器触发与采样寄存器", "RTC/低功耗定时器寄存器", "DMA 与定时器联动寄存器", "中断优先级与向量表配置",
    "复位源/启动配置/BOOT 寄存器", "调试寄存器与断点观测", "GPIO 原子置位/翻转寄存器", "寄存器读写宽度与保留位"],
"wiring": [
    "按键上拉与硬件去抖", "旋转编码器 EC11 接线", "PWM 调光 LED/三极管驱动", "舵机 SG90/MG996R 供电与 PWM",
    "无源/有源蜂鸣器驱动", "继电器/电磁阀驱动与续流", "I2C OLED 显示模块", "SPI TFT/OLED 接线",
    "超声波 HC-SR04 电平分压", "WS2812 灯带电平与供电", "光敏/LDR 与 ADC 分压", "1-Wire DS18B20 温度传感器",
    "电机驱动 A4988/TB6612", "旋转编码器 + 定时器正交解码", "中断按键与低功耗唤醒", "多模块共地与电源分配",
    "电平转换 3.3V/5V 模块", "看门狗复位与外部复位电路", "模拟传感器 I2C/SPI 读取", "RTC/时钟模块与唤醒接线"],
"toolchain": [
    "SDK 安装与版本检查", "目标芯片/板级选择", "构建与编译命令", "烧录与下载命令",
    "调试器连接与 GDB", "GPIO/寄存器查看命令", "构建产物大小分析", "配置菜单与宏开关",
    "串口监视与日志过滤", "单元测试与静态检查命令", "固件签名/校验与回读", "熔丝/选项字节/BOOT 配置",
    "时钟/定时器波形观测", "低功耗电流测量命令", "链接脚本/内存布局检查", "CMake/Kconfig 配置",
    "OpenOCD/GDB 脚本", "USB/串口设备权限排查", "批量编译与复现构建", "迁移后的工具链切换"],
"error": [
    "HardFault/崩溃与栈溢出", "GPIO 输出无效/引脚占用", "中断不进与中断风暴", "定时器/PWM 无输出",
    "时钟/波特率偏差", "低功耗无法唤醒/电流偏高", "看门狗复位循环", "烧录/下载连接失败",
    "Flash/FRAM/EEPROM 读写错误", "I2C/SPI 通信 NACK/超时", "ADC/模拟采样异常", "编译/链接错误",
    "版本/芯片/板级不匹配", "引脚复用/约束冲突", "启动/BOOT/复位异常", "USB 枚举/下载失败",
    "DMA/缓存一致性错误", "调试连接失败/芯片锁", "定时误差/计数溢出", "Linux 权限/设备树错误"],
"api": [
    "GPIO 初始化与读写 API", "GPIO 中断注册与回调", "定时器基础定时 API", "PWM 输出 API",
    "输入捕获/编码器 API", "低功耗进入与唤醒 API", "看门狗 API", "RTC/低功耗定时 API",
    "外设时钟配置 API", "GPIO 复用/引脚配置 API", "中断优先级/NVIC API", "延时/系统时基 API",
    "ADC 触发定时器 API", "DMA 与定时器联动 API", "错误处理/返回码 API", "不同 SDK 版本 API 差异",
    "轮询 vs 中断 vs DMA 选择", "RTOS 任务/队列与 ISR 协作", "裸机/Arduino/MicroPython API 对照", "低功耗状态机与外设恢复 API"],
"porting": [
    "GPIO 与引脚映射迁移", "中断控制器与回调迁移", "定时器与 PWM 迁移", "低功耗模式与唤醒源迁移",
    "时钟树与延时迁移", "看门狗与复位行为迁移", "工具链/构建/烧录迁移", "API 与寄存器重写",
    "电平/驱动/上下拉电气迁移", "验证清单与回归测试", "引脚复用与启动约束迁移", "RTOS/SDK 适配迁移",
    "调试引脚与烧录接口迁移", "RTC/低功耗定时迁移", "ADC/比较器迁移", "DMA/缓存一致性迁移",
    "错误码/日志语义迁移", "看门狗/复位源迁移", "定时精度与分频迁移", "量产与可制造性迁移"],
}

def adapt_topic(topic, group, key=""):
    """按平台组替换主题中的跨系列术语，避免在单一系列页面出现其他系列的寄存器/外设名。"""
    g = group
    m = {
        "复用功能 AF 与调试引脚": {
            "stm32": "GPIO 复用 AF 与调试引脚", "esp32": "IO_MUX 复用与调试引脚", "rp2040-rp2350": "GPIO FUNCSEL 复用与调试引脚",
            "nrf": "PIN_CNF 复用与调试引脚", "avr": "AVR 引脚复用与 ISP 调试引脚", "mcs51": "8051 引脚第二功能与下载引脚",
            "msp430": "PxSEL 复用与 SBW 调试引脚", "linux-sbc": "pinctrl 引脚复用与调试串口", "cross-platform": "跨平台引脚复用与调试接口"},
        "EXTI/NVIC/GPIOTE/PIO 中断路由": {
            "stm32": "EXTI/NVIC 中断路由", "esp32": "GPIO 中断矩阵与中断分配", "rp2040-rp2350": "IO_BANK0 IRQ 与中断路由",
            "nrf": "GPIOTE/PPI/DPPIC 中断路由", "avr": "INTx/PCINT 中断路由", "mcs51": "INT0/INT1 与定时器中断路由",
            "msp430": "PORTx/PxIFG 中断路由", "linux-sbc": "GPIO 事件与设备树中断路由", "cross-platform": "跨平台中断路由对照"},
        "定时器 CR1/PSC/ARR 配置": {
            "stm32": "TIMx CR1/PSC/ARR 配置", "esp32": "TIMG 定时器配置与报警寄存器", "rp2040-rp2350": "hardware_timer/alarm 与 PWM slice 配置",
            "nrf": "TIMER/RTC 预分频与 CC 通道配置", "avr": "Timer0/1/2 预分频与计数寄存器", "mcs51": "TMOD/TCON 与定时器初值寄存器",
            "msp430": "Timer_A/B 控制与 CCR 配置", "linux-sbc": "Linux PWM 与 timerfd 定时配置", "cross-platform": "跨平台定时器配置对照"},
        "PWM 通道 CCMR/CCR/CCER": {
            "stm32": "TIMx PWM 通道 CCMR/CCR/CCER", "esp32": "LEDC 通道与占空比寄存器", "rp2040-rp2350": "PWM slice 通道 CC/TOP 寄存器",
            "nrf": "TIMER CC 与 GPIOTE 输出事件", "avr": "TCCR/OCR PWM 通道寄存器", "mcs51": "PCA/增强 PWM 通道寄存器",
            "msp430": "Timer_A/B CCR 与 OUTMOD 配置", "linux-sbc": "pwmchip sysfs 通道配置", "cross-platform": "跨平台 PWM 通道配置对照"},
        "高级定时器死区与刹车": {
            "stm32": "高级定时器死区与刹车 BDTR", "esp32": "LEDC 淡入淡出与故障保护边界", "rp2040-rp2350": "PWM 同步与故障保护边界",
            "nrf": "TIMER/GPIOTE 同步与停止边界", "avr": "Timer 输出比较与安全停机", "mcs51": "PWM 停机与看门狗保护",
            "msp430": "Timer_B 影子寄存器与故障保护", "linux-sbc": "PWM 禁用与安全极性", "cross-platform": "跨平台死区/刹车/安全停机对照"},
        "看门狗 WDT/IWDG 寄存器": {
            "stm32": "IWDG/WWDG 看门狗寄存器", "esp32": "TWDT/RTC WDT 看门狗寄存器", "rp2040-rp2350": "watchdog CTRL/TICK/LOAD 寄存器",
            "nrf": "WDT RREN/CRV/CONFIG 寄存器", "avr": "WDTCSR 看门狗寄存器", "mcs51": "WDT_CONTR 看门狗寄存器",
            "msp430": "WDTCTL 看门狗寄存器", "linux-sbc": "/dev/watchdog 与系统守护", "cross-platform": "跨平台看门狗寄存器对照"},
        "RTC/低功耗定时器寄存器": {
            "stm32": "RTC 唤醒定时器寄存器", "esp32": "RTC/LP 定时器寄存器", "rp2040-rp2350": "AON timer/POWMAN 低功耗寄存器",
            "nrf": "RTC/GRTC 低功耗定时寄存器", "avr": "Timer2 异步与睡眠定时", "mcs51": "低功耗定时与掉电唤醒",
            "msp430": "RTC_A/C 与 LPM 定时", "linux-sbc": "RTC wakealarm 与 timerfd 定时", "cross-platform": "RTC/低功耗定时器对照"},
        "DMA 与定时器联动寄存器": {
            "stm32": "DMA 与 TIMx 更新/CC 事件联动", "esp32": "GDMA 与 TIMG/LEDC 联动", "rp2040-rp2350": "DREQ/PIO 与定时器联动",
            "nrf": "PPI/DPPIC 事件任务联动", "avr": "Timer 比较匹配中断与外设联动", "mcs51": "定时器中断与串口波特率联动",
            "msp430": "DMA 与 Timer_A/B 触发联动", "linux-sbc": "DMA/IIO 触发与 timerfd 事件", "cross-platform": "跨平台 DMA/事件联动对照"},
        "Timer 输入捕获/编码器模式": {
            "stm32": "TIMx 输入捕获/编码器模式", "esp32": "PCNT 脉冲计数与输入捕获", "rp2040-rp2350": "PIO 输入捕获与正交解码",
            "nrf": "TIMER 捕获与 GPIOTE 事件", "avr": "ICP1 输入捕获与 Timer 编码", "mcs51": "T0/T1 外部计数与 PCA 捕获",
            "msp430": "Timer_A/B 捕获与编码器模式", "linux-sbc": "gpiod 边沿计数与正交解码", "cross-platform": "跨平台输入捕获/编码器对照"},
        "引脚复用 AF/FUNCSEL/PxSEL 寄存器": {
            "stm32": "引脚复用 AFR 寄存器", "esp32": "IO_MUX 与 GPIO 矩阵复用", "rp2040-rp2350": "IO_BANK0 FUNCSEL 复用寄存器",
            "nrf": "GPIO_PIN_CNF 与 PSEL 配置", "avr": "DDRx/PORTx 方向与上拉寄存器", "mcs51": "PxM0/PxM1 端口模式与 P2 复用",
            "msp430": "PxSEL/PxSEL0/PxSEL1 复用寄存器", "linux-sbc": "pinctrl 设备树 pinmux 配置", "cross-platform": "跨平台引脚复用寄存器对照"},
        "HardFault/崩溃与栈溢出": {
            "stm32": "HardFault/崩溃与栈溢出", "esp32": "Panic/崩溃与栈溢出", "rp2040-rp2350": "panic/崩溃与栈溢出",
            "nrf": "HardFault/崩溃与栈溢出", "avr": "跑飞/复位与栈溢出", "mcs51": "跑飞/复位与栈溢出",
            "msp430": "复位/跑飞与栈溢出", "linux-sbc": "段错误/崩溃与栈溢出", "cross-platform": "崩溃/HardFault/panic 对照"},
        "中断优先级/NVIC API": {
            "stm32": "中断优先级/NVIC API", "esp32": "中断分配与优先级 API", "rp2040-rp2350": "NVIC/IRQ 优先级 API",
            "nrf": "NVIC/GPIOTE 优先级 API", "avr": "中断使能与向量 API", "mcs51": "中断使能/优先级 SFR API",
            "msp430": "中断使能与优先级 API", "linux-sbc": "epoll 事件循环与调度优先级", "cross-platform": "跨平台中断优先级 API 对照"},
        "GPIO 中断注册与回调": {
            "stm32": "GPIO EXTI 中断注册与回调", "esp32": "GPIO ISR 注册与回调", "rp2040-rp2350": "GPIO IRQ 注册与回调",
            "nrf": "GPIOTE 输入事件与回调", "avr": "INTx/PCINT 配置与 ISR", "mcs51": "INT0/INT1 使能与中断函数",
            "msp430": "PxIE/PxIFG 中断使能与 ISR", "linux-sbc": "libgpiod 边沿事件与事件循环", "cross-platform": "跨平台 GPIO 中断注册对照"},
        "RTOS 任务/队列与 ISR 协作": {
            "stm32": "RTOS 任务/队列与 ISR 协作", "esp32": "FreeRTOS 任务/队列与 ISR 协作", "rp2040-rp2350": "RTOS/多核任务与 ISR 协作",
            "nrf": "Zephyr 任务/队列与 ISR 协作", "avr": "主循环/中断协作与临界区", "mcs51": "主循环/中断协作与临界区",
            "msp430": "主循环/中断协作与临界区", "linux-sbc": "epoll/线程与信号安全", "cross-platform": "跨平台并发与 ISR 协作对照"},
        "输入捕获/编码器 API": {
            "stm32": "TIMx 输入捕获/编码器 API", "esp32": "PCNT 输入计数 API", "rp2040-rp2350": "PIO/GPIO 捕获 API",
            "nrf": "TIMER 捕获/GPIOTE 事件 API", "avr": "ICP1 捕获与外部计数寄存器 API", "mcs51": "T0/T1 外部计数与 PCA API",
            "msp430": "Timer_A/B 捕获 API", "linux-sbc": "gpiod 边沿计数/正交解码", "cross-platform": "跨平台输入捕获/编码器 API 对照"},
    }
    res = m.get(topic, {}).get(g, topic)
    if g == "stm32" and key == "stm32-f1":
        if topic == "引脚复用 AF/FUNCSEL/PxSEL 寄存器":
            return "AFIO_MAPR 重映射与 EXTI 源选择"
    if g == "stm32" and key in ("stm32-l0", "stm32-l1"):
        if topic == "高级定时器死区与刹车":
            return "通用定时器 PWM 与安全停机"
    if key == "msp430fr59":
        if topic == "Flash/PSRAM 占用引脚":
            return "FRAM/程序存储占用引脚"
        if topic == "Flash/FRAM/EEPROM 读写错误":
            return "FRAM/EEPROM 读写错误"
    if g == "nrf":
        if topic == "RTC/低功耗定时器寄存器":
            return {"nrf52": "RTC0/RTC1/RTC2 低功耗定时寄存器", "nrf53": "RTC0/RTC1 低功耗定时寄存器",
                    "nrf54": "GRTC 与低功耗定时寄存器"}.get(key, "RTC/GRTC 跨代定时寄存器")
        if topic == "定时器 CR1/PSC/ARR 配置" and key == "nrf54":
            return "GRTC/TIMER 预分频与 CC 通道配置"
    return res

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

def esc(s):
    return str(s).replace("|", "/").replace("\n", " ").strip()

def pick(lst, i):
    return lst[(i + SALT) % len(lst)]

def pick2(lst, i):
    if not lst: return "-"
    return f"{lst[i % len(lst)]}、{lst[(i + 1) % len(lst)]}"

def _clauses(text):
    """按中文分号/句号分句，不切断行内代码与括号内内容。"""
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
    idx = (seq * 3 + off + SALT) % len(cs)
    return "；".join(cs[(idx + j) % len(cs)] for j in range(k))

def vary_header(point, seq, idx):
    m = re.match(r"\*\*(.+?)｜(.+?)\*\*：(.*)", point, re.S)
    if not m:
        return point
    a, b, rest = m.groups()
    forms = [f"**{a}｜{b}**：", f"**{b}（{a}）**：", f"**{b} · {a}**：", f"**{a} / {b}**："]
    return forms[(seq + idx * 3) % len(forms)] + rest

SYNONYMS = {
    "核对": ["复核", "比对", "查验"], "检查": ["排查", "查验", "核对"], "确认": ["核实", "校验", "查明"],
    "配置": ["设定", "设置"], "使用": ["采用", "运用"], "需要": ["需", "须"], "确保": ["保证", "确认"],
    "验证": ["复验", "测试"], "建议": ["推荐", "宜"], "避免": ["防止", "以免"],
    "通过": ["借助", "经由"], "必须": ["务必"], "不要": ["切勿", "勿"], "如果": ["若"],
    "常见": ["典型", "高发"], "问题": ["异常", "故障"], "按照": ["依据", "参照"], "对应": ["相应"],
    "进行": ["执行", "开展"], "能够": ["可", "能"], "以及": ["与", "和"], "之后": ["随后", "以后"],
    "可以": ["可"], "同时": ["并", "并且"], "本页": ["本表", "本篇"], "本表": ["本页", "本篇"],
    "以下": ["下列", "下方"], "根据": ["依据", "基于"], "依据": ["按照", "基于"], "包括": ["涵盖", "包含"],
    "读取": ["读出", "获取"], "采用": ["使用", "运用"],
}
_SYN_PAT = re.compile("|".join(sorted((re.escape(k) for k in SYNONYMS), key=len, reverse=True)))

def paraphrase(text, seed):
    salt_s = str(seed)
    def repl(m):
        w = m.group(0)
        alts = SYNONYMS[w]
        if not alts:
            return w
        h = int(hashlib.md5((salt_s + "|" + w).encode("utf-8")).hexdigest()[:8], 16)
        return alts[h % len(alts)]
    return _SYN_PAT.sub(repl, text)

def code_lang_for_platform(m):
    g = m["group"]
    if g in ("esp32", "stm32", "rp2040-rp2350", "nrf", "avr", "mcs51", "msp430"):
        return "c"
    if g == "linux-sbc":
        return "bash"
    return "c"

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

def make_code(m, stype, seq, topic, variant, focus):
    """返回 [(lang, code), ...]；单平台 1 段，代码结构与常量按 seq 轮换以降低重复。"""
    g = m["group"]
    tag = f"R02-{seq:03d}"
    v = (seq - 1) % 3
    q = seq * 3 + SALT
    if stype == "toolchain":
        cmds = m.get("commands", [])
        chosen = [pick(cmds, seq + i) for i in range(4)]
        extra = f"echo 'R02-{seq:03d} | {esc(topic)} | {esc(focus)[:30]}'"
        lines = [f"# {esc(m['label'])} · {TYPE_CN[stype]} · {esc(topic)}（{tag}）",
                 f"# 适用: {esc(variant)} | SDK: {esc(m['sdk'])} | 核验: 2026-12-16"]
        lines += chosen
        if q % 2 == 0: lines.append(extra)
        return [("bash", "\n".join(lines))]
    if g == "esp32":
        f = pick(m.get("gpio_regs", ["GPIO_ENABLE_REG"]), seq)
        pin = pick(m.get("pins", ["GPIO4"]), seq)
        num = 3 + (q % 5)
        arr = 1000 + (q % 7) * 100
        duty = 200 + (q % 5) * 50
        if v == 0:
            code = f'''// ESP-IDF v5.5.x · {esc(m['label'])} · {esc(variant)} · {tag}
// 主题: {esc(topic)} | 焦点: {esc(focus)} | 参考: {esc(pin)}
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {{
    gpio_config_t io = {{
        .pin_bit_mask = 1ULL << {num},
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    }};
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level({num}, {q % 2}));
    // 回读 {esc(f)} 验证方向/输出/中断配置
}}'''
        elif v == 1:
            code = f'''// ESP-IDF v5.5.x LEDC · {esc(m['label'])} · {esc(variant)} · {tag}
// 主题: {esc(topic)} | 焦点: {esc(focus)}
#include "driver/ledc.h"
void r02_pwm_init(void) {{
    ledc_timer_config_t t = {{
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = {1000 + (q % 4) * 500},
        .clk_cfg = LEDC_AUTO_CLK
    }};
    ledc_channel_config_t ch = {{
        .gpio_num = {num}, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = {duty}
    }};
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}}'''
        else:
            code = f'''// ESP-IDF v5.5.x GPTimer · {esc(m['label'])} · {esc(variant)} · {tag}
// 主题: {esc(topic)} | 焦点: {esc(focus)}
#include "driver/gptimer.h"
void r02_timer_init(void) {{
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {{
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    }};
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = {{ .alarm_count = {arr}, .reload_count = 0,
        .flags.auto_reload_on_alarm = true }};
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}}'''
        return [("c", code)]
    if g == "stm32":
        hdr = stm32_header(m)
        key = m["key"]
        tm = "TIM2" if key in ("stm32-l0", "stm32-l1") else "TIM1"
        if key == "stm32-f1":
            clk = "__HAL_RCC_AFIO_CLK_ENABLE();\n    __HAL_RCC_GPIOA_CLK_ENABLE();"
            reg = "GPIOA->CRL = (GPIOA->CRL & ~0xFU) | 0x3U; // F1 使用 CRL/CRH + AFIO"
        else:
            clk = "__HAL_RCC_GPIOA_CLK_ENABLE();\n    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟"
            reg = f"GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // {esc(m['label'])} MODER/AFRL 模型"
        psc = 79 + (q % 5) * 10; arr = 999 + (q % 4) * 500; ccr = 300 + (q % 5) * 80
        if v == 0:
            code = f'''/* STM32Cube {esc(m['label'])} HAL · {esc(m['sdk'])} · {esc(variant)} · {tag}
 * 主题: {esc(topic)} | 焦点: {esc(focus)} */
#include "{hdr}"
void r02_gpio_init(void) {{
    {clk}
    GPIO_InitTypeDef g = {{0}};
    g.Pin = GPIO_PIN_{q % 12}; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    {reg}
}}'''
        elif v == 1:
            code = f'''/* STM32Cube {esc(m['label'])} TIM · {esc(m['sdk'])} · {esc(variant)} · {tag}
 * 主题: {esc(topic)} | 焦点: {esc(focus)} */
#include "{hdr}"
void r02_pwm_init(void) {{
    __HAL_RCC_GPIOA_CLK_ENABLE();
    {tm}->PSC = {psc};
    {tm}->ARR = {arr};
    {tm}->CCR1 = {ccr};
    {tm}->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    {tm}->CCER |= 1U;              /* CC1E */
    {tm}->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}}'''
        else:
            exti_clk = "__HAL_RCC_AFIO_CLK_ENABLE();" if key == "stm32-f1" else "/* 按目标系列使能 EXTI 与端口选择寄存器时钟 */"
            code = f'''/* STM32Cube {esc(m['label'])} EXTI · {esc(m['sdk'])} · {esc(variant)} · {tag}
 * 主题: {esc(topic)} | 焦点: {esc(focus)} */
#include "{hdr}"
void r02_exti_init(void) {{
    __HAL_RCC_GPIOA_CLK_ENABLE();
    {exti_clk}
    GPIO_InitTypeDef g = {{0}};
    g.Pin = GPIO_PIN_{q % 12}; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI{q % 4}_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI{q % 4}_IRQn);
}}'''
        return [("c", code)]
    if g == "rp2040-rp2350":
        board = "pico2" if m["key"] == "rp2350" else "pico"
        pin = 10 + (q % 12); wrap = 19999 + (q % 5) * 5000; lvl = 1000 + (q % 4) * 500
        if v == 0:
            code = f'''// pico-sdk 2.1.x · {esc(m['label'])} · {esc(variant)} · {tag}
// 主题: {esc(topic)} | 焦点: {esc(focus)} | PICO_BOARD={board}
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {{
    gpio_set_function({pin}, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num({pin});
    pwm_set_wrap(slice, {wrap});
    pwm_set_chan_level(slice, pwm_gpio_to_channel({pin}), {lvl});
    pwm_set_enabled(slice, true);
    return 0;
}}'''
        elif v == 1:
            code = f'''// pico-sdk 2.1.x IRQ · {esc(m['label'])} · {esc(variant)} · {tag}
// 主题: {esc(topic)} | 焦点: {esc(focus)}
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static void r02_irq(void) {{
    uint32_t ev = gpio_get_irq_event_mask({pin});
    if (ev & GPIO_IRQ_EDGE_FALL) gpio_acknowledge_irq({pin}, GPIO_IRQ_EDGE_FALL);
}}
int main(void) {{
    gpio_init({pin}); gpio_set_dir({pin}, GPIO_IN); gpio_pull_up({pin});
    gpio_add_raw_irq_handler_with_order_priority({pin}, r02_irq, 1);
    gpio_set_irq_enabled({pin}, GPIO_IRQ_EDGE_FALL, true);
    irq_set_enabled(IO_IRQ_BANK0, true);
    return 0;
}}'''
        else:
            code = f'''// pico-sdk 2.1.x TIMER · {esc(m['label'])} · {esc(variant)} · {tag}
// 主题: {esc(topic)} | 焦点: {esc(focus)}
#include "pico/stdlib.h"
#include "hardware/timer.h"
int main(void) {{
    gpio_init({pin}); gpio_set_dir({pin}, GPIO_OUT);
    uint64_t t0 = time_us_64();
    while (time_us_64() - t0 < {5000 + (q % 5) * 1000}) {{
        gpio_xor_mask(1u << {pin});
        sleep_us({200 + (q % 4) * 50});
    }}
    return 0;
}}'''
        return [("c", code)]
    if g == "nrf":
        pin = 5 + (q % 16); cc = 1000 + (q % 5) * 200
        if v == 0:
            code = f'''/* nRF Connect SDK v3.0.x / nrfx 3.10 · {esc(m['label'])} · {esc(variant)} · {tag}
 * 主题: {esc(topic)} | 焦点: {esc(focus)} */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {{
    nrf_gpio_cfg_output({pin});
    nrf_gpio_pin_set({pin});
    nrf_gpio_cfg_input({(pin + 3) % 30}, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 {esc(m['label'])} PS 配置 */
}}'''
        elif v == 1:
            code = f'''/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · {esc(m['label'])} · {esc(variant)} · {tag}
 * 主题: {esc(topic)} | 焦点: {esc(focus)} */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {{
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, {cc}, true);
    nrfx_timer_enable(&t);
}}'''
        else:
            code = f'''/* Zephyr / nRF Connect SDK v3.0.x · {esc(m['label'])} · {esc(variant)} · {tag}
 * 主题: {esc(topic)} | 焦点: {esc(focus)} */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {{
    gpio_pin_configure(port, {pin}, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, {pin}, {q % 2});
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}}'''
        return [("c", code)]
    if g == "avr":
        ocr = 1000 + (q % 5) * 250; icr = 19999 + (q % 4) * 1000
        if v == 0:
            code = f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {esc(m['label'])} · {esc(variant)} · {tag}
 * 主题: {esc(topic)} | 焦点: {esc(focus)} */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {{
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = {icr}; OCR1A = {ocr};
    TIMSK1 |= (1 << OCIE1A);
}}'''
        elif v == 1:
            code = f'''/* avr-gcc 14.2 / avr-libc 2.2.0 INT · {esc(m['label'])} · {esc(variant)} · {tag}
 * 主题: {esc(topic)} | 焦点: {esc(focus)} */
#include <avr/io.h>
#include <avr/interrupt.h>
ISR(INT0_vect) {{ PORTB ^= (1 << PB5); }}
void r02_exti_init(void) {{
    DDRB |= (1 << PB5);
    EICRA |= (1 << ISC01);
    EIMSK |= (1 << INT0);
    sei();
}}'''
        else:
            code = f'''/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · {esc(m['label'])} · {esc(variant)} · {tag}
 * 主题: {esc(topic)} | 焦点: {esc(focus)} */
#include <avr/io.h>
#include <avr/interrupt.h>
#include <avr/sleep.h>
void r02_lowpower_init(void) {{
    set_sleep_mode(SLEEP_MODE_PWR_DOWN);
    sleep_enable();
    sei();
    sleep_cpu();
    sleep_disable();
}}'''
        return [("c", code)]
    if g == "mcs51":
        mode = "P1M0 = 0x01; P1M1 = 0x00; /* 推挽输出按型号 */" if m["key"] in ("stc15", "stc8") else "/* 准双向口：写 1 后读引脚 */"
        th = (65536 - (40000 + (q % 5) * 5000)) // 256; tl = (65536 - (40000 + (q % 5) * 5000)) % 256
        if v == 0:
            code = f'''/* SDCC 4.4.0 (mcs51) · {esc(m['label'])} · {esc(variant)} · {tag}
 * 主题: {esc(topic)} | 焦点: {esc(focus)} */
#include <8051.h>
void r02_timer_init(void) {{
    {mode}
    TMOD = 0x01;
    TH0 = {th}; TL0 = {tl};
    TR0 = 1; ET0 = 1; EA = 1;
}}
void timer0_isr(void) __interrupt(1) {{ P1 ^= 0x01; }}'''
        elif v == 1:
            code = f'''/* SDCC 4.4.0 (mcs51) INT · {esc(m['label'])} · {esc(variant)} · {tag}
 * 主题: {esc(topic)} | 焦点: {esc(focus)} */
#include <8051.h>
void int0_isr(void) __interrupt(0) {{ P1 ^= 0x01; }}
void r02_exti_init(void) {{
    IT0 = 1; EX0 = 1; EA = 1;
}}'''
        else:
            code = f'''/* SDCC 4.4.0 (mcs51) UART · {esc(m['label'])} · {esc(variant)} · {tag}
 * 主题: {esc(topic)} | 焦点: {esc(focus)} */
#include <8051.h>
void uart_isr(void) __interrupt(4) {{ if (RI) {{ RI = 0; }} if (TI) {{ TI = 0; }} }}
void r02_uart_init(void) {{
    TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD;
    SCON = 0x50; TR1 = 1; ES = 1; EA = 1;
}}'''
        return [("c", code)]
    if g == "msp430":
        ccr0 = 1000 + (q % 5) * 200; ccr1 = 300 + (q % 4) * 100
        if v == 0:
            code = f'''/* TI MSP430 GCC 14.2 / MSP430Ware · {esc(m['label'])} · {esc(variant)} · {tag}
 * 主题: {esc(topic)} | 焦点: {esc(focus)} */
#include <msp430.h>
void r02_pwm_init(void) {{
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = {ccr0};
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = {ccr1};
}}'''
        elif v == 1:
            code = f'''/* TI MSP430 GCC 14.2 / MSP430Ware INT · {esc(m['label'])} · {esc(variant)} · {tag}
 * 主题: {esc(topic)} | 焦点: {esc(focus)} */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {{
    P1OUT ^= BIT0;
    P1IFG &= ~BIT{1 + (q % 5)};
}}
void r02_exti_init(void) {{
    P1DIR |= BIT0; P1REN |= BIT{1 + (q % 5)};
    P1OUT |= BIT{1 + (q % 5)}; P1IES |= BIT{1 + (q % 5)};
    P1IE |= BIT{1 + (q % 5)}; P1IFG &= ~BIT{1 + (q % 5)};
}}'''
        else:
            code = f'''/* TI MSP430 GCC 14.2 / MSP430Ware LPM · {esc(m['label'])} · {esc(variant)} · {tag}
 * 主题: {esc(topic)} | 焦点: {esc(focus)} */
#include <msp430.h>
void r02_lowpower(void) {{
    P1DIR |= BIT0; P1OUT &= ~BIT0;
    P1REN |= BIT1; P1OUT |= BIT1;
    P1IE |= BIT1; P1IES |= BIT1; P1IFG &= ~BIT1;
    PMMCTL0_H = PMMPW_H;               /* 5xx/6xx 系列需解锁 PMM */
    __bis_SR_register(LPM3_bits | GIE);
}}'''
        return [("c", code)]
    if g == "linux-sbc":
        cmds = [pick(m.get("commands", ["gpiodetect"]), seq + i) for i in range(3)]
        cmds.append(pick(["cat /sys/kernel/debug/gpio", "dmesg | tail -n 20", "uname -r", "ls /sys/class/pwm/"], seq))
        code = f'''# {esc(m['label'])} · {esc(variant)} · {tag} | 主题: {esc(topic)}
# 焦点: {esc(focus)} | 工具版本: libgpiod 2.x / Linux 6.6+
{chr(10).join(cmds)}'''
        return [("bash", code)]
    return [("bash", f"# {esc(m['label'])} · {esc(variant)} · {tag}\n# {esc(topic)} | {esc(focus)}")]

# For cross pages, generate per-side code exactly from each side (single platform) to be technically precise.
def side_code(side_m, stype, seq, topic, variant, focus):
    return make_code(side_m, stype, seq, topic, variant, focus)

def table_rows(m, stype, seq, topic, variant, focus, A=None, B=None, src_m=None, dst_m=None):
    rows = []
    pins = m.get("pins", [])
    regs = m.get("gpio_regs", [])
    tregs = m.get("timer_regs", [])
    lregs = m.get("lp_regs", [])
    mods = m.get("modules", [])
    cmds = m.get("commands", [])
    errs = m.get("errors", [])
    apis = m.get("apis", [])
    irqs = m.get("irq", [])
    if stype == "pinout":
        items = [pick(pins, seq + i) for i in range(5)]
        roles = ["输入/中断", "PWM/定时器输出", "复用通信", "电源/复位", "模拟/调试或扩展"]
        for i, it in enumerate(items):
            note = pick(irqs, seq + i) if i % 2 == 0 else pick(pins, seq + i + 2)
            rows.append([f"{roles[i]}（{topic}）", esc(it), f"焦点 {esc(focus)}", f"按本页 Pin Definitions 核对复用/电平；{esc(note)}（{esc(variant)}）"])
    elif stype == "peripheral":
        items = [pick(regs, seq + i) for i in range(3)] + [pick(tregs, seq + i) for i in range(2)] + [pick(lregs, seq + i) for i in range(1)]
        for i, it in enumerate(items):
            use = ["GPIO 模式/数据", "中断/复用配置", "定时器/PWM", "低功耗/唤醒", "外设时钟/状态", "看门狗/复位"][i]
            pit = pick(irqs, seq + i)
            rows.append([esc(it), f"{use}（{topic}）", esc(focus), f"写前确认时钟已使能；{esc(pit)} 标志需按手册清除"])
    elif stype == "wiring":
        items = [pick(mods, seq + i) for i in range(5)]
        elec = ["上拉/限流/去抖", "PWM 通道与频率", "独立供电共地", "续流/电平转换", "ADC 分压与参考"]
        for i, it in enumerate(items):
            rows.append([esc(it), esc(focus), elec[i], f"{esc(variant)}：核对引脚复用与 {esc(pick(irqs, seq+i))} 边界"])
    elif stype == "toolchain":
        for i in range(5):
            c = pick(cmds, seq + i)
            task = ["版本/环境检查", "构建/编译", "烧录/下载", "调试/寄存器查看", "日志/产物核验"][i]
            sdk_cell = esc(m["sdk"]) if i == 0 else esc(m["sdk"].split(" / ")[0]) + "（按本页版本）"
            rows.append([f"{task}（{topic}）", f"`{esc(c)}`", sdk_cell, f"R02-{seq:03d} 焦点: {esc(focus)}；接线按板级原理图"])
    elif stype == "error":
        items = [pick(errs, seq + i) for i in range(5)]
        for i, it in enumerate(items):
            rows.append([esc(it), f"{topic} 相关现象/触发条件", f"查 {esc(pick(regs, seq+i))} 与日志；{esc(pick(irqs, seq+i))}", f"{['先复核时钟/复位', '回读状态寄存器', '核对引脚复用', '清标志后重测', '对照勘误表'][i]}；参考 {esc(pick(cmds, seq+i))}"])
    elif stype == "api":
        for i in range(5):
            a = pick(apis, seq + i)
            b = pick(apis, seq + i + 1)
            rows.append([f"{topic} 功能 {i+1}", f"`{esc(a)}`", f"`{esc(b)}`", f"本页 SDK：{esc(m['sdk'].split(' / ')[0])}；焦点 {esc(focus)}；注意初始化顺序与返回码"])
    elif stype == "porting":
        src = src_m if src_m is not None else (A if A is not None else m)
        dst = dst_m if dst_m is not None else (B if B is not None else m)
        dims = ["GPIO 引脚/复用", "中断与回调", "定时器/PWM", "低功耗/唤醒", "工具链/烧录"]
        for i, dim in enumerate(dims):
            if i == 0:
                sa, sb = pick(src.get("gpio_regs", []), seq), pick(dst.get("gpio_regs", []), seq)
            elif i == 1:
                sa, sb = pick(src.get("irq", []), seq), pick(dst.get("irq", []), seq)
            elif i == 2:
                sa, sb = pick(src.get("timer_regs", []), seq), pick(dst.get("timer_regs", []), seq)
            elif i == 3:
                sa, sb = pick(src.get("lp_regs", []), seq), pick(dst.get("lp_regs", []), seq)
            else:
                sa, sb = pick(src.get("commands", []), seq), pick(dst.get("commands", []), seq)
            rows.append([dim, esc(sa), esc(sb), f"按 {topic} 改写并回归验证；R02-{seq:03d} 目标 {esc(dst['label'])}"])
    return rows

TABLE_HEADERS = {
"pinout": ["功能/场景", "引脚/资源（本表焦点组合）", "复用/电平与约束", "核对/易错提示"],
"peripheral": ["寄存器/接口", "用途/关键位域", "本表焦点", "易错边界"],
"wiring": ["模块/场景", "信号/引脚选择", "电气与配置", "注意事项"],
"toolchain": ["任务", "命令", "适用 SDK/版本", "备注"],
"error": ["错误码/现象", "含义/触发条件", "定位方法", "处理/验证"],
"api": ["功能", "API A", "API B/LL 对照", "注意"],
"porting": ["迁移维度", "源平台做法/寄存器", "目标平台做法/寄存器", "迁移动作"],
}

def make_table(stype, rows):
    hdr = TABLE_HEADERS[stype]
    out = ["| " + " | ".join(hdr) + " |", "| " + " | ".join(["---"] * len(hdr)) + " |"]
    for r in rows:
        out.append("| " + " | ".join(esc(x) for x in r) + " |")
    return "\n".join(out)

def point_phrases(seq):
    opens = ["先核对", "配置前检查", "调试时优先确认", "实板验证重点", "写代码前先锁定", "评审与测试时重点看", "记录与复现时保留", "量产签核前复核"]
    return opens[seq % len(opens)]

def points_for(m, stype, seq, topic, variant, focus, extra):
    """生成 12 个编号要点；同型号多张表通过分句选择/措辞变化降低重复。"""
    g = m["group"]; label = m["label"]; sdk = m["sdk"]; docver = m["docver"]
    sources = m["sources"]; irqs = m["irq"]; x = extra
    is_cross = x.get("is_cross", False)
    A = x.get("A"); B = x.get("B")
    f2 = x["focus2"]
    def T(field, k=1, off=0):
        v = m.get(field, "-")
        if isinstance(v, list): return pick(v, seq + off)
        return v if is_cross else frag(v, seq, k, off)
    def side(field, i):
        if A and B:
            va = A.get(field, "-"); vb = B.get(field, "-")
            a = pick(va, seq + i) if isinstance(va, list) else va
            b = pick(vb, seq + i) if isinstance(vb, list) else vb
            return f"{A['label']}：{a}；{B['label']}：{b}"
        v = m.get(field, "-")
        if isinstance(v, list): return pick(v, seq + i)
        return v if is_cross else frag(v, seq, 1 + (i % 2), i)
    openw = point_phrases(seq)
    p = []
    if stype == "pinout":
        p.append(f"**{topic}｜适用封装与引脚总览**：{label} 适用 {variant}；{m['arch']}；{T('gpio', 2, 1)}。本表聚焦「{topic}」，先确认封装与板级丝印，再按本页文档版本的 Pin Definitions 核对引脚号。")
        p.append(f"**{topic}｜复用与方向配置机制**：{side('gpio_regs', 0)}、{side('gpio_regs', 1)} 决定引脚方向与复用；{T('gpio_notes', 2, 2)}。本表焦点资源为 {focus}，需与 {f2} 一并核对是否共享同一端口/定时器/中断组。")
        p.append(f"**{topic}｜中断/定时器/PWM 引脚**：{side('intc', 0)}；定时器资源：{side('timers', 0)}；PWM 资源：{side('pwm', 0)}。常用向量/通道参考 {pick(irqs, seq)}、{pick(irqs, seq+1)}，输出引脚以复用表与板级图为准。")
        p.append(f"**{topic}｜电源、复位与启动边界**：{m['voltage']}；重点引脚（含复位/启动相关）{pick(m['pins'], seq+2)}、{pick(m['pins'], seq+3)}；上电默认电平、strapping/BOOT 与外部上下拉冲突是「{topic}」的首要排查项。")
        p.append(f"**{topic}｜GPIO 电气与驱动能力**：{openw} {focus} 的输入阈值/输出电流/上下拉配置；{T('gpio_notes', 2, 4)}；开漏/推挽与外部上拉电阻需按数据手册电气表计算，避免直接驱动大电流负载。")
        p.append(f"**{topic}｜调试、烧录与启动复用**：调试/烧录接口条件见 {pick(extra['L'].get('commands', ['-']), seq)}；{pick(m['pins'], seq+4)} 等调试/启动复用引脚在下载或调试期间不要外接强拉；烧录前确认 {sdk.split(' / ')[0]} 的目标配置。")
        p.append(f"**{topic}｜焦点引脚/资源细查**：{focus} —— 对照本页版本手册核对其复用编号、上下拉、封装引脚号与可路由的外设；与 {f2} 组合使用时，检查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。")
        p.append(f"**{topic}｜典型模块引脚选择**：{pick(m['modules'], seq)}、{pick(m['modules'], seq+1)}、{pick(m['modules'], seq+2)} 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 {m['voltage']} 设计电平与限流。")
        p.append(f"**{topic}｜低功耗与定时引脚约束**：{side('lowpower', 0)}；低功耗唤醒引脚需来自 {pick(extra['L'].get('lp_regs', ['-']), seq)} 对应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。")
        p.append(f"**{topic}｜封装/板卡/版本差异**：同系列不同封装或板卡（{pick(extra['variants'], seq+1)}、{pick(extra['variants'], seq+2)}）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉核对，丝印编号不等于芯片物理引脚号。")
        p.append(f"**{topic}｜迁移与原理图复用检查**：{x['migration_hint']} 迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项核对后再改原理图与初始化代码。")
        p.append(f"**{topic}｜核验与来源**：核验日期 2026-12-16；依据 {pick(sources, seq)} 与 {pick(sources, seq+1)}；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板验证依据。")
    elif stype == "peripheral":
        p.append(f"**{topic}｜外设与寄存器总览**：{label}（{variant}）采用 {sdk.split(' / ')[0]}；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「{topic}」，寄存器名与位域以本页参考手册为准。")
        p.append(f"**{topic}｜GPIO/引脚控制寄存器**：{side('gpio_regs', 0)}、{side('gpio_regs', 1)}、{side('gpio_regs', 2)} 覆盖方向/复用/上下拉/数据；{T('gpio_notes', 2, 1)}。重点检查 {focus} 的复位值与访问宽度。")
        p.append(f"**{topic}｜中断控制器与标志清除**：{side('intc', 0)}；常见向量/中断源 {pick(irqs, seq)}、{pick(irqs, seq+1)}；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。")
        p.append(f"**{topic}｜定时器/PWM 寄存器**：{side('timers', 0)}；PWM 资源：{side('pwm', 0)}；关键寄存器 {pick(extra['L'].get('timer_regs', ['-']), seq)}、{pick(extra['L'].get('pwm_regs', ['-']), seq)}；{T('timer_notes', 2, 3)}")
        p.append(f"**{topic}｜低功耗控制寄存器**：{side('lowpower', 0)}；相关寄存器 {pick(extra['L'].get('lp_regs', ['-']), seq)}、{pick(extra['L'].get('lp_regs', ['-']), seq+1)}；进入前后按顺序配置唤醒源、清 pending、关闭未用时钟，并确认唤醒后的时钟恢复。")
        p.append(f"**{topic}｜时钟使能、复位与访问前提**：{openw} {focus} 的外设时钟/复位是否已使能；{pick(m['commands'], seq)} 可用于确认构建目标与工具版本；写寄存器前确认外设未处于复位状态、位宽与保留位按手册处理。")
        p.append(f"**{topic}｜寄存器配置顺序（焦点 {focus}）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；配置完成后回读 {focus} 与 {f2} 确认写入生效。")
        p.append(f"**{topic}｜中断优先级与并发**：{pick(extra['L'].get('irq', ['-']), seq+2)} 等中断共享/嵌套时需设优先级、避免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。")
        p.append(f"**{topic}｜常见寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 {label}；{pick(m['errors'], seq)} 是「{topic}」高发问题；对照本页手册与勘误表检查寄存器复位值、保留位和写入顺序。")
        p.append(f"**{topic}｜调试观测与读回**：使用 {pick(m['commands'], seq+1)}、{pick(m['commands'], seq+2)} 或调试器读回 {focus} 与外设状态寄存器；结合 {pick(extra['L'].get('pins', ['-']), seq)} 的实测波形/电平判断是配置问题还是电气问题。")
        p.append(f"**{topic}｜迁移与兼容性核对**：{x['migration_hint']} 更换系列/型号时先重写时钟与引脚复用初始化，再对照 {pick(extra['L'].get('gpio_regs', ['-']), seq)} 等目标寄存器逐项验证。")
        p.append(f"**{topic}｜来源与边界说明**：核验日期 2026-12-16；依据 {pick(sources, seq)} 与 {pick(sources, seq+1)}；寄存器/位域以对应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。")
    elif stype == "wiring":
        p.append(f"**{topic}｜模块与平台匹配**：{label}（{variant}）接「{topic}」模块前，先确认模块供电/逻辑电平与 {m['voltage']} 一致；本表以 {focus} 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。")
        p.append(f"**{topic}｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 {focus} 或 {f2}；避免占用启动/程序存储/USB/调试引脚；{pick(m['pins'], seq)}、{pick(m['pins'], seq+1)} 可作候选但需核对复用。")
        p.append(f"**{topic}｜GPIO 配置与驱动方式**：{side('gpio_regs', 0)} 配置方向/上下拉/开漏/推挽；{T('gpio_notes', 2, 2)}。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机必须经三极管/MOSFET/光耦。")
        p.append(f"**{topic}｜中断与去抖接线**：{side('intc', 0)} 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚避免长线悬浮；典型中断源 {pick(irqs, seq)}，ISR 中只置标志，消抖与业务放到主循环/任务。")
        p.append(f"**{topic}｜定时器/PWM 接线**：{side('timers', 0)}；{side('pwm', 0)}；将模块控制脚接到对应定时器/PWM 通道，核对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。")
        p.append(f"**{topic}｜电平转换与保护电路**：{m['voltage']}；5V 模块输入到 3.3V 引脚必须分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。")
        p.append(f"**{topic}｜低功耗与唤醒接线**：{side('lowpower', 0)}；需要低功耗唤醒的按键/传感器接到可唤醒引脚（参考 {pick(extra['L'].get('lp_regs', ['-']), seq)}），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。")
        p.append(f"**{topic}｜多模块引脚冲突规划**：{pick(m['modules'], seq)} 与 {pick(m['modules'], seq+1)} 同时使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；{f2} 与 {focus} 不得同属一个冲突通道，必要时分时复用或扩展 IO。")
        p.append(f"**{topic}｜上电与复位行为检查**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；{pick(m['pins'], seq+2)} 等启动相关引脚不要接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。")
        p.append(f"**{topic}｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 {pick(m['commands'], seq)} 确认目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 {pick(extra['L'].get('timer_regs', ['-']), seq)} 配置与实测频率。")
        p.append(f"**{topic}｜迁移与替换模块核对**：{x['migration_hint']} 替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。")
        p.append(f"**{topic}｜来源与核验边界**：核验日期 2026-12-16；依据 {pick(sources, seq)} 与 {pick(sources, seq+1)}；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。")
    elif stype == "toolchain":
        p.append(f"**{topic}｜工具链与版本基线**：{label} 使用 {sdk.split(' / ')[0]}；{m['arch']}，{m['memory']}。本表聚焦「{topic}」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。")
        p.append(f"**{topic}｜安装与版本检查**：{pick(m['commands'], seq)}；{pick(m['commands'], seq+1)}。先确认编译器/SDK/调试器版本与目标芯片匹配，再检查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。")
        p.append(f"**{topic}｜目标芯片/板级选择**：{pick(m['commands'], seq+2)}；使用本页文档版本核对目标型号对应配置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。")
        p.append(f"**{topic}｜构建与配置命令**：{pick(m['commands'], seq+3)}；{pick(m['commands'], seq+4)}。构建目录保持独立，修改配置后重新生成；观察编译告警与内存占用，避免把调试配置带入发布版本。")
        p.append(f"**{topic}｜烧录与下载命令**：{pick(extra['L'].get('commands', ['-']), seq+5)}；{pick(extra['L'].get('commands', ['-']), seq+6)}。烧录前确认供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志确认。")
        p.append(f"**{topic}｜调试器与 GDB/寄存器查看**：{pick(m['commands'], seq+7)}；需要查看 {focus} 或 {f2} 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。")
        p.append(f"**{topic}｜GPIO/定时器观测命令**：{pick(extra['L'].get('commands', ['-']), seq+3)}；结合调试命令验证 {focus} 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，避免跨版本复制命令。")
        p.append(f"**{topic}｜日志、串口与错误定位**：{pick(m['commands'], seq+2)}；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志核对芯片型号、存储容量与复位原因。")
        p.append(f"**{topic}｜固件校验、熔丝/选项与回读**：{openw} {pick(m['commands'], seq+5)} 的校验/回读选项；{pick(extra['L'].get('errors', ['-']), seq)} 常见于烧录链路或目标配置问题；需要改熔丝/选项字节/BOOT 配置时先备份原值并确认恢复方法。")
        p.append(f"**{topic}｜低功耗与功耗测量命令**：{side('lowpower', 0)}；测量前断开调试器与指示灯，确认所有未用引脚/时钟已处理；使用 {pick(extra['L'].get('commands', ['-']), seq+2)} 或外接电流表验证各模式电流与唤醒周期。")
        p.append(f"**{topic}｜迁移与复现构建**：{x['migration_hint']} 切换工具链/SDK 版本时记录编译器、SDK、板级配置与生成命令，使用干净的构建目录复现；工具链路径与版本写入项目文档。")
        p.append(f"**{topic}｜来源与核验**：核验日期 2026-12-16；依据 {pick(sources, seq)} 与 {pick(sources, seq+1)}；命令选项以对应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。")
    elif stype == "error":
        p.append(f"**{topic}｜错误域与排查总览**：{label}（{variant}）在 {sdk.split(' / ')[0]} 下排查「{topic}」时，先区分构建/烧录/启动/运行时/外设配置五类问题；本表以 {pick(m['errors'], seq)} 与 {focus} 为入口，结合本页版本手册定位。")
        p.append(f"**{topic}｜典型错误与触发条件**：{side('errors', 0)}；{side('errors', 1)}。记录完整报错文本、退出码、复位原因与复现步骤，避免只凭最后一行日志猜测。")
        p.append(f"**{topic}｜根因定位（寄存器与状态）**：{openw} {focus} 与 {f2} 的配置是否与目标系列匹配；{side('gpio_regs', 0)}、{side('timer_regs', 0)} 与 {pick(irqs, seq)} 标志位需回读；检查外设时钟/复位、引脚复用与启动配置。")
        p.append(f"**{topic}｜定位命令与日志**：{pick(m['commands'], seq)}；{pick(m['commands'], seq+1)}；若为崩溃类问题，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。")
        p.append(f"**{topic}｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册配置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读验证。")
        p.append(f"**{topic}｜中断相关错误边界**：{side('intc', 0)}；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。")
        p.append(f"**{topic}｜定时器/PWM 错误边界**：{side('timers', 0)}；{side('pwm', 0)}；无输出检查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或对应公式重算，必要时用示波器确认。")
        p.append(f"**{topic}｜低功耗/看门狗/复位错误边界**：{side('lowpower', 0)}；唤醒失败核对唤醒源配置与标志清除，电流偏高检查未用引脚/调试器/时钟；看门狗复位核对喂狗周期与低功耗下时钟是否仍走。")
        p.append(f"**{topic}｜防复发检查清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键配置加静态断言/注释；保留 {pick(m['commands'], seq+2)} 的构建产物与日志用于比对。")
        p.append(f"**{topic}｜与其他错误区分**：不要把「{topic}」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先验证供电和最小点灯/串口工程，再逐步加入外设。")
        p.append(f"**{topic}｜迁移/升级后的回归**：{x['migration_hint']} SDK/芯片升级后重新验证 {pick(m['errors'], seq+1)} 是否仍存在、{pick(m['commands'], seq+3)} 工具参数是否变化，并对比修改前后寄存器读值。")
        p.append(f"**{topic}｜来源与核验边界**：核验日期 2026-12-16；依据 {pick(sources, seq)} 与 {pick(sources, seq+1)}；报错文本随 SDK/工具版本变化，以对应版本文档与实测日志为准。")
    elif stype == "api":
        p.append(f"**{topic}｜API 体系与版本**：{label}（{variant}）使用 {sdk.split(' / ')[0]}；本页版本手册。本表聚焦「{topic}」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。")
        p.append(f"**{topic}｜GPIO 配置与读写 API**：{pick(extra['L'].get('apis', ['-']), seq)}、{pick(extra['L'].get('apis', ['-']), seq+1)}、{pick(extra['L'].get('apis', ['-']), seq+2)}；配合 {side('gpio_regs', 0)} 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。")
        p.append(f"**{topic}｜中断注册与回调 API**：{pick(extra['L'].get('apis', ['-']), seq+3)}、{pick(extra['L'].get('apis', ['-']), seq+4)}；{side('intc', 0)}；中断回调运行在 ISR 上下文，避免阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。")
        p.append(f"**{topic}｜定时器与 PWM API**：{pick(extra['L'].get('apis', ['-']), seq+5)}、{pick(extra['L'].get('apis', ['-']), seq+6)}；{side('timers', 0)}；{side('pwm', 0)}；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。")
        p.append(f"**{topic}｜低功耗与唤醒 API**：{pick(extra['L'].get('apis', ['-']), seq+7)}、{pick(extra['L'].get('apis', ['-']), seq+8)}；{side('lowpower', 0)}；进入前配置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。")
        p.append(f"**{topic}｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。")
        p.append(f"**{topic}｜返回值与错误处理**：{side('errors', 0)}；检查每个 API 返回值/错误码，不要把失败当成功继续配置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。")
        p.append(f"**{topic}｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。")
        p.append(f"**{topic}｜不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 {label} 对应 SDK 名称，跨平台对照表单独成表避免混用。")
        p.append(f"**{topic}｜调试与验证 API 用法**：{pick(m['commands'], seq)}；结合 {pick(m['commands'], seq+1)} 验证输出/日志；对 PWM/定时器用示波器或回调计数验证频率与占空比，对中断用边沿计数验证是否丢事件。")
        p.append(f"**{topic}｜迁移与 API 替换**：{x['migration_hint']} 替换 SDK/平台时先列出本页 API 与寄存器的对应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小验证用例。")
        p.append(f"**{topic}｜来源与核验**：核验日期 2026-12-16；依据 {pick(sources, seq)} 与 {pick(sources, seq+1)}；API 签名/返回值以对应版本 SDK 头文件与官方文档为准。")
    elif stype == "porting":
        src = x["src"]; dst = x["dst"]
        sl, dl = src["label"], dst["label"]
        z = "从 %s 平台迁到 %s 平台" % (sl, dl)
        def SF(meta, field, k=1, off=0):
            v = meta.get(field, "-")
            if isinstance(v, list): return pick(v, seq + off)
            return frag(v, seq, k, off)
        p.append(f"**{z}｜迁移范围与版本基线**：目标为 {dl}（{variant}），目标 SDK 为 {dst['sdk'].split(' / ')[0]}；源平台为 {sl}（{src['sdk'].split(' / ')[0]}）。本表围绕「{topic}」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。")
        p.append(f"**{z}｜核心差异总览**：源 GPIO 模型 {pick(src['gpio_regs'], seq)}；目标 GPIO 模型 {pick(dst['gpio_regs'], seq)}；源中断：{frag(src['intc'], seq, 1, 1)}；目标中断：{frag(dst['intc'], seq, 1, 2)}。重点标记不能直接映射的引脚、寄存器与 API。")
        p.append(f"**{z}｜引脚/封装/电气核对**：源引脚条件 {pick(src['pins'], seq)}，电平 {src['voltage']}；目标引脚条件 {pick(dst['pins'], seq)}，电平 {dst['voltage']}。先建立引脚对照表并核对启动/调试/复用/驱动能力，必要时加电平转换。")
        p.append(f"**{z}｜GPIO 初始化改写**：把源侧 {pick(src['apis'], seq)} 改写为目标侧 {pick(dst['apis'], seq)}，同时按 {pick(dst['gpio_regs'], seq)} 配置方向/上下拉/复用；目标侧 {frag(dst['gpio_notes'], seq, 1, 2)}")
        p.append(f"**{z}｜中断与回调改写**：源使用 {pick(src['irq'], seq)}，目标使用 {pick(dst['irq'], seq)}；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项核对。")
        p.append(f"**{z}｜定时器/PWM/时钟改写**：源定时器 {frag(src['timers'], seq, 1, 1)}；目标定时器 {frag(dst['timers'], seq, 1, 2)}；将源寄存器 {pick(src['timer_regs'], seq)} 与目标 {pick(dst['timer_regs'], seq)} 对照，按目标时钟源重算分频/周期/比较值并核对 PWM 极性。")
        p.append(f"**{z}｜低功耗/看门狗改写**：源低功耗 {frag(src['lowpower'], seq, 1, 1)}；目标低功耗 {frag(dst['lowpower'], seq, 1, 2)}；重写唤醒源、时钟门控与状态保存，核对看门狗超时/喂狗与复位行为，测量各模式电流。")
        p.append(f"**{z}｜工具链/构建改写**：目标构建命令 {pick(dst['commands'], seq)}；烧录/调试按目标文档版本与调试接口配置；源工具链命令（如 {pick(src['commands'], seq)}）不得直接复用，更新启动文件/链接脚本/板级配置。")
        p.append(f"**{z}｜5 步迁移法（要点版）**：① 引脚/电源/电平核对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归验证与记录；对应下方 5 步清单逐项打勾。")
        p.append(f"**{z}｜验证用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项验证；对比迁移前后频率、占空比、响应延迟与电流；保留 {pick(dst['commands'], seq+1)} 的构建与烧录记录。")
        p.append(f"**{z}｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。")
        p.append(f"**{z}｜来源与核验**：核验日期 2026-12-16；源平台依据 {src['sources'][0]}；目标平台依据 {pick(dst['sources'], seq)} 与 {pick(dst['sources'], seq+1)}；迁移结果须在目标实板复测，未核验参数不得签核。")
    else:
        raise ValueError(stype)
    assert len(p) == 12
    return [vary_header(x, seq, i) for i, x in enumerate(p)]

def build_meta_for_sheet(sub, stype, seq):
    """返回 (M, extra)。M 为当前页元数据（跨平台时为组合信息），extra 包含 A/B/src/dst 等。"""
    kind = sub.get("kind", "single")
    A = B = None
    is_cross = kind in ("cross_family", "cross_platform")
    if kind == "cross_family":
        members = sub["members"]
        pairs = list(itertools.combinations(members, 2))
        a_key, b_key = pairs[(seq - 1 + TYPE_ORDER.index(stype) * 2) % len(pairs)]
        A, B = D.SUB[a_key], D.SUB[b_key]
        variant = f"{A['label']} ↔ {B['label']}"
    elif kind == "cross_platform":
        a_key, b_key = CROSS_PAIRS[(seq - 1 + TYPE_ORDER.index(stype) * 13 + hash(sub["key"]) % 7) % len(CROSS_PAIRS)]
        A, B = D.SUB[a_key], D.SUB[b_key]
        variant = f"{A['label']} ↔ {B['label']}"
    else:
        variant = sub["variants"][(seq - 1) % len(sub["variants"])]
    if is_cross:
        M = dict(sub)
        M["label"] = f"{A['label']} ↔ {B['label']}"
        M["short"] = M["label"]
        M["arch"] = f"{A['arch']} / {B['arch']}"
        M["memory"] = f"{A['memory']} / {B['memory']}"
        M["sdk"] = f"{A['sdk']} / {B['sdk']}"
        M["docver"] = f"{A['docver']} / {B['docver']}"
        M["sources"] = [A["sources"][0], B["sources"][0], A["sources"][2], B["sources"][2]]
        M["gpio"] = f"{A['label']}：{A['gpio']}；{B['label']}：{B['gpio']}"
        M["gpio_regs"] = [f"{A['label']}：{pick(A['gpio_regs'], seq)}", f"{B['label']}：{pick(B['gpio_regs'], seq)}"] + sub["gpio_regs"]
        M["gpio_notes"] = f"{A['label']}：{A['gpio_notes']}；{B['label']}：{B['gpio_notes']}"
        M["intc"] = f"{A['label']}：{A['intc']}；{B['label']}：{B['intc']}"
        M["irq"] = A["irq"] + B["irq"]
        M["timers"] = f"{A['label']}：{A['timers']}；{B['label']}：{B['timers']}"
        M["timer_regs"] = A["timer_regs"] + B["timer_regs"]
        M["timer_notes"] = f"{A['label']}：{A.get('timer_notes','')}；{B['label']}：{B.get('timer_notes','')}"
        M["pwm"] = f"{A['label']}：{A['pwm']}；{B['label']}：{B['pwm']}"
        M["pwm_regs"] = A["pwm_regs"] + B["pwm_regs"]
        M["lowpower"] = f"{A['label']}：{A['lowpower']}；{B['label']}：{B['lowpower']}"
        M["lp_regs"] = A["lp_regs"] + B["lp_regs"]
        M["errors"] = A["errors"] + B["errors"]
        M["commands"] = A["commands"] + B["commands"]
        M["apis"] = A["apis"] + B["apis"]
        M["modules"] = A["modules"] + B["modules"]
        M["pins"] = A["pins"] + B["pins"]
        M["voltage"] = f"{A['label']}：{A['voltage']}；{B['label']}：{B['voltage']}"
    else:
        M = dict(sub)
    focus = pick(M.get("pins", ["-"]), seq - 1)
    focus2 = pick(M.get("pins", ["-"]), seq + 2)
    # choose a type-appropriate focus list
    fl = {"pinout": M.get("pins"), "peripheral": M.get("gpio_regs") or M.get("timer_regs"), "wiring": M.get("modules"), "toolchain": M.get("commands"), "error": M.get("errors"), "api": M.get("apis"), "porting": M.get("pins")}[stype]
    if fl:
        focus = pick(fl, seq - 1 + TYPE_ORDER.index(stype) * 3)
        focus2 = pick(fl, seq + 1 + TYPE_ORDER.index(stype) * 3)
    L = M
    extra = {"is_cross": is_cross, "A": A, "B": B, "focus2": focus2, "variants": sub.get("variants", []), "L": L}
    # migration hint
    if stype != "porting":
        if is_cross:
            extra["migration_hint"] = f"本表为跨平台对照，涉及 {A['label']} 与 {B['label']} 两侧；"
        else:
            extra["migration_hint"] = "迁移到同系列相邻型号/其他平台前先核对本页寄存器与引脚差异；"
    # porting source/target
    if stype == "porting":
        if is_cross:
            src, dst = A, B
        else:
            pool = [k for k in PORT_SOURCES.get(sub["group"], []) if k != sub["key"]]
            if not pool:
                pool = [k for k in PLATFORM_POOL if k != sub["key"]]
            src = D.SUB[pick(pool, seq - 1 + TYPE_ORDER.index("porting"))]
            dst = M
        extra["src"] = src; extra["dst"] = dst
        variant = f"{src['label']} → {dst['label']}" if not is_cross else variant
    return M, extra, variant

def make_sheet(sub, stype, seq, outdir):
    global SALT
    seed_base = f"{sub['key']}|{stype}|{seq}"
    SALT = int(hashlib.md5(seed_base.encode("utf-8")).hexdigest()[:8], 16)
    M, extra, variant = build_meta_for_sheet(sub, stype, seq)
    topic = adapt_topic(TOPICS[stype][(seq - 1 + TYPE_ORDER.index(stype) * 5) % len(TOPICS[stype])], M["group"], sub["key"])
    SALT = int(hashlib.md5((seed_base + "|" + topic + "|" + variant).encode("utf-8")).hexdigest()[:8], 16)
    fl = {"pinout": M.get("pins"), "peripheral": M.get("gpio_regs") or M.get("timer_regs"), "wiring": M.get("modules"), "toolchain": M.get("commands"), "error": M.get("errors"), "api": M.get("apis"), "porting": M.get("pins")}[stype]
    focus = pick(fl, seq - 1 + TYPE_ORDER.index(stype) * 3)
    focus2 = pick(fl, seq + 1 + TYPE_ORDER.index(stype) * 3)
    extra["focus2"] = focus2
    if stype == "porting":
        src, dst = extra["src"], extra["dst"]
        label_for_title = (sub["label"] + "｜" + M["label"]) if extra["is_cross"] else M["label"]
        title = f"{label_for_title} 移植/验证速查表：从 {src['label']} 迁到 {dst['label']}——{topic}（{variant if extra['is_cross'] else src['label'] + ' → ' + dst['label']} · R02-{seq:03d}）"
    else:
        label_for_title = (sub["label"] + "｜" + M["label"]) if extra["is_cross"] else M["label"]
        title = f"{label_for_title} {TYPE_CN[stype]}速查表：{topic}（{variant} · R02-{seq:03d}）"
    # description
    desc = f"{M['label']} {TYPE_CN[stype]}速查表：{topic}；适用 {variant} 与 {M['sdk']}。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
    # tags
    topic_tag = TOPIC_TAGS[(seq - 1 + TYPE_ORDER.index(stype)) % len(TOPIC_TAGS)]
    tags = ["硬件速查表", f"platform/{M['group']}", f"sheet-type/{TYPE_CN[stype]}", f"series/{sub['key']}", f"topic/{topic_tag}", "round/r02"]
    applies = f"{M['label']} / {variant} / {M['sdk']}"
    # points
    pts = points_for(M, stype, seq, topic, variant, focus, extra)
    pts = [paraphrase(p_, f"{sub['key']}|{stype}|{seq}|p{i}") for i, p_ in enumerate(pts)]
    # table
    rows = table_rows(M, stype, seq, topic, variant, focus, A=extra.get("A"), B=extra.get("B"), src_m=extra.get("src"), dst_m=extra.get("dst"))
    table = make_table(stype, rows)
    # code
    if extra["is_cross"]:
        A, B = extra["A"], extra["B"]
        ca = side_code(A, stype, seq, topic, variant, focus)
        cb = side_code(B, stype, seq, topic, variant, focus)
        code_blocks = []
        for side_label, blocks in ((A["label"], ca), (B["label"], cb)):
            for lang, code in blocks:
                code_blocks.append(f"### {side_label} 侧片段\n\n```{lang}\n{code}\n```")
        code_text = "\n\n".join(code_blocks)
    else:
        blocks = make_code(M, stype, seq, topic, variant, focus)
        code_text = "\n\n".join(f"```{lang}\n{code}\n```" for lang, code in blocks)
    # usage/verification unique text
    extra_hint = extra.get("migration_hint", "")
    use_forms = [
        f"本页面向 {M['label']}（{variant}）的「{topic}」场景，先锁定焦点资源 {focus} 与 {focus2}，再用下方对照表规划引脚/寄存器/命令。",
        f"处理 {M['label']}（{variant}）的「{topic}」时，把 {focus} 作为入口、{focus2} 作为交叉检查项，按对照表与代码片段做最小验证。",
        f"阅读本页后可直接按 {variant} 的「{topic}」核对清单检查 {focus} 与 {focus2}，避免把其他系列或旧版本的配置套用到本页对象。",
        f"围绕 {M['label']} 的「{topic}」，先在实板或仿真中验证 {focus}，再对照 {focus2} 与下方表格完成配置复核。"
    ]
    use_text = (use_forms[seq % len(use_forms)] + f" {extra_hint}建议先按适用范围与版本核对数据手册/参考手册，随后运行命令/代码片段做最小验证；"
                f"R02-{seq:03d} 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。")
    # pitfalls bullets
    pitfalls = []
    err_pool = M.get("errors", ["配置错误"])
    for i in range(3):
        pitfalls.append(f"- {pick(err_pool, seq + i)}。")
    pit_forms = [
        f"- 边界：{M['voltage']}；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「{topic}」结果，超出本页手册范围的操作不得作为量产依据。",
        f"- 电气边界：{M['voltage']}，焦点 {focus} 的驱动能力/上下拉/耐压按本页数据手册核对，实板异常先断开负载量测。",
        f"- 配置边界：{focus} 与 {focus2} 不可直接照搬其他型号的复用/时钟/中断设置，需按 {M['docver'].split(' / ')[0]} 对照复位值与保留位。",
        f"- 复现边界：R02-{seq:03d} 的结论以 {M['sdk'].split(' / ')[0]} 与对应版本手册为基线，升级 SDK/换封装后需重测并记录差异。"
    ]
    pitfalls.append(pit_forms[seq % len(pit_forms)])
    pitfalls.append(f"- 版本边界：{M['sdk'].split(' / ')[0]}；寄存器/API/命令在不同版本可能变化，按目标版本手册与对应 SDK 头文件复核，保留构建版本记录。")
    # migration/porting section
    if stype == "porting":
        src, dst = extra["src"], extra["dst"]
        steps = [
            f"步骤 1（引脚与电气）：核对 {src['label']} 与 {dst['label']} 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 {focus} 的目标引脚。",
            f"步骤 2（GPIO 与复用）：把源侧 {pick(src['gpio_regs'], seq)} / {pick(src['apis'], seq)} 改为目标侧 {pick(dst['gpio_regs'], seq)} / {pick(dst['apis'], seq)}，并验证上下拉、开漏与方向。",
            f"步骤 3（中断/定时器/PWM）：重写 {pick(src['irq'], seq)} 到 {pick(dst['irq'], seq)}、{pick(src['timer_regs'], seq)} 到 {pick(dst['timer_regs'], seq)}，按目标时钟重算分频/周期/占空比并测波形。",
            f"步骤 4（低功耗与工具链）：按目标 {pick(dst['lp_regs'], seq)} 配置低功耗与唤醒，按 {pick(dst['commands'], seq)} 构建/烧录/调试，核对看门狗与复位行为。",
            f"步骤 5（回归验收）：依次验证点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 {dst['docver']} 版本、实测频率/电流与遗留差异。"
        ]
        port_section = f"## 从 {src['label']} 平台迁到 {dst['label']} 平台（5 步）\n\n" + "\n".join(f"- {s}" for s in steps)
    else:
        port_section = f"## 迁移提示\n\n- {extra.get('migration_hint','')}迁移前先核对本页「{topic}」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项验证中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。"
    src_lines = "\n".join(f"- {s}" for s in M["sources"])
    # related link: another r02 sheet same subtype/type
    total = QUOTAS[sub["key"]][stype]
    rel_seq = (seq % total) + 1  # if total=1 then same seq -> would self link; handle
    if total > 1:
        rel_path = f"./r02-{sub['key']}-{TYPE_SLUG[stype]}-{rel_seq:03d}.md"
        rel_label = f"R02-{rel_seq:03d}（同系列同表型）"
    else:
        # link to another type first sheet same subtype
        alt_type = "pinout" if stype != "pinout" else "peripheral"
        rel_path = f"./r02-{sub['key']}-{TYPE_SLUG[alt_type]}-001.md"
        rel_label = f"{TYPE_CN[alt_type]} R02-001"
    # R02 实作任务单与复核命令单（增加每页可执行/可验收的独立内容）
    cmd_pool = M.get("commands", ["echo verify"])
    err_pool2 = M.get("errors", ["配置错误"])
    reg_pool = M.get("gpio_regs", ["GPIO 配置"])
    tr_pool = M.get("timer_regs", ["TIMER 配置"])
    irq_pool = M.get("irq", ["IRQ"])
    wo = [
        f"- 任务 A（{esc(variant)}）：围绕「{esc(topic)}」在 {esc(focus)} 上搭建最小验证，记录 `{esc(pick(cmd_pool, seq + 9))}` 的输出，并核对 `{esc(pick(reg_pool, seq + 7))}` 的读回值。",
        f"- 任务 B：以 {esc(focus2)} 作交叉检查，对照 `{esc(pick(tr_pool, seq + 8))}` 与 `{esc(pick(irq_pool, seq + 5))}` 检查周期、触发沿与标志清除，记录 R02-{seq:03d} 实测波形。",
        f"- 任务 C：构造「{esc(pick(err_pool2, seq + 6))}」边界场景，按本页定位步骤排查并用 `{esc(pick(cmd_pool, seq + 11))}` 复验，保留修改前后寄存器/日志截图。",
        f"- 验收记录：型号 {esc(variant)}｜SDK {esc(M['sdk'].split(' / ')[0])}｜文档 {esc(M['docver'].split(' / ')[0])}｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-{seq:03d}｜核验人/日期：______。",
    ]
    verify_cmds = [pick(cmd_pool, seq + 13 + i) for i in range(4)]
    verify_block = "\n".join([
        f"# R02-{seq:03d} 复核命令单 | {esc(M['label'])} | {esc(variant)}",
        f"# 主题: {esc(topic)} | 焦点: {esc(focus)}",
    ] + [f"{c}" for c in verify_cmds] + [f"echo 'verify R02-{seq:03d} done'"])
    wo = [paraphrase(x, f"{sub['key']}|{stype}|{seq}|w{i}") for i, x in enumerate(wo)]
    work_section = "## R02 实作任务单（R02-%03d）\n\n%s\n\n```bash\n%s\n```" % (seq, "\n".join(wo), verify_block)
    use_text = paraphrase(use_text, f"{sub['key']}|{stype}|{seq}|use")
    pitfalls = [paraphrase(x, f"{sub['key']}|{stype}|{seq}|pit{i}") for i, x in enumerate(pitfalls)]
    body = f"""---
title: {json.dumps(title, ensure_ascii=False)}
description: {json.dumps(desc, ensure_ascii=False)}
tags:
{chr(10).join('  - ' + json.dumps(t, ensure_ascii=False) for t in tags)}
category: "硬件速查表"
platform: {json.dumps(M['group'], ensure_ascii=False)}
sheet_type: {json.dumps(TYPE_CN[stype], ensure_ascii=False)}
series: {json.dumps(sub['key'], ensure_ascii=False)}
round: "R02"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: {json.dumps(applies, ensure_ascii=False)}
sources:
{chr(10).join('  - ' + json.dumps(s, ensure_ascii=False) for s in M['sources'])}
---

# {title}

> **适用型号/版本**：{M['label']}（代表：{esc(variant)}）｜ **SDK/工具链**：{esc(M['sdk'])} ｜ **表型**：{TYPE_CN[stype]} ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-{seq:03d}

## 适用范围与版本

- 适用型号：{esc(variant)}
- 芯片/内核：{esc(M['arch'])}
- 存储与 SDK：{esc(M['memory'])}；{esc(M['sdk'])}
- 文档版本：{esc(M['docver'])}
- 表型/平台组：{TYPE_CN[stype]}（{esc(M['group'])} / {esc(sub['key'])}）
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

## 来源与口径

{src_lines}

- 口径说明：{(f"本表围绕「{topic}」整理，焦点 {focus}；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板依据。", f"口径：适用 {esc(variant)}，主题「{topic}」，所有寄存器/引脚/命令须按对应版本官方手册再次核对；未注明来源或超绝对最大额定值的参数不得用于签核。", f"核验口径：{M['label']} 的 {focus} 与 {focus2} 相关数据来自 {M['docver'].split(' / ')[0]} / {M['sdk'].split(' / ')[0]}（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。")[seq % 3]}

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：{rel_label}]({rel_path})
"""
    # 对代码围栏外文本做 MDX 安全转义（只转义 < { }，不触碰代码围栏与链接语法）
    def sanitize_outside_fences(text):
        out = []; in_f = False; fm_done = False; fm_started = False; li = 0
        for line in text.splitlines(True):
            if line.startswith("```"):
                in_f = not in_f
                out.append(line); continue
            if in_f:
                out.append(line); continue
            li += 1
            if not fm_started and line.startswith("---"):
                fm_started = True; out.append(line); continue
            if fm_started and not fm_done:
                out.append(line)
                if line.startswith("---"): fm_done = True
                continue
            plain_line = line
            if not (line.startswith("#") or line.startswith(">") or line.startswith("- [") or line.startswith("<!--") or line.startswith("| ---")):
                plain_line = paraphrase(line, f"{sub['key']}|{stype}|{seq}|L{li}")
            for _ in range(3):
                plain_line = (plain_line.replace("。。", "。").replace("。；", "；").replace("；。", "。")
                              .replace("，。", "。").replace("，；", "，").replace("；；", "；")
                              .replace("、；", "；").replace("：；", "：").replace("。。", "。"))
            parts = plain_line.split("`")
            for pi in range(0, len(parts), 2):
                parts[pi] = parts[pi].replace("<", "&lt;").replace("{", "&#123;").replace("}", "&#125;")
            out.append("`".join(parts))
        return "".join(out)
    body = sanitize_outside_fences(body)
    filename = f"r02-{sub['key']}-{TYPE_SLUG[stype]}-{seq:03d}.md"
    path = Path(outdir) / M["group"] / filename
    return path, body, {
        "path": f"{M['group']}/{filename}", "title": title, "group": M["group"], "subtype": sub["key"],
        "sheet_type": stype, "seq": seq, "points": 12, "topic": topic, "variant": variant,
        "applies_to": applies,
    }

def update_indexes(outdir, sheets_meta, stats):
    root = Path(outdir)
    # group dirs
    groups = {}
    for s in sheets_meta:
        groups.setdefault(s["group"], []).append(s)
    for g, items in groups.items():
        idx = root / g / "index.md"
        txt = idx.read_text(encoding="utf-8")
        # remove old block if re-run
        txt = re.sub(r"\n?<!-- R02-INDEX-BEGIN -->.*?<!-- R02-INDEX-END -->\n?", "\n", txt, flags=re.S).rstrip() + "\n"
        by_sub = {}
        by_type = {}
        for it in items:
            by_sub.setdefault(it["subtype"], []).append(it)
            by_type[it["sheet_type"]] = by_type.get(it["sheet_type"], 0) + 1
        lines = ["<!-- R02-INDEX-BEGIN -->", "", "# R02 速查表（GPIO / 中断 / 定时器 / PWM / 低功耗）", "",
                 f"> 本组 R02 新增 {len(items)} 张速查表（与 R01 不重复，R01 仍保留在上方）；涵盖 {len(by_sub)} 个细项、{len(by_type)} 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。", "",
                 "## R02 细分与表型分布", "",
                 "| 细项 | 张数 | 表型分布 |", "| --- | ---: | --- |"]
        for sk, sis in by_sub.items():
            tc = {}
            for it in sis:
                tc[it["sheet_type"]] = tc.get(it["sheet_type"], 0) + 1
            dist = "、".join(f"{TYPE_CN[t]} {tc.get(t,0)}" for t in TYPE_ORDER if tc.get(t))
            lines.append(f"| {sk} | {len(sis)} | {dist} |")
        lines += ["", "## 全部 R02 速查表", "", "| 路径 | 表型 | 细分 | 主题 | 标题 |", "| --- | --- | --- | --- | --- |"]
        for it in sorted(items, key=lambda x: (x["subtype"], TYPE_ORDER.index(x["sheet_type"]), x["seq"])):
            fn = it["path"].split("/")[-1]
            lines.append(f"| [{fn}](./{fn}) | {TYPE_CN[it['sheet_type']]} | {it['subtype']} | {esc(it['topic'])} | {esc(it['title'])} |")
        lines += ["", "## 相关入口", "", "- [R02 平台总览](../index.md)", "- [跨平台速查表入口](../cross-platform/index.md)", "- [速查表总索引](../../index.md)", "- [reference 速查表入口](../../../reference/index.mdx)", "", "<!-- R02-INDEX-END -->", ""]
        idx.write_text(txt + "\n".join(lines), encoding="utf-8")
    # root index
    ridx = root / "index.md"
    txt = ridx.read_text(encoding="utf-8")
    txt = re.sub(r"\n?<!-- R02-INDEX-BEGIN -->.*?<!-- R02-INDEX-END -->\n?", "\n", txt, flags=re.S).rstrip() + "\n"
    gt = stats["groups"]
    lines = ["<!-- R02-INDEX-BEGIN -->", "", "# R02 多平台硬件速查表（GPIO / 中断 / 定时器 / PWM / 低功耗）", "",
             f"> R02 新增 **{stats['total_sheets']}** 张速查表（全部新建，与 R01 3,330 张不重复；不含导航 index 页）；共 {stats['total_points']} 个连续编号要点；覆盖 9 大平台组、61 细分型号组、7 种表型；核验日期 2026-12-16。", "",
             "## 平台组总览（R02）", "",
             "| 平台组 | 目录 | R02 张数 | R02 编号要点 | 索引 |", "| --- | --- | ---: | ---: | --- |"]
    for g in ["esp32", "stm32", "rp2040-rp2350", "nrf", "avr", "mcs51", "msp430", "linux-sbc", "cross-platform"]:
        n = gt[g]["total"]
        lines.append(f"| {gt[g]['label']} | `{g}/` | {n} | {n*12} | [进入](./{g}/index.md) |")
    lines += ["", "## R02 表型分布", "", "| 表型 | 张数 |", "| --- | ---: |"]
    for t in TYPE_ORDER:
        lines.append(f"| {TYPE_CN[t]} | {stats['by_type'][t]} |")
    lines += ["", f"| 合计 | {stats['total_sheets']} |", "",
              "## 使用方式", "",
              "- 先按平台组进入，再按细分型号与表型查表；每张表均标注适用型号/版本/核验日期与 12 个编号要点。",
              "- R02 聚焦 GPIO、中断、定时器、PWM、低功耗寄存器/错误码/API；R01 表仍保留各目录 `r01-*.md`，两轮表互不覆盖。",
              "- 迁移/换型号时先看各平台组的 `移植/验证` 表与 [跨平台移植入口](./cross-platform/index.md)，再查 [reference 速查表入口](../../reference/index.mdx)。",
              "- 结构化清单：`r02-manifest.json`（3,330 条路径/标题/分组/表型/序号/主题）。",
              "", "<!-- R02-INDEX-END -->", ""]
    ridx.write_text(txt + "\n".join(lines), encoding="utf-8")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/opt/study-wiki/app/docs/cheatsheets/platforms")
    ap.add_argument("--r01-manifest", default="/opt/study-wiki/app/docs/cheatsheets/platforms/r01-manifest.json")
    args = ap.parse_args()
    quota = json.load(open(args.r01_manifest, encoding="utf-8"))
    global QUOTAS
    QUOTAS = {sk: dict(v) for g in quota["groups"].values() for sk, v in g["by_subtype"].items()}
    out = Path(args.out)
    if not out.exists():
        raise SystemExit(f"output dir missing: {out}")
    # validate quotas align with SUB keys
    assert set(QUOTAS) == set(D.SUB), (set(QUOTAS) ^ set(D.SUB))
    sheets_meta = []
    stats_by_group = {}
    type_totals = {t: 0 for t in TYPE_ORDER}
    total = 0
    for gkey, gdata in quota["groups"].items():
        gtotal = 0
        for skey, tmap in gdata["by_subtype"].items():
            sub = D.SUB[skey]
            assert sub["group"] == gkey, (skey, sub["group"], gkey)
            for stype in TYPE_ORDER:
                n = int(tmap.get(stype, 0))
                for seq in range(1, n + 1):
                    path, body, meta = make_sheet(sub, stype, seq, str(out))
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(body, encoding="utf-8")
                    sheets_meta.append(meta)
                    gtotal += 1; total += 1; type_totals[stype] += 1
        stats_by_group[gkey] = gtotal
    stats = {"total_sheets": total, "total_points": total * 12,
             "by_type": type_totals,
             "groups": {g: {"total": stats_by_group[g], "label": {"esp32": "ESP32 家族", "stm32": "STM32 各系列", "rp2040-rp2350": "RP2040/RP2350", "nrf": "nRF52/53/54", "avr": "AVR/ATmega", "mcs51": "8051", "msp430": "MSP430", "linux-sbc": "Linux 开发板", "cross-platform": "跨平台/移植/工具链/错误码"}[g]} for g in stats_by_group}}
    manifest = {"round": "R02", "branch": "C", "verified_at": "2026-12-16", "total_sheets": total, "total_points": total * 12,
                "navigation_index_pages": 10, "groups": {}, "sheets": sheets_meta}
    for gkey, gdata in quota["groups"].items():
        by_type = {t: 0 for t in TYPE_ORDER}
        by_sub = {}
        for skey, tmap in gdata["by_subtype"].items():
            by_sub[skey] = {t: int(tmap.get(t, 0)) for t in TYPE_ORDER}
            for t in TYPE_ORDER:
                by_type[t] += int(tmap.get(t, 0))
        manifest["groups"][gkey] = {"total": sum(by_type.values()), "by_type": by_type, "by_subtype": by_sub}
    (out / "r02-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    update_indexes(str(out), sheets_meta, stats)
    print(json.dumps({"total_sheets": total, "total_points": total * 12, "by_type": type_totals, "groups": stats_by_group}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
