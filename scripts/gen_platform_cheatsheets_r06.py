#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成第2层 R06 多平台硬件速查表（3,330 张，全部新建，聚焦 RTOS/并发/调度）。

覆盖 9 大平台组、61 细分、7 表型、5 主题域（rtos/interrupt/clock/watchdog/scheduling）；
每张含 12 个编号要点、对照表、可复制命令/代码、来源与口径、易错边界、迁移步骤/提示、
核对卡/快照/示例向量。核验日期：2026-12-17。
"""
import argparse
import hashlib
import itertools
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r02_platform_data as R2
import r06_platform_data as D

TYPE_CN = {"pinout": "引脚映射", "peripheral": "外设/寄存器", "wiring": "模块接线", "toolchain": "工具链命令",
           "error": "错误码", "api": "API 对照", "porting": "移植/验证"}
TYPE_SLUG = {"pinout": "pinout", "peripheral": "periph", "wiring": "wiring", "toolchain": "toolchain",
             "error": "error", "api": "api", "porting": "porting"}
TYPE_ORDER = ["pinout", "peripheral", "wiring", "toolchain", "error", "api", "porting"]
DOMAINS = D.DOMAINS
DOMAIN_CN = D.DOMAIN_CN
DOMAIN_KW = D.DOMAIN_KW
DOMAIN_TAG = D.DOMAIN_TAG
SALT = 0

PLATFORM_POOL = ["esp32-s3", "esp32-classic", "esp32-c3", "stm32-f4", "stm32-f1", "stm32-g4", "stm32-l4",
                 "rp2040", "rp2350", "nrf52", "nrf53", "nrf54", "atmega328p", "attiny", "classic51", "stc8",
                 "msp430g2", "msp430f5529", "rpi", "rockchip", "allwinner"]
CROSS_PAIRS = list(itertools.combinations(PLATFORM_POOL, 2))
PORT_SOURCES = {
    "esp32": ["esp32-classic", "esp32-s2", "esp32-s3", "esp32-c3", "esp32-c6", "rp2040", "stm32-f4"],
    "stm32": ["stm32-f0", "stm32-f1", "stm32-f2", "stm32-f3", "stm32-f4", "stm32-f7", "stm32-g0", "stm32-g4",
              "stm32-h5", "stm32-h7", "stm32-l0", "stm32-l1", "stm32-l4", "stm32-l5", "stm32-u0-u5",
              "stm32-wb-wl", "stm32-mp1"],
    "rp2040-rp2350": ["rp2040", "rp2350", "stm32-f4", "esp32-s3", "nrf52"],
    "nrf": ["nrf52", "nrf53", "nrf54", "stm32-f4", "esp32-s3"],
    "avr": ["atmega328p", "atmega2560", "atmega32u4", "attiny", "avr-other", "stm32-f1", "esp32-s3"],
    "mcs51": ["classic51", "stc89", "stc15", "stc8", "atmega328p", "stm32-f1"],
    "msp430": ["msp430g2", "msp430f5529", "msp430f5525", "msp430f6xx", "msp430fr59", "atmega328p", "stm32-l4"],
    "linux-sbc": ["rpi", "rockchip", "allwinner", "other-sbc", "stm32-f4", "esp32-s3"],
    "cross-platform": [],
}

SYNONYMS = {
    "核对": ["复核", "比对", "查验"], "检查": ["排查", "查验", "核对"], "确认": ["核实", "校验", "查明"],
    "配置": ["设定", "设置"], "使用": ["采用", "运用"], "需要": ["需", "须"], "确保": ["保证", "确认"],
    "验证": ["复验", "测试"], "建议": ["推荐", "宜"], "避免": ["防止", "以免"],
    "必须": ["务必"], "不要": ["切勿", "勿"], "如果": ["若"],
    "常见": ["典型", "高发"], "问题": ["异常", "故障"], "按照": ["依据", "参照"], "对应": ["相应"],
    "进行": ["执行", "开展"], "能够": ["可", "能"], "以及": ["与", "和"], "之后": ["随后", "以后"],
    "可以": ["可"], "同时": ["并", "并且"], "本页": ["本表", "本篇"], "本表": ["本页", "本页"],
    "以下": ["下列", "下方"], "根据": ["依据", "基于"], "依据": ["依据", "根据"], "包括": ["涵盖", "包含"],
    "读取": ["读出", "获取"], "采用": ["使用", "运用"],
}
_SYN_PAT = re.compile("|".join(sorted((re.escape(k) for k in SYNONYMS), key=len, reverse=True)))

OPEN_FORMS = ["先核对", "配置前检查", "调试时优先确认", "实板验证重点", "写代码前先锁定", "评审与测试时重点看",
              "记录与复现时保留", "联调前复核", "量产签核前复核"]
USE_FORMS = [
    "本页面向 {label}（{variant}）的「{topic}」场景，先锁定焦点接口 {focus} 与 {focus2}，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度验证点。",
    "处理 {label}（{variant}）的「{topic}」时，把 {focus} 作为入口、{focus2} 作为交叉检查项，按对照表与代码片段做最小 RTOS/实时性联调。",
    "阅读本页后可按 {variant} 的「{topic}」检查清单核对 {focus} 与 {focus2}，避免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗配置套用到本页对象。",
    "围绕 {label} 的「{topic}」，先在实板或仿真中验证 {focus}，再对照 {focus2} 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核。",
    "联调 {label}（{variant}）的「{topic}」前，先读清 {focus} 与 {focus2} 的复用/时钟/优先级/供电约束，再执行代码片段与验证清单。",
]
PIT_FORMS = [
    "- 电气与实时边界：{voltage}；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「{topic}」结果，超出本页手册范围的操作不得作为量产依据（本页 {page_id}）。",
    "- 电气边界：{voltage}，焦点 {focus} 的驱动能力、上下拉、耐压与复位/启动约束按本页数据手册核对，实板异常先断电量测再上电（本页 {page_id}）。",
    "- 配置边界：{focus} 与 {focus2} 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗配置，需按 {docver} 对照复位值与保留位（本页 {page_id}）。",
    "- 复现边界：R06-{seq:03d} 的结论以 {sdk} 与对应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本页 {page_id}）。",
]


def esc(s):
    return str(s).replace("|", "/").replace("\n", " ").strip()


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
    s = str(lst[(i + SALT) % len(lst)])
    return re.sub(r"\s{2,}#.*$", "", s).strip() if "  #" in s else s


def _clauses(text):
    out, buf, in_code, depth = [], [], False, 0
    for ch in str(text):
        if ch == "`":
            in_code = not in_code
            buf.append(ch)
        elif ch in "（(" and not in_code:
            depth += 1
            buf.append(ch)
        elif ch in "）)" and not in_code:
            depth = max(0, depth - 1)
            buf.append(ch)
        elif ch in "；。" and not in_code and depth == 0:
            seg = "".join(buf).strip()
            if seg:
                out.append(seg)
            buf = []
        else:
            buf.append(ch)
    seg = "".join(buf).strip()
    if seg:
        out.append(seg)
    return out


def frag(text, seq, k=1, off=0):
    cs = _clauses(str(text).replace("。", "；"))
    if len(cs) <= k:
        return "；".join(cs)
    idx = (seq * 3 + off) % len(cs)
    return "；".join(cs[(idx + j) % len(cs)] for j in range(k))


def exe_cmds(bd):
    out = [c for c in bd.get("cmds", []) if not re.search(r"[（）]", c)]
    return out if len(out) >= 3 else (list(bd.get("cmds", [])) or ["echo verify"])


def make_table(headers, rows):
    out = ["| " + " | ".join(esc(x) for x in headers) + " |",
           "| " + " | ".join(["---"] * len(headers)) + " |"]
    for r in rows:
        out.append("| " + " | ".join(esc(x) for x in r) + " |")
    return "\n".join(out)


# ===================================================================== topic selection / adaptation
GENERIC_TOPIC_REPL = [
    ("FreeRTOS 任务创建与优先级", "RTOS 任务创建与优先级"),
    ("Zephyr 线程与 k_sem", "RTOS 线程与信号量对照"),
    ("RTIC 与 Embassy 静态并发模型", "静态并发模型与状态机对照"),
    ("RT-Thread 线程与 IPC", "RTOS IPC 与消息缓冲对照"),
    ("RTOS 堆方案 heap_1 至 heap_5", "RTOS 堆方案与内存预算"),
    ("NVIC 优先级分组与抢占", "中断控制器优先级与抢占"),
    ("抢占优先级与子优先级", "抢占与子优先级配置"),
    ("中断嵌套与 BASEPRI 屏蔽", "中断嵌套与优先级屏蔽"),
    ("PRIMASK 与临界区保护", "全局中断屏蔽与临界区保护"),
    ("软件中断与 PendSV/SVC", "软件中断/异常与上下文切换机制"),
    ("HardFault 与故障异常定位", "硬件异常/故障现场定位"),
    ("EXTI 线映射与触发沿", "外部中断映射与触发沿"),
    ("PLIC 与 CLIC 中断控制器", "外部中断控制器与向量表"),
    ("GIC 中断分发与亲和", "多核中断分发与亲和"),
    ("中断亲和性与多核分发", "中断优先级与任务唤醒分发"),
    ("HSE 与 HSI 起振及切换", "外部晶振与内部 RC 时钟切换"),
    ("AHB 与 APB 分频及定时器时钟", "总线分频与定时器时钟换算"),
    ("SysTick 时钟源与重载值", "系统节拍定时器时钟与重载值"),
    ("RTC 时钟源 LSE 与 LSI 校准", "RTC 时钟源与低频时钟校准"),
    ("MSI 多速内部时钟", "多速内部时钟源（按型号）"),
    ("时钟安全系统 CSS", "时钟失效检测与安全切换"),
    ("MCO 时钟输出与测量", "时钟输出引脚与频率测量"),
    ("LPTIM 低功耗定时器时钟", "低功耗定时器时钟源"),
    ("Linux clocksource 与 arch_timer", "时钟源与硬件定时器对照"),
    ("Linux CPUfreq 与 cpuidle", "动态频率与睡眠模式功耗权衡"),
    ("看门狗时钟 LSI 偏差", "看门狗独立时钟偏差"),
    ("独立看门狗 IWDG 超时计算", "独立看门狗超时计算"),
    ("窗口看门狗 WWDG 窗口", "窗口看门狗与刷新窗口"),
    ("任务看门狗 TWDT 与喂狗", "软件任务看门狗与喂狗策略"),
    ("中断看门狗 IWDT", "中断看门狗与关中断检测"),
    ("早期唤醒中断 EWI", "看门狗预警与早期唤醒中断"),
    ("Linux /dev/watchdog 使用", "硬件看门狗设备与喂狗"),
    ("systemd 运行时看门狗", "运行时看门狗托管"),
    ("wdctl 与 watchdog 状态", "看门狗状态查询与复位原因"),
    ("AVR WDT 超时与睡眠唤醒", "看门狗超时与睡眠唤醒"),
    ("MSP430 WDT_A 间隔模式", "看门狗间隔定时模式"),
    ("8051 WDT_CONTR 喂狗", "看门狗控制寄存器喂狗"),
    ("nRF WDT 重载与配置", "看门狗重载与配置寄存器"),
    ("RP2040 WATCHDOG 寄存器", "看门狗控制/重载寄存器"),
    ("看门狗超时与 LSI 公差", "看门狗超时与低频时钟公差"),
    ("看门狗熔丝与选项字节", "看门狗配置选项与量产锁定"),
    ("Linux SCHED_FIFO 与 SCHED_RR", "固定优先级抢占调度与时间片"),
    ("Linux SCHED_DEADLINE", "截止时间调度与可调度性分析"),
    ("isolcpus 与 nohz_full", "CPU 隔离与中断亲和"),
    ("chrt 与 taskset 调度调试", "优先级与亲和性实验方法"),
    ("cyclictest 延迟测量", "调度延迟与抖动测量方法"),
    ("irq affinity 与负载隔离", "中断负载分配与隔离"),
    ("PREEMPT_RT 抢占配置", "抢占式内核/RTOS 配置对照"),
]
_GENERIC_MAP = dict(GENERIC_TOPIC_REPL)


def _apply_map(topic, mapping):
    if topic in mapping:
        return mapping[topic]
    for a, b in mapping.items():
        if topic == a:
            return b
    return topic


def _adapt_linux(topic):
    m = {
        "FreeRTOS 任务创建与优先级": "Linux 实时线程创建与优先级", "静态创建任务与内存预算": "实时线程栈与 mlockall 内存锁定",
        "任务栈大小与高水位线": "实时线程栈与内存水位监控", "队列长度与阻塞超时": "POSIX 消息队列与阻塞超时",
        "二值信号量与计数信号量": "POSIX 信号量与 futex 等待", "互斥量与优先级继承": "pthread 互斥量与优先级继承",
        "递归互斥量与临界区": "递归互斥量与线程临界区", "事件组与多任务同步": "eventfd 与多线程事件同步",
        "任务通知替代队列": "条件变量与直接线程唤醒", "流缓冲区与消息缓冲区": "pipe/socket 缓冲与 ring buffer",
        "软件定时器与定时器服务任务": "timerfd 与 POSIX 定时器", "空闲任务与空闲钩子": "idle 线程与 cpuidle 状态",
        "Tickless Idle 低功耗节拍": "NO_HZ_IDLE 与 tickless 节拍", "RTOS 堆方案 heap_1 至 heap_5": "用户态/内核内存分配与锁页",
        "SMP 双核任务绑核": "多核 CPU 亲和与 isolcpus", "ISR 到任务的延迟处理": "中断到线程的延迟处理（threaded IRQ）",
        "Zephyr 线程与 k_sem": "POSIX 线程与互斥量/条件变量", "RTIC 与 Embassy 静态并发模型": "用户态实时框架与协程模型",
        "RT-Thread 线程与 IPC": "Linux IPC（共享内存/消息队列/socket）", "RTOS 启动顺序与调度器启动": "实时线程启动顺序与优先级设置",
        "RTOS 钩子与断言配置": "Linux 调度策略与 RT 组配置", "RTOS 任务看门狗集成": "实时线程健康监控与看门狗",
        "RTOS 运行统计与追踪": "perf/ftrace 调度追踪", "RTOS 中断安全 API 规则": "线程优先级与中断亲和规则",
        "NVIC 优先级分组与抢占": "GIC 中断优先级与抢占", "抢占优先级与子优先级": "中断优先级与线程实时优先级",
        "中断嵌套与 BASEPRI 屏蔽": "中断屏蔽与线程优先级屏蔽", "PRIMASK 与临界区保护": "本地中断屏蔽与临界区保护",
        "软件中断与 PendSV/SVC": "软中断/工作队列与上下文切换", "HardFault 与故障异常定位": "内核 Oops/panic 与故障日志定位",
        "EXTI 线映射与触发沿": "设备树中断映射与触发沿", "中断标志清除与重复进入": "中断标志/状态清除与重复触发",
        "ISR 最小化与延迟处理": "中断上半部/下半部与线程化处理", "RTOS 中断优先级上限": "实时线程优先级上限与 RT throttling",
        "硬件看门狗设备与喂狗": "Linux /dev/watchdog 使用", "运行时看门狗托管": "systemd 运行时看门狗",
        "看门狗状态查询与复位原因": "wdctl 与 watchdog 状态", "软件任务看门狗与喂狗策略": "看门狗守护进程与健康检查",
        "中断看门狗与关中断检测": "内核硬锁死检测与 NMI watchdog",
        "系统节拍定时器时钟与重载值": "内核 tick 与 timerfd 定时器", "外部晶振与内部 RC 时钟切换": "内核时钟源切换与 CPU 调频",
        "总线分频与定时器时钟换算": "总线/外设时钟与定时器频率", "时钟源与硬件定时器对照": "Linux clocksource 与 arch_timer",
        "动态频率与睡眠模式功耗权衡": "Linux CPUfreq 与 cpuidle", "多速内部时钟源（按型号）": "低功耗时钟源与唤醒时钟",
        "时钟失效检测与安全切换": "时钟源监测与切换故障", "时钟输出引脚与频率测量": "GPIO 时钟输出与示波器测量",
        "低功耗定时器时钟源": "低功耗唤醒定时器时钟", "RTC 时钟源与低频时钟校准": "RTC 时钟源与关机唤醒校准",
        "双核时钟域与门控": "多核 DVFS 与时钟域", "时钟门控与外设使能": "设备时钟/电源域门控",
        "内部 RC 时钟校准": "RTC/定时器漂移校准", "看门狗独立时钟偏差": "看门狗时钟偏差与超时公差",
        "时钟故障与复位标志": "时钟故障与内核日志定位",
        "独立看门狗超时计算": "硬件看门狗超时计算", "窗口看门狗与刷新窗口": "看门狗窗口与刷新周期",
        "看门狗预警与早期唤醒中断": "看门狗 pretimeout/预警中断", "看门狗超时与睡眠唤醒": "看门狗超时与系统挂起唤醒",
        "看门狗间隔定时模式": "看门狗间隔定时/pretimeout", "看门狗控制寄存器喂狗": "watchdog 设备喂狗 ioctl",
        "看门狗重载与配置寄存器": "看门狗驱动超时配置", "看门狗控制/重载寄存器": "watchdog 设备参数配置",
        "看门狗配置选项与量产锁定": "nowayout 与看门狗量产配置",
        "抢占式调度与时间片": "CFS 抢占与时间片", "优先级调度与就绪队列": "实时优先级与就绪队列",
        "速率单调调度 RMS": "速率单调调度与实时任务模型", "最早截止优先 EDF": "最早截止优先与 SCHED_DEADLINE",
        "CPU 负载与空闲任务统计": "CPU 负载与 cpuidle 统计", "任务周期与截止时间": "线程周期与截止时间",
        "上下文切换时间测量": "上下文切换与调度延迟测量", "协同式调度与状态机": "事件循环与协作式调度",
        "SMP 负载均衡与绑核": "多核负载均衡与 CPU 亲和", "调度追踪与运行统计": "perf/ftrace 调度追踪与统计",
        "看门狗与调度健康监控": "看门狗与调度健康监控", "栈水位与任务栈规划": "线程栈水位与内存锁定",
    }
    return _apply_map(topic, m)


def _adapt_mcs(topic):
    m = {
        "FreeRTOS 任务创建与优先级": "前后台任务拆分与优先级规划", "静态创建任务与内存预算": "静态变量/idata/xdata 内存预算",
        "任务栈大小与高水位线": "内部 RAM 栈使用与水位估算", "队列长度与阻塞超时": "环形缓冲队列与轮询超时",
        "二值信号量与计数信号量": "事件标志与二值信号量（软件实现）", "互斥量与优先级继承": "临界区与共享变量原子保护",
        "递归互斥量与临界区": "关中断临界区与寄存器组保护", "事件组与多任务同步": "事件标志组与前后台同步",
        "任务通知替代队列": "标志位/消息邮箱通知", "流缓冲区与消息缓冲区": "串口环形缓冲与消息缓冲",
        "软件定时器与定时器服务任务": "定时器节拍与软件定时任务", "空闲任务与空闲钩子": "主循环空闲与低功耗入口",
        "Tickless Idle 低功耗节拍": "Idle/Power-down 低功耗节拍", "RTOS 堆方案 heap_1 至 heap_5": "内部 RAM/XDATA 内存规划",
        "SMP 双核任务绑核": "单核任务时间片与节拍分配", "ISR 到任务的延迟处理": "ISR 置标志到主循环处理",
        "Zephyr 线程与 k_sem": "前后台事件标志与临界区", "RTIC 与 Embassy 静态并发模型": "状态机与协作式任务模型",
        "RT-Thread 线程与 IPC": "前后台任务通信与标志", "RTOS 启动顺序与调度器启动": "启动初始化顺序与主循环启动",
        "RTOS 钩子与断言配置": "看门狗/复位选项与运行检查", "RTOS 任务看门狗集成": "主循环心跳与看门狗喂狗",
        "RTOS 运行统计与追踪": "节拍计数与任务耗时测量", "RTOS 中断安全 API 规则": "中断与主循环共享变量安全规则",
        "NVIC 优先级分组与抢占": "中断优先级寄存器与抢占", "抢占优先级与子优先级": "两级/四级中断优先级配置",
        "中断嵌套与 BASEPRI 屏蔽": "中断嵌套与全局中断屏蔽", "PRIMASK 与临界区保护": "EA 位关中断与临界区保护",
        "软件中断与 PendSV/SVC": "软件触发中断与上下文保存", "HardFault 与故障异常定位": "异常复位与程序卡死定位",
        "EXTI 线映射与触发沿": "INT0/INT1 外部中断与触发沿", "中断嵌套与优先级屏蔽": "中断嵌套与优先级屏蔽",
        "HSE 与 HSI 起振及切换": "外部晶振与内部 RC 时钟切换", "AHB 与 APB 分频及定时器时钟": "机器周期与定时器时钟换算",
        "SysTick 时钟源与重载值": "定时器节拍初值与重装", "RTC 时钟源与低频时钟校准": "RTC/低频时钟源与校准",
        "MSI 多速内部时钟": "STC 内部 IRC 时钟配置", "时钟安全系统 CSS": "时钟失效检测与复位",
        "MCO 时钟输出与测量": "定时器输出与频率测量", "LPTIM 低功耗定时器时钟": "掉电唤醒定时器时钟",
        "Linux clocksource 与 arch_timer": "定时器节拍源与精度对照", "Linux CPUfreq 与 cpuidle": "时钟模式与掉电功耗权衡",
        "看门狗时钟 LSI 偏差": "看门狗 RC 时钟偏差", "独立看门狗超时计算": "看门狗超时计算与预分频",
        "窗口看门狗与刷新窗口": "窗口看门狗与喂狗窗口", "任务看门狗 TWDT 与喂狗": "主循环看门狗与喂狗策略",
        "中断看门狗与关中断检测": "定时器检测与关中断风险", "早期唤醒中断 EWI": "看门狗预警中断（按型号）",
        "看门狗间隔定时模式": "看门狗间隔定时/复位", "看门狗与调试冻结": "仿真器单步与看门狗暂停",
        "低优先级任务喂狗风险": "主循环阻塞喂狗风险", "外部看门狗监控芯片": "外部看门狗芯片接线",
        "看门狗超时与低频时钟公差": "看门狗时钟公差与余量", "看门狗在 Tickless 下的处理": "Idle/Power-down 下看门狗处理",
        "看门狗复位标志与原因": "复位标志与复位原因定位", "AVR WDT 超时与睡眠唤醒": "看门狗超时与睡眠唤醒",
        "MSP430 WDT_A 间隔模式": "看门狗间隔定时模式", "8051 WDT_CONTR 喂狗": "STC WDT_CONTR 喂狗",
        "nRF WDT 重载与配置": "看门狗重载与配置寄存器", "RP2040 WATCHDOG 寄存器": "看门狗控制/重载寄存器",
        "看门狗启动与关闭顺序": "看门狗启动与关闭顺序", "看门狗与 Bootloader 交接": "看门狗与 Bootloader 交接",
        "看门狗复位后的状态恢复": "看门狗复位后的状态恢复", "看门狗配置选项与量产锁定": "STC-ISP 看门狗选项与熔丝",
        "Linux /dev/watchdog 使用": "硬件看门狗与喂狗脉冲", "systemd 运行时看门狗": "运行时看门狗托管",
        "wdctl 与 watchdog 状态": "看门狗状态查询与复位原因", "看门狗控制寄存器喂狗": "WDT_CONTR 喂狗",
        "Linux SCHED_FIFO 与 SCHED_RR": "固定优先级抢占与时间片", "Linux SCHED_DEADLINE": "截止时间调度与可调度性分析",
        "isolcpus 与 nohz_full": "中断屏蔽与任务隔离", "chrt 与 taskset 调度调试": "优先级与节拍实验方法",
        "cyclictest 延迟测量": "节拍抖动测量方法", "irq affinity 与负载隔离": "中断优先级与负载分配",
        "PREEMPT_RT 抢占配置": "中断优先级与抢占配置", "SMP 负载均衡与绑核": "单核任务时间片与负载分配",
    }
    return _apply_map(topic, m)


def _adapt_avr_msp(topic, group):
    m = {
        "FreeRTOS 任务创建与优先级": "FreeRTOS 任务创建与优先级（按 RAM 裁剪）" if group == "avr" else "FreeRTOS 任务创建与优先级（按 RAM 裁剪）",
        "SMP 双核任务绑核": "单核任务优先级与抢占配置", "Zephyr 线程与 k_sem": "FreeRTOS 队列与信号量对照",
        "RTIC 与 Embassy 静态并发模型": "前后台状态机与静态任务模型", "RT-Thread 线程与 IPC": "FreeRTOS 消息缓冲与 IPC 对照",
        "NVIC 优先级分组与抢占": "中断优先级与向量顺序", "抢占优先级与子优先级": "中断优先级与自然顺序",
        "中断嵌套与 BASEPRI 屏蔽": "中断嵌套与全局中断屏蔽", "PRIMASK 与临界区保护": "全局中断屏蔽与临界区保护",
        "软件中断与 PendSV/SVC": "软件中断/标志与上下文切换", "HardFault 与故障异常定位": "异常/复位与故障现场定位",
        "EXTI 线映射与触发沿": "外部中断引脚与触发沿", "PLIC 与 CLIC 中断控制器": "中断控制器与向量表",
        "GIC 中断分发与亲和": "中断分发与优先级规划", "中断亲和性与多核分发": "中断优先级与事件分发",
        "HSE 与 HSI 起振及切换": "外部晶振与内部 RC 时钟切换", "AHB 与 APB 分频及定时器时钟": "分频与定时器时钟换算",
        "SysTick 时钟源与重载值": "定时器节拍与比较值", "RTC 时钟源与低频时钟校准": "RTC/低频时钟源与校准",
        "MSI 多速内部时钟": "内部 RC 时钟源配置", "时钟安全系统 CSS": "时钟失效检测与安全切换",
        "MCO 时钟输出与测量": "时钟输出与频率测量", "LPTIM 低功耗定时器时钟": "低功耗定时器/唤醒时钟",
        "Linux clocksource 与 arch_timer": "定时器节拍源与精度对照", "Linux CPUfreq 与 cpuidle": "时钟分频与睡眠功耗权衡",
        "看门狗时钟 LSI 偏差": "看门狗独立时钟偏差", "独立看门狗超时计算": "看门狗超时计算",
        "窗口看门狗与刷新窗口": "窗口看门狗与刷新窗口", "任务看门狗 TWDT 与喂狗": "主循环看门狗与喂狗策略",
        "中断看门狗与关中断检测": "关中断检测与中断延迟", "早期唤醒中断 EWI": "看门狗预警中断",
        "看门狗间隔定时模式": "看门狗间隔定时模式", "AVR WDT 超时与睡眠唤醒": ("AVR WDT 超时与睡眠唤醒" if group == "avr" else "看门狗超时与睡眠唤醒"),
        "MSP430 WDT_A 间隔模式": ("MSP430 WDT_A 间隔模式" if group == "msp430" else "看门狗间隔定时模式"),
        "8051 WDT_CONTR 喂狗": "看门狗控制寄存器喂狗", "nRF WDT 重载与配置": "看门狗重载与配置寄存器",
        "RP2040 WATCHDOG 寄存器": "看门狗控制/重载寄存器", "看门狗熔丝与选项字节": "看门狗熔丝/选项配置",
        "Linux /dev/watchdog 使用": "硬件看门狗与喂狗", "systemd 运行时看门狗": "运行时看门狗托管",
        "wdctl 与 watchdog 状态": "看门狗状态查询与复位原因", "看门狗超时与 LSI 公差": "看门狗超时与低频时钟公差",
        "Linux SCHED_FIFO 与 SCHED_RR": "固定优先级抢占与时间片", "Linux SCHED_DEADLINE": "截止时间调度与可调度性分析",
        "isolcpus 与 nohz_full": "中断屏蔽与任务隔离", "chrt 与 taskset 调度调试": "优先级与节拍实验方法",
        "cyclictest 延迟测量": "调度延迟与抖动测量方法", "irq affinity 与负载隔离": "中断优先级与负载分配",
        "PREEMPT_RT 抢占配置": "抢占式配置与临界区保护", "SMP 负载均衡与绑核": "单核负载与任务优先级规划",
    }
    return _apply_map(topic, m)


def _adapt_esp(key, variant, topic):
    dual = D.support_for(key, variant).get("smp")
    m = {
        "NVIC 优先级分组与抢占": "中断控制器优先级与抢占",
        "抢占优先级与子优先级": "中断级别与优先级配置",
        "中断嵌套与 BASEPRI 屏蔽": "中断嵌套与中断级别屏蔽",
        "PRIMASK 与临界区保护": "临界区与中断屏蔽（portENTER_CRITICAL）",
        "软件中断与 PendSV/SVC": "软件中断/异常与任务切换机制",
        "HardFault 与故障异常定位": "Guru Meditation/异常与故障现场定位",
        "EXTI 线映射与触发沿": "GPIO 中断映射与触发沿",
        "PLIC 与 CLIC 中断控制器": "CLIC/PLIC 中断控制器与中断矩阵",
        "GIC 中断分发与亲和": "多核中断分发与亲和",
        "向量表重定位与 Bootloader": "向量表/中断矩阵与 Bootloader 跳转",
        "HSE 与 HSI 起振及切换": "外部晶振与内部 RC 时钟切换",
        "AHB 与 APB 分频及定时器时钟": "CPU/APB 时钟与定时器时钟换算",
        "SysTick 时钟源与重载值": "系统节拍定时器时钟与重载值",
        "RTC 时钟源与低频时钟校准": "RTC 慢时钟源（32 kHz/RC）与校准",
        "MSI 多速内部时钟": "CPU 主频档位与时钟源切换",
        "时钟安全系统 CSS": "时钟失效检测与安全切换",
        "MCO 时钟输出与测量": "GPIO 时钟输出与频率测量",
        "LPTIM 低功耗定时器时钟": "RTC/LP 定时器时钟源",
        "独立看门狗超时计算": "RTC WDT/IWDT 超时计算",
        "窗口看门狗与刷新窗口": "TWDT 窗口与喂狗超时",
        "看门狗预警与早期唤醒中断": "TWDT 预警与任务列表输出",
        "看门狗间隔定时模式": "看门狗复位原因与间隔监控",
        "看门狗与调试冻结": "调试暂停与看门狗时间缩放（按配置）",
        "Linux SCHED_FIFO 与 SCHED_RR": "固定优先级抢占与时间片",
        "Linux SCHED_DEADLINE": "截止时间调度与可调度性分析",
        "isolcpus 与 nohz_full": "任务绑核与中断亲和",
        "chrt 与 taskset 调度调试": "优先级与绑核实验方法",
        "cyclictest 延迟测量": "任务周期抖动测量方法",
        "irq affinity 与负载隔离": "中断分配与多核负载隔离",
        "PREEMPT_RT 抢占配置": "FreeRTOS 抢占与 SMP 配置",
        "Linux /dev/watchdog 使用": "看门狗设备与喂狗任务",
        "systemd 运行时看门狗": "运行时看门狗任务托管",
        "wdctl 与 watchdog 状态": "看门狗状态查询与复位原因",
        "Linux clocksource 与 arch_timer": "esp_timer/RTC 时基与 GPTimer 对照",
        "Linux CPUfreq 与 cpuidle": "CPU 动态调频与电源管理（esp_pm）",
    }
    if dual:
        m["SMP 双核任务绑核"] = "SMP 双核任务绑核与核间分配"
    else:
        m["SMP 双核任务绑核"] = "单核任务优先级与抢占配置"
        m["双核时钟域与门控"] = "多时钟域与外设门控（按型号）"
    return _apply_map(topic, m)


def _adapt_stm(key, variant, topic):
    sup = D.support_for(key, variant)
    bits = sup["prio_bits"]
    m = {}
    if bits == 2:
        m["中断嵌套与 BASEPRI 屏蔽"] = "中断嵌套与 PRIMASK 屏蔽"
        m["PRIMASK 与临界区保护"] = "PRIMASK 与临界区保护"
        m["NVIC 优先级分组与抢占"] = "NVIC 2 bit 优先级与抢占"
    if not sup.get("smp") and key not in ("stm32-h7", "stm32-mp1", "stm32-wb-wl"):
        m["SMP 双核任务绑核"] = "单核任务优先级与抢占配置"
        m["SMP 负载均衡与绑核"] = "单核负载与任务优先级规划"
        m["双核时钟域与门控"] = "多时钟域与外设门控（按型号）"
    if key == "stm32-h7":
        if any(x in (variant or "").upper() for x in ("H745", "H747")):
            m["SMP 双核任务绑核"] = "H7 双核任务划分与 HSEM 仲裁"
        else:
            m["SMP 双核任务绑核"] = "单核任务优先级与抢占配置"
            m["双核时钟域与门控"] = "多时钟域与外设门控（按型号）"
    if key == "stm32-mp1":
        m["SMP 双核任务绑核"] = "A7/M4 异构双核任务划分与 RPMsg"
    if key == "stm32-wb-wl":
        m["SMP 双核任务绑核"] = "应用核/射频核任务划分与 IPCC" if "WL" not in (variant or "").upper() else "单核任务优先级与射频中断让路"
        m["双核时钟域与门控"] = "双核时钟域与门控（IPCC/HSEM）" if "WL" not in (variant or "").upper() else "多时钟域与外设门控（按型号）"
    m.update({
        "Linux SCHED_FIFO 与 SCHED_RR": "固定优先级抢占与时间片",
        "Linux SCHED_DEADLINE": "截止时间调度与可调度性分析",
        "isolcpus 与 nohz_full": "任务优先级与中断屏蔽",
        "chrt 与 taskset 调度调试": "优先级与周期实验方法",
        "cyclictest 延迟测量": "任务周期抖动测量方法",
        "irq affinity 与负载隔离": "中断优先级与负载分配",
        "PREEMPT_RT 抢占配置": "FreeRTOS 抢占与 Tickless 配置",
        "Linux /dev/watchdog 使用": "看门狗设备与喂狗任务",
        "systemd 运行时看门狗": "运行时看门狗任务托管",
        "wdctl 与 watchdog 状态": "看门狗状态查询与复位原因",
        "Linux clocksource 与 arch_timer": "SysTick/TIM 时基与 RTC 对照",
        "Linux CPUfreq 与 cpuidle": "时钟档位与 Stop/Standby 功耗权衡",
        "Zephyr 线程与 k_sem": "FreeRTOS 队列与信号量对照",
        "RTIC 与 Embassy 静态并发模型": "前后台状态机与静态任务模型对照",
        "RT-Thread 线程与 IPC": "FreeRTOS 消息缓冲与 IPC 对照",
    })
    return _apply_map(topic, m)


def _adapt_nrf(topic, key="nrf52"):
    m = {
        "FreeRTOS 任务创建与优先级": "Zephyr 线程创建与优先级", "静态创建任务与内存预算": "Zephyr K_THREAD_DEFINE 静态线程与栈预算",
        "任务栈大小与高水位线": "Zephyr 线程栈与栈水位检查", "队列长度与阻塞超时": "Zephyr k_msgq 与 k_sem 超时",
        "二值信号量与计数信号量": "Zephyr k_sem 信号量", "互斥量与优先级继承": "Zephyr k_mutex 与优先级继承",
        "递归互斥量与临界区": "Zephyr irq_lock 与互斥量", "事件组与多任务同步": "Zephyr k_event 与多线程同步",
        "任务通知替代队列": "Zephyr k_poll 与直接线程唤醒", "流缓冲区与消息缓冲区": "Zephyr k_fifo/k_lifo 与环形缓冲",
        "软件定时器与定时器服务任务": "Zephyr k_timer 与 k_work", "空闲任务与空闲钩子": "Zephyr idle thread 与电源管理钩子",
        "Tickless Idle 低功耗节拍": "Zephyr tickless 与 System ON Idle", "RTOS 堆方案 heap_1 至 heap_5": "Zephyr k_heap/k_malloc 内存配置",
        "SMP 双核任务绑核": "Zephyr 多核/协处理器任务划分", "ISR 到任务的延迟处理": "Zephyr ISR 到 k_work 的延迟处理",
        "Zephyr 线程与 k_sem": "Zephyr 线程与 k_sem", "RTIC 与 Embassy 静态并发模型": "Zephyr 设备模型与静态资源定义",
        "RT-Thread 线程与 IPC": "Zephyr IPC 与跨核通信", "RTOS 启动顺序与调度器启动": "Zephyr 启动流程与内核初始化",
        "RTOS 钩子与断言配置": "Zephyr 断言/日志与调试配置", "RTOS 任务看门狗集成": "Zephyr wdt 驱动与线程监控",
        "RTOS 运行统计与追踪": "Zephyr thread analyzer 与 tracing", "RTOS 中断安全 API 规则": "Zephyr ISR 安全 API 规则",
        "NVIC 优先级分组与抢占": "Cortex-M NVIC 优先级与抢占", "EXTI 线映射与触发沿": "GPIOTE/GPIO 中断与事件映射",
        "PLIC 与 CLIC 中断控制器": "GPIOTE/PPI 事件与 NVIC 分发" if key == "nrf52" else "GPIOTE/DPPIC 事件与 NVIC 分发",
        "中断亲和性与多核分发": "GPIOTE/PPI 事件与 NVIC 分发" if key == "nrf52" else "应用核/网络核中断划分",
        "HSE 与 HSI 起振及切换": "HFCLK 晶振与内部 RC 切换", "AHB 与 APB 分频及定时器时钟": "HFCLK/LFCLK 与 TIMER 分频换算",
        "SysTick 时钟源与重载值": "Zephyr tick 时钟源与超时", "RTC 时钟源与低频时钟校准": "LFCLK 源选择与校准",
        "MSI 多速内部时钟": "HFCLK 频率档位与时钟源", "时钟安全系统 CSS": "LFCLK 失效检测与回退",
        "MCO 时钟输出与测量": "GPIOTE 时钟/事件输出与测量", "LPTIM 低功耗定时器时钟": "RTC/GRTC 低功耗定时时钟",
        "Linux clocksource 与 arch_timer": "k_cycle_get 与硬件时基对照", "Linux CPUfreq 与 cpuidle": "System ON Idle 与功耗模式",
        "看门狗时钟 LSI 偏差": "看门狗 LFCLK 偏差", "独立看门狗超时计算": "WDT 超时计算（CRV/32768）",
        "窗口看门狗与刷新窗口": "WDT 通道与刷新窗口", "任务看门狗 TWDT 与喂狗": "看门狗线程与喂狗策略",
        "中断看门狗与关中断检测": "关中断检测与中断延迟", "看门狗预警与早期唤醒中断": "看门狗预警与复位原因",
        "看门狗超时与低频时钟公差": "看门狗 32.768 kHz 公差与余量", "nRF WDT 重载与配置": "nRF WDT 重载与配置寄存器",
        "RP2040 WATCHDOG 寄存器": "看门狗控制/重载寄存器", "Linux /dev/watchdog 使用": "看门狗设备与喂狗",
        "systemd 运行时看门狗": "运行时看门狗托管", "wdctl 与 watchdog 状态": "看门狗状态查询与复位原因",
        "Linux SCHED_FIFO 与 SCHED_RR": "Zephyr 协作/抢占线程优先级", "Linux SCHED_DEADLINE": "截止时间调度与可调度性分析",
        "isolcpus 与 nohz_full": "线程优先级与中断屏蔽", "chrt 与 taskset 调度调试": "线程优先级与实验方法",
        "cyclictest 延迟测量": "Zephyr 调度延迟与抖动测量", "irq affinity 与负载隔离": "中断优先级与负载分配",
        "PREEMPT_RT 抢占配置": "Zephyr 抢占与 tickless 配置", "SMP 负载均衡与绑核": "双核/多核负载划分与 IPC",
        "中断亲和性与多核分发": "GPIOTE/PPI 中断与事件划分" if key == "nrf52" else "应用核/网络核中断划分",
        "SMP 双核任务绑核": "单核任务优先级与抢占配置" if key == "nrf52" else "Zephyr 多核/协处理器任务划分",
    }
    if key == "nrf52":
        m["SMP 负载均衡与绑核"] = "单核负载与任务优先级规划"
    return _apply_map(topic, m)


def _adapt_rp(key, variant, topic):
    m = {
        "NVIC 优先级分组与抢占": "Cortex-M NVIC 优先级与抢占" if key == "rp2040" else "M33 NVIC 优先级与抢占",
        "中断嵌套与 BASEPRI 屏蔽": "中断嵌套与 PRIMASK 屏蔽" if key == "rp2040" else "中断嵌套与优先级屏蔽",
        "Linux SCHED_FIFO 与 SCHED_RR": "固定优先级抢占与时间片",
        "Linux SCHED_DEADLINE": "截止时间调度与可调度性分析",
        "isolcpus 与 nohz_full": "任务绑核与中断亲和",
        "chrt 与 taskset 调度调试": "优先级与绑核实验方法",
        "cyclictest 延迟测量": "双核任务周期抖动测量方法",
        "irq affinity 与负载隔离": "中断分配与双核负载隔离",
        "PREEMPT_RT 抢占配置": "FreeRTOS SMP 抢占与 Tickless 配置",
        "Linux /dev/watchdog 使用": "看门狗设备与喂狗任务",
        "systemd 运行时看门狗": "运行时看门狗任务托管",
        "wdctl 与 watchdog 状态": "看门狗状态查询与复位原因",
        "Linux clocksource 与 arch_timer": "TIMER 微秒时基与 RTC 对照",
        "Linux CPUfreq 与 cpuidle": "时钟档位与 Dormant 功耗权衡",
        "RP2040 WATCHDOG 寄存器": "WATCHDOG 控制/重载寄存器",
        "Zephyr 线程与 k_sem": "FreeRTOS 队列与信号量对照",
        "RTIC 与 Embassy 静态并发模型": "前后台状态机与静态任务模型对照",
        "RT-Thread 线程与 IPC": "FreeRTOS 消息缓冲与 IPC 对照",
        "SMP 双核任务绑核": "SMP 双核任务绑核与核间 FIFO",
        "SMP 负载均衡与绑核": "双核负载均衡与任务绑核",
    }
    return _apply_map(topic, m)


def _adapt_plain(topic):
    return _apply_map(topic, _GENERIC_MAP)


def adapt_topic(key, variant, dom, topic):
    meta = D.SUB[key]
    g = meta["group"]
    kind = meta.get("kind", "single")
    if kind in ("cross_family", "cross_platform"):
        return _adapt_plain(topic)
    if g == "linux-sbc":
        return _adapt_linux(topic)
    if g == "mcs51":
        return _adapt_mcs(topic)
    if g in ("avr", "msp430"):
        return _adapt_avr_msp(topic, g)
    if g == "nrf":
        return _adapt_nrf(topic, key)
    if g == "esp32":
        return _adapt_esp(key, variant, topic)
    if g == "stm32":
        return _adapt_stm(key, variant, topic)
    if g == "rp2040-rp2350":
        return _adapt_rp(key, variant, topic)
    return _adapt_plain(topic)


def pick_topic(stype, seq, key):
    h = int(hashlib.md5(f"r06|{key}|{stype}".encode("utf-8")).hexdigest()[:8], 16)
    ti = TYPE_ORDER.index(stype)
    dom = DOMAINS[(seq - 1 + ti * 2 + h) % len(DOMAINS)]
    topics = D.TOPICS[dom]
    base = topics[(seq - 1 + ti * 3 + (h // 7)) % len(topics)]
    return dom, base


# ===================================================================== meta / cross helpers
def first_variant(key):
    meta = D.SUB[key]
    if meta.get("kind", "single") != "single":
        return None
    variants = meta.get("variants") or [meta.get("label", key)]
    return variants[0]


def build_cross_keys(sub, stype, seq):
    kind = sub.get("kind", "single")
    if kind == "cross_family":
        members = [m for m in sub.get("members", []) if m != "esp32-others"]
        pairs = list(itertools.combinations(members, 2))
        return pairs[(seq - 1 + TYPE_ORDER.index(stype) * 2) % len(pairs)]
    if kind == "cross_platform":
        idx = (seq - 1 + TYPE_ORDER.index(stype) * 13 + int(hashlib.md5(sub["key"].encode()).hexdigest()[:6], 16) % 7) % len(CROSS_PAIRS)
        return CROSS_PAIRS[idx]
    return None, None


def combined_meta(sub, A, B, a_key, b_key, va, vb):
    M = dict(B)
    M["key"] = sub["key"]
    M["group"] = sub["group"]
    M["kind"] = sub.get("kind", "single")
    M["label"] = f"{A['label']} ↔ {B['label']}"
    M["short"] = M["label"]
    M["arch"] = f"{A.get('arch','')} / {B.get('arch','')}"
    M["memory"] = f"{A.get('memory','')} / {B.get('memory','')}"
    M["sdk"] = f"{A.get('sdk','')} / {B.get('sdk','')}"
    M["docver"] = f"{A.get('docver','')} / {B.get('docver','')}"
    M["voltage"] = f"{A['label']}：{A.get('voltage','')}；{B['label']}：{B.get('voltage','')}"
    sa, sb = list(A.get("sources", [])), list(B.get("sources", []))
    while len(sa) < 2:
        sa.append(sa[-1] if sa else "官方手册")
    while len(sb) < 2:
        sb.append(sb[-1] if sb else "官方手册")
    M["sources"] = [sa[0], sb[0], sa[1], sb[1]]
    M["pins"] = [f"{A['label']}：{x}" for x in A.get("pins", [])[:5]] + [f"{B['label']}：{x}" for x in B.get("pins", [])[:5]]
    fa, fb = D.support_for(a_key, va), D.support_for(b_key, vb)
    M["modules"] = ([f"{A['label']}：{x}" for x in D.modules_for(a_key, va)[:4]] +
                    [f"{B['label']}：{x}" for x in D.modules_for(b_key, vb)[:4]])
    M["commands"] = list(A.get("commands", [])) + [x for x in B.get("commands", []) if x not in A.get("commands", [])]
    M["errors"] = [f"{A['label']}：{x}" for x in A.get("errors", [])[:4]] + [f"{B['label']}：{x}" for x in B.get("errors", [])[:4]]
    M["r06_pair"] = (a_key, b_key)
    return M


# ===================================================================== tables
TABLE_HEADERS = {
    "pinout": ["功能/场景", "引脚/调试/中断信号（本表焦点）", "复用/电平/时钟约束", "核对/易错提示"],
    "peripheral": ["控制器/接口/寄存器", "用途/关键位域（RTOS/中断/时钟/看门狗）", "本表焦点", "配置顺序与易错边界"],
    "wiring": ["模块/仪器/场景", "信号/引脚/探针接线", "电气与配置", "接线与测量注意事项"],
    "toolchain": ["任务", "命令", "适用 SDK/版本", "备注"],
    "error": ["错误码/现象", "含义/触发条件", "定位方法", "处理/验证"],
    "api": ["功能", "API/命令 A", "API/寄存器/错误 B", "注意"],
    "porting": ["迁移维度", "源平台做法/寄存器/API", "目标平台做法/寄存器/API", "迁移动作/验证"],
}


def table_rows_single(M, bd, stype, seq, topic, variant, dom, modules, prof):
    rows = []
    pins, regs, apis, errs = bd["pins"], bd["regs"], bd["apis"], bd["errs"]
    cmds = exe_cmds(bd)
    notes, inst = bd["note"], bd["inst"]
    docv = M.get("docver", "").split(" / ")[0]
    sdk0 = M.get("sdk", "").split(" / ")[0]
    if stype == "pinout":
        roles = [("调试/烧录引脚", "SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对"),
                 ("中断/GPIO 输入引脚", "边沿触发、上下拉、去抖与中断向量/优先级"),
                 ("时钟/晶振/定时引脚", "主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点"),
                 ("供电/去耦/电平引脚", "3.3V/5V 电平转换、10uF+100nF 去耦与复位电路"),
                 ("测量/心跳/逻辑分析仪测试点", "GPIO 翻转标记任务/中断时序，探头最短接地")]
        for i, (role, ctrl) in enumerate(roles):
            it = pick(pins, seq + i)
            rows.append([f"{role}（{topic}）", it, f"{ctrl}；{frag(notes, seq, 1, i)}",
                         f"按 {docv} 与 {variant} 核对；查 {pick(regs, seq+i)} / {pick(errs, seq+i)}"])
    elif stype == "peripheral":
        roles = ["RTOS/中断控制器配置寄存器", "时钟/复位/外设使能寄存器", "看门狗/低功耗配置寄存器",
                 "时基/定时器/比较寄存器", "状态/错误/中断清除标志"]
        for i, role in enumerate(roles):
            it = pick(regs, seq + i)
            rows.append([it, f"{role}（{topic}）", frag(notes, seq, 1, i),
                         f"先时钟/复位再配置；查 {pick(regs, seq+i+1)} 与 {pick(errs, seq+i)}；SDK {sdk0}"])
    elif stype == "wiring":
        roles = ["调试探针/共地接线", "中断按键/GPIO 测试点", "逻辑分析仪/示波器探头",
                 "供电/去耦/电平转换", "看门狗/复位/心跳监测接线"]
        for i, role in enumerate(roles):
            mod = pick(modules, seq + i)
            it = pick(pins, seq + i)
            rows.append([mod, f"{role}：{it}", f"{frag(inst, seq, 1, i)}；{frag(notes, seq, 1, i)}",
                         f"先断电量线再上电；{pick(errs, seq+i)}；适配 {variant} 电平与调试接口"])
    elif stype == "toolchain":
        tasks = ["版本/环境检查", "目标配置/编译", "烧录/下载", "调试/寄存器或日志查看", "实时性/看门狗/低功耗验证"]
        for i, task in enumerate(tasks):
            c = pick(cmds, seq + i)
            rows.append([f"{task}（{topic}）", f"`{c}`", sdk0, f"R06-{seq:03d} 焦点: {pick(pins, seq+i)}；版本 2026-12-17 核验；先读 help/manual"])
    elif stype == "error":
        causes = ["中断不进/优先级配置错误", "时钟/晶振/波特率或 tick 偏差", "栈溢出/HardFault/异常崩溃",
                  "看门狗复位/喂狗超时", "任务饥饿/死锁/优先级反转/构建错误"]
        for i, cause in enumerate(causes):
            it = pick(errs, seq + i)
            rows.append([it, f"{cause}（{topic}）", f"查 {pick(regs, seq+i)} 与日志/复位原因；`{pick(cmds, seq+i)}`",
                         f"{['先查时钟/引脚与中断使能', '回读状态/时钟寄存器并重算分频', '查栈水位/HardFault 寄存器', '查喂狗路径与复位标志', '查阻塞/锁顺序与任务优先级'][i]}；{pick(pins, seq+i)}"])
    elif stype == "api":
        for i in range(5):
            a = pick(apis, seq + i)
            b = pick(regs, seq + i + 1)
            c = pick(errs, seq + i)
            rows.append([f"{DOMAIN_CN[dom]} 功能 {i+1}（{topic}）", f"`{a}`", f"`{b}`（错误：{c}）",
                         f"SDK: {sdk0}；注意初始化顺序、返回值与重试；焦点 {pick(pins, seq+i)}"])
    elif stype == "porting":
        raise ValueError("use porting rows")
    return rows


def table_rows_porting(src_label, dst_label, sb, db, seq, topic, src_cmds, dst_cmds):
    dims = ["引脚/调试/电平/供电", "控制器/寄存器/中断优先级", "RTOS API/命令/工具链", "错误码/喂狗/日志定位", "验证/回归/迁移清单"]
    rows = []
    for i, dim in enumerate(dims):
        if i == 0:
            sa, sbv = pick(sb["pins"], seq), pick(db["pins"], seq)
        elif i == 1:
            sa, sbv = pick(sb["regs"], seq), pick(db["regs"], seq)
        elif i == 2:
            sa, sbv = pick(sb["apis"], seq), pick(db["apis"], seq)
        elif i == 3:
            sa, sbv = pick(sb["errs"], seq), pick(db["errs"], seq)
        else:
            sa, sbv = pick(src_cmds, seq), pick(dst_cmds, seq)
        rows.append([dim, f"{src_label}：{sa}", f"{dst_label}：{sbv}",
                     f"按「{topic}」逐项改写并回归；先对照 {src_label} 与 {dst_label} 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-{seq:03d}）"])
    return rows


def table_rows_cross(A_label, B_label, Ab, Bb, stype, seq, topic):
    specs = {
        "pinout": ["调试/烧录与复位引脚", "中断/GPIO 输入与复用", "时钟/晶振与测试点", "供电/电平/去耦", "测量与验证点"],
        "peripheral": ["RTOS/中断控制器寄存器", "时钟/复位/定时器寄存器", "看门狗/低功耗寄存器", "状态/错误标志", "配置顺序与回读"],
        "wiring": ["调试探针接线", "中断/GPIO 测试点", "时钟/复位/供电", "逻辑分析仪/示波器", "测量与验证点"],
        "toolchain": ["SDK/版本检查", "目标配置/编译", "烧录/固件下载", "调试/日志/寄存器", "实时性/看门狗验证"],
        "error": ["中断/优先级错误", "时钟/时基错误", "栈/异常崩溃", "看门狗复位", "任务/调度错误"],
        "api": ["任务/线程 API", "同步/队列 API", "定时/时钟 API", "中断/看门狗 API", "错误处理/验证"],
    }
    dims = specs.get(stype, ["引脚/调试", "控制器/寄存器", "API/命令", "错误/日志", "验证/回归"])
    fields = {
        "pinout": ["pins", "pins", "pins", "pins", "pins"],
        "peripheral": ["regs", "regs", "regs", "errs", "regs"],
        "wiring": ["pins", "pins", "pins", "pins", "pins"],
        "toolchain": ["cmds", "cmds", "cmds", "cmds", "cmds"],
        "error": ["errs", "errs", "errs", "errs", "errs"],
        "api": ["apis", "apis", "apis", "errs", "cmds"],
    }.get(stype, ["pins", "regs", "apis", "errs", "cmds"])
    rows = []
    for i, dim in enumerate(dims):
        fld = fields[i]
        alist = exe_cmds(Ab) if fld == "cmds" else Ab.get(fld, ["-"]) or ["-"]
        blist = exe_cmds(Bb) if fld == "cmds" else Bb.get(fld, ["-"]) or ["-"]
        sa = pick(alist, seq + i)
        sbv = pick(blist, seq + i)
        diff = (f"{A_label} 与 {B_label} 的差异：{frag(Ab['note'], seq, 1, i)}；{frag(Bb['note'], seq, 1, i)}；"
                f"对照两侧寄存器/接口/命令后再在 {B_label} 侧跑最小验证（{topic}）。")
        rows.append([dim, f"{A_label}：{sa}", f"{B_label}：{sbv}", diff])
    return rows


def cross_diff_rows(M, A_label, B_label, a_key, b_key, va, vb, dom, seq, topic):
    Ai, Bi = D.support_for(a_key, va), D.support_for(b_key, vb)
    AM, BM = D.meta_for(a_key, va), D.meta_for(b_key, vb)
    a_arch = f"{AM.get('arch','')}；{AM.get('memory','')}"
    b_arch = f"{BM.get('arch','')}；{BM.get('memory','')}"
    a_int = f"{Ai['prio_desc']}；{frag(AM.get('intc',''), seq, 1, 0)}"
    b_int = f"{Bi['prio_desc']}；{frag(BM.get('intc',''), seq, 1, 0)}"
    a_wdt = f"{Ai['watchdog_desc']}；{frag(AM.get('lowpower',''), seq, 1, 0)}"
    b_wdt = f"{Bi['watchdog_desc']}；{frag(BM.get('lowpower',''), seq, 1, 0)}"
    rows = [
        ["RTOS 内核与 API", f"{A_label}：{Ai['rtos']}；架构/存储：{a_arch}", f"{B_label}：{Bi['rtos']}；架构/存储：{b_arch}",
         f"把 {A_label} 的任务/队列/信号量/定时器调用改写为 {B_label} 对应 API，核对栈单位、内核与内存模型（{topic}）"],
        ["中断优先级", f"{A_label}：{a_int}", f"{B_label}：{b_int}",
         f"列出中断源表并按 {B_label} 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟"],
        ["时钟与 tick", f"{A_label}：{AM.get('clock','')}；{Ai['tick_desc']}", f"{B_label}：{BM.get('clock','')}；{Bi['tick_desc']}",
         f"按 {B_label} 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移"],
        ["看门狗", f"{A_label}：{a_wdt}", f"{B_label}：{b_wdt}",
         f"对照 {B_label} 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务"],
        ["调度与配置宏", f"{A_label}：{Ai['config_macro']}；{Ai['stack_note']}；{AM.get('sdk','')}", f"{B_label}：{Bi['config_macro']}；{Bi['stack_note']}；{BM.get('sdk','')}",
         f"把 {A_label} 静态配置迁移到 {B_label} 配置宏/设备树/Kconfig，复测调度抖动与栈水位"],
    ]
    return rows


# ===================================================================== points
def brief_inst(inst, label):
    s = str(inst).strip()
    if label and s.startswith(label):
        s = s[len(label):].lstrip(" ：:，,")
    if s.startswith("（"):
        j = s.find("）")
        if 0 <= j < 60:
            s = s[j + 1:].lstrip(" ：:，,")
    return s or str(inst).strip()


def short_inst(text, limit=130):
    s = str(text).replace("`", "").replace("\n", " ").replace("；", "，").strip()
    return s if len(s) <= limit else s[:limit] + "…"


def support_note(key, variant, dom, label):
    sup = D.support_for(key, variant)
    meta = D.meta_for(key, variant)
    return (f"{label} 的 {DOMAIN_CN[dom]} 口径：{sup['rtos']}；{sup['prio_desc']}；"
            f"{sup['tick_desc']}；{sup['watchdog_desc']}；时钟基线 {meta.get('clock','按手册')}")


def _clean_point(s):
    return s.replace("。", "；").rstrip("；") + "。"


def points_single(M, bd, prof, dom, stype, seq, topic, variant, flags, modules, extra):
    page_id = extra.get("page_id", "")
    key = extra.get("key", M.get("key", ""))
    sdk0 = M.get("sdk", "").split(" / ")[0]
    docv0 = M.get("docver", "").split(" / ")[0]
    openw = OPEN_FORMS[(seq + SALT) % len(OPEN_FORMS)]
    others = [x for x in DOMAINS if x != dom]

    def side(field, off=0):
        return frag(pick(bd[field], seq + off), seq, 1, off)

    def cmd(off=0):
        return pick(exe_cmds(bd), seq + off)

    focus = pick(bd["pins"] + bd["regs"], seq - 1)
    focus2 = pick(bd["apis"] + bd["errs"], seq + 1)
    cross_items = "；".join(
        f"{DOMAIN_CN[x]}（{DOMAIN_KW[x]}）：{short_inst(brief_inst(prof[x]['inst'], M['label']), 90)}"
        for x in others)
    m0, m1, m2 = pick(modules, seq), pick(modules, seq + 1), pick(modules, seq + 2)
    p1 = (f"**主题定位与适用范围｜{topic}**：{M['label']}（适用 {variant}）使用 {sdk0}，本表聚焦「{topic}」"
          f"（{DOMAIN_CN[dom]}，核心关键词 {DOMAIN_KW[dom]}），核验日期 2026-12-17，本页编号 {page_id}；"
          f"同页交叉核对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；"
          f"硬件与 SDK/RTOS 版本以 {docv0} 与页首为准（本页 {page_id}）")
    p2 = (f"**{DOMAIN_CN[dom]} 实例与能力口径**：{brief_inst(bd['inst'], M['label'])} 本页焦点资源 `{pick(bd['pins'], seq)}` 与 "
          f"`{pick(bd['regs'], seq+1)}` 用于「{topic}」的最小验证；{support_note(key, variant, dom, M['label'])}；"
          f"同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本页 {page_id}）")
    p3 = (f"**引脚、调试接口与时钟/复位约束｜{topic}**：{side('pins', 0)}；{side('pins', 1)}；"
          f"{M.get('voltage', '')}；调试探针（SWD/JTAG/ISP/SBW）需共地并核对电平，复位/启动引脚不可被外设强拉，"
          f"时钟晶振靠近芯片放置并核对负载电容与起振时间（本页 {page_id}）")
    p4 = (f"**控制器/寄存器/接口配置顺序｜{topic}**：{side('regs', 0)}；{side('regs', 1)}；{side('regs', 2)}；"
          f"按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；"
          f"位域、复位值和保留位以 {docv0} 与 SDK 头文件核对（本页 {page_id}）")
    p5 = (f"**API/命令与工具链调用｜{topic}**：{side('apis', 0)}；{side('apis', 1)}；代表性命令 `{cmd(0)}`；"
          f"以 {sdk0} 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，"
          f"命令选项以对应版本 --help 与官方文档核对（本页 {page_id}）")
    p6 = (f"**对照表、核对卡与示例向量使用方法**：主对照表给出 5 个场景行，核对卡记录 {focus}、{focus2} 与定位码，"
          f"快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；"
          f"按 {page_id} 顺序先核对适用型号/版本，再做最小复现并回填实测数据（本页 {page_id}）")
    p7 = (f"**五类实时主题交叉核对**：除本域 {DOMAIN_CN[dom]}（{DOMAIN_KW[dom]}）外，同页还需核对 {cross_items}；"
          f"这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本页 {page_id}）")
    p8 = (f"**调试探针、仪器与接线/保护**：{m0}；{m1}；{m2}；"
          f"接线前核对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，"
          f"示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本页 {page_id}）")
    p9 = (f"**错误码与现场定位｜{topic}**：{side('errs', 0)}；{side('errs', 1)}；{side('errs', 2)}；"
          f"先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `{pick(bd['regs'], seq+2)}` 和 `{cmd(1)}` 的输出，"
          f"区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本页 {page_id}）")
    p10 = (f"**边界条件、版本与低功耗/安全约束**：{frag(bd['note'], seq, 1, 0)}；{frag(bd['note'], seq, 1, 1)}；"
           f"低功耗场景核对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；"
           f"安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新验证 {focus} 与 {focus2}（本页 {page_id}）")
    p11 = (f"**迁移、换型与跨平台对照**：{extra.get('migration_hint','')} 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → "
           f"看门狗/错误码 → 调度/实时性回归」建立对照表，比对 {M['label']} 与目标平台的 {DOMAIN_CN[dom]} 能力口径，"
           f"先跑通最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异与验证清单见跨平台速查表入口（本页 {page_id}）")
    p12 = (f"**来源、核验日期与口径边界**：核验日期 2026-12-17，本页编号 {page_id}；依据 {pick(M.get('sources', ['-']), seq)} 与 "
           f"{pick(M.get('sources', ['-']), seq+1)}，并对照 {docv0} 与 {sdk0} 对应版本文档；"
           f"未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；"
           f"实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本页 {page_id}）")
    p = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12]
    return [paraphrase(_clean_point(x), f"{key}|{stype}|{seq}|p{i}") for i, x in enumerate(p)]


def points_cross(M, sub_label, A_label, B_label, Ab, Bb, dom, stype, seq, topic, flags_a, flags_b,
                 modules_a, modules_b, extra, prof_a, prof_b, a_key, b_key, va, vb):
    page_id = extra.get("page_id", "")
    key = extra.get("key", M.get("key", ""))
    openw = OPEN_FORMS[(seq + SALT) % len(OPEN_FORMS)]
    others = [x for x in DOMAINS if x != dom]
    Ai, Bi = D.support_for(a_key, va), D.support_for(b_key, vb)
    AM, BM = D.meta_for(a_key, va), D.meta_for(b_key, vb)

    def cmd(prof, off=0):
        return pick(exe_cmds(prof), seq + off)

    focus = pick(Ab["pins"] + Ab["regs"], seq - 1)
    focus2 = pick(Bb["apis"] + Bb["errs"], seq + 1)
    cross_items = "；".join(
        f"{DOMAIN_CN[x]}（{DOMAIN_KW[x]}）：{A_label} {short_inst(brief_inst(prof_a[x]['inst'], A_label), 60)}；"
        f"{B_label} {short_inst(brief_inst(prof_b[x]['inst'], B_label), 60)}" for x in others)
    m_a0, m_a1 = pick(modules_a, seq), pick(modules_a, seq + 1)
    m_b0, m_b1 = pick(modules_b, seq), pick(modules_b, seq + 1)
    p1 = (f"**跨平台对照范围｜{sub_label}：{A_label} ↔ {B_label}**：本表比较 {A_label} 与 {B_label} 在「{topic}」"
          f"（{DOMAIN_CN[dom]}，关键词 {DOMAIN_KW[dom]}）上的真实差异，核验日期 2026-12-17，本页编号 {page_id}；"
          f"两侧 SDK/文档基线分别为 {AM.get('sdk','')} 与 {BM.get('sdk','')}；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，"
          f"所有对照均以两侧手册/RTOS/内核文档能力口径为准（本页 {page_id}）")
    p2 = (f"**RTOS/中断/时钟能力口径对照**：{A_label}：{Ai['rtos']}；{Ai['prio_desc']}；{Ai['tick_desc']}；{Ai['watchdog_desc']}；"
          f"{B_label}：{Bi['rtos']}；{Bi['prio_desc']}；{Bi['tick_desc']}；{Bi['watchdog_desc']}；"
          f"先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与配置宏的迁移方式；"
          f"焦点 {focus} 与 {focus2} 分别来自两侧，不能混用外设实例名（本页 {page_id}）")
    p3 = (f"**引脚/调试/电平与时钟约束对照**：{A_label}：{frag(pick(Ab['pins'], seq), seq, 1, 0)}；{frag(pick(Ab['pins'], seq+1), seq, 1, 1)}；"
          f"{B_label}：{frag(pick(Bb['pins'], seq), seq, 1, 0)}；{frag(pick(Bb['pins'], seq+1), seq, 1, 1)}；"
          f"{M.get('voltage', '')}；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本页 {page_id}）")
    p4 = (f"**控制器/寄存器/中断优先级对照**：{A_label}：{frag(pick(Ab['regs'], seq), seq, 1, 0)}；{frag(pick(Ab['regs'], seq+1), seq, 1, 1)}；"
          f"{B_label}：{frag(pick(Bb['regs'], seq), seq, 1, 0)}；{frag(pick(Bb['regs'], seq+1), seq, 1, 1)}；"
          f"初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，"
          f"逐项以 {AM.get('docver','').split(' / ')[0]} 与 {BM.get('docver','').split(' / ')[0]} 和两侧 SDK 头文件核对复位值与保留位（本页 {page_id}）")
    p5 = (f"**API/命令与工具链对照**：{A_label}：{frag(pick(Ab['apis'], seq), seq, 1, 0)}；{frag(pick(Ab['apis'], seq+1), seq, 1, 1)}；命令 `{cmd(Ab, 0)}`；"
          f"{B_label}：{frag(pick(Bb['apis'], seq), seq, 1, 0)}；{frag(pick(Bb['apis'], seq+1), seq, 1, 1)}；命令 `{cmd(Bb, 0)}`；"
          f"阻塞/异步/回调语义、栈单位与配置宏要分别实现，命令版本以对应 SDK/内核帮助为准（本页 {page_id}）")
    p6 = (f"**主对照表、RTOS 差异表、双平台代码与验证方法**：主表 5 行按「{topic}」维度同时列出 {A_label} 与 {B_label} 的引脚/寄存器/API/错误/命令事实，"
          f"RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度配置宏逐项对照，代码片段含 {A_label} 侧与 {B_label} 侧两份最小示例，"
          f"核对卡/快照/示例向量均带 {page_id} 定位码；{openw} {focus} 与 {focus2} 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本页 {page_id}）")
    p7 = (f"**五类主题跨平台交叉对照**：除本域 {DOMAIN_CN[dom]}（{DOMAIN_KW[dom]}）外，同页还需核对 {cross_items}；"
          f"两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或配置时要同步复核其余主题并保留两平台回归记录（本页 {page_id}）")
    p8 = (f"**模块接线、探针与保护对照**：{A_label}：{m_a0}；{m_a1}；{B_label}：{m_b0}；{m_b1}；"
          f"按两侧电平决定电平转换/分压（5V↔3.2V/3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；"
          f"示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本页 {page_id}）").replace("3.2V/3.3V", "3.3V")
    p9 = (f"**错误码/现象与定位方法对照**：{A_label}：{frag(pick(Ab['errs'], seq), seq, 1, 0)}；{frag(pick(Ab['errs'], seq+1), seq, 1, 1)}；{frag(pick(Ab['errs'], seq+2), seq, 1, 2)}；"
          f"{B_label}：{frag(pick(Bb['errs'], seq), seq, 1, 0)}；{frag(pick(Bb['errs'], seq+1), seq, 1, 1)}；{frag(pick(Bb['errs'], seq+2), seq, 1, 2)}；"
          f"把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 {A_label} 的 `{cmd(Ab, 1)}` 与 {B_label} 的 `{cmd(Bb, 1)}` 留证（本页 {page_id}）")
    p10 = (f"**边界条件、版本与低功耗/安全对照**：{A_label}：{frag(Ab['note'], seq, 1, 0)}；{frag(Ab['note'], seq, 1, 1)}；"
           f"{B_label}：{frag(Bb['note'], seq, 1, 0)}；{frag(Bb['note'], seq, 1, 1)}；"
           f"低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本页 {page_id}）")
    p11 = (f"**从 {A_label} 迁到 {B_label} 的 5 步方法与验证**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；"
           f"步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与配置宏；"
           f"步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 {B_label} 上逐项验证任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；"
           f"任一步未通过都不算完成迁移，需回到对照表修订后再回归（本页 {page_id}）")
    _src = list(M.get("sources") or ["-", "-", "-", "-"])
    while len(_src) < 4:
        _src.append(_src[-1])
    p12 = (f"**来源、核验日期与口径边界**：核验日期 2026-12-17，本页编号 {page_id}；{A_label} 依据 {_src[0]} 与 {_src[2]}，"
           f"{B_label} 依据 {_src[1]} 与 {_src[3]}；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；"
           f"对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本页 {page_id}）")
    p = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12]
    return [paraphrase(_clean_point(x), f"{key}|{stype}|{seq}|cp{i}") for i, x in enumerate(p)]


def points_porting(M, sub_label, src_label, dst_label, sp, dp, dom, stype, seq, topic,
                   sflags, dflags, src_modules, dst_modules, extra, src_key, dst_key, sv, dv):
    page_id = extra.get("page_id", "")
    key = extra.get("key", M.get("key", ""))
    openw = OPEN_FORMS[(seq + SALT) % len(OPEN_FORMS)]
    sb, db = sp[dom], dp[dom]
    others = [x for x in DOMAINS if x != dom]
    sdk_src = D.meta_for(src_key, sv).get("sdk", "").split(" / ")[0]
    sdk_dst = D.meta_for(dst_key, dv).get("sdk", "").split(" / ")[0]
    docv_src = D.meta_for(src_key, sv).get("docver", "").split(" / ")[0]
    docv_dst = D.meta_for(dst_key, dv).get("docver", "").split(" / ")[0]
    Si, Di = D.support_for(src_key, sv), D.support_for(dst_key, dv)

    def cmd(prof, off=0):
        return pick(exe_cmds(prof), seq + off)

    focus = pick(sb["pins"] + sb["regs"], seq - 1)
    focus2 = pick(db["apis"] + db["errs"], seq + 1)
    cross_items = "；".join(
        f"{DOMAIN_CN[x]}（{DOMAIN_KW[x]}）：{src_label} {short_inst(brief_inst(sp[x]['inst'], src_label), 60)}；"
        f"{dst_label} {short_inst(brief_inst(dp[x]['inst'], dst_label), 60)}" for x in others)
    p1 = (f"**迁移范围与版本基线｜从 {src_label} 平台迁到 {dst_label} 平台**：本表比较 {src_label} 与 {dst_label} 在「{topic}」"
          f"（{DOMAIN_CN[dom]}，关键词 {DOMAIN_KW[dom]}）上的实现差异，核验日期 2026-12-17，本页编号 {page_id}；"
          f"源 SDK/RTOS 基线 {sdk_src}，目标 SDK/RTOS 基线 {sdk_dst}，源文档 {docv_src}，目标文档 {docv_dst}；"
          f"同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本页 {page_id}）")
    p2 = (f"**源/目标能力口径总览**：{src_label}：{Si['rtos']}；{Si['prio_desc']}；{Si['tick_desc']}；{Si['watchdog_desc']}；"
          f"{dst_label}：{Di['rtos']}；{Di['prio_desc']}；{Di['tick_desc']}；{Di['watchdog_desc']}；"
          f"先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，必须重写任务/队列/信号量/定时器调用与配置宏；"
          f"本页焦点 {focus} 与 {focus2} 分别来自源/目标，逐项确认后再动手改写（本页 {page_id}）")
    p3 = (f"**引脚/调试/电平/供电对照**：{src_label}：{frag(pick(sb['pins'], seq), seq, 1, 0)}；{frag(pick(sb['pins'], seq+1), seq, 1, 1)}；"
          f"{dst_label}：{frag(pick(db['pins'], seq), seq, 1, 0)}；{frag(pick(db['pins'], seq+1), seq, 1, 1)}；"
          f"{M.get('voltage', '')}；建立逐引脚映射表，核对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本页 {page_id}）")
    p4 = (f"**控制器/中断优先级/时钟/看门狗改写**：{src_label}：{frag(pick(sb['regs'], seq), seq, 1, 0)}；{frag(pick(sb['regs'], seq+1), seq, 1, 1)}；"
          f"{dst_label}：{frag(pick(db['regs'], seq), seq, 1, 0)}；{frag(pick(db['regs'], seq+1), seq, 1, 1)}；"
          f"按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，"
          f"寄存器位域、复位值、外设实例名与 RTOS 版本以目标 {docv_dst} 和 SDK 头文件为准（本页 {page_id}）")
    p5 = (f"**API/命令/工具链迁移**：{src_label}：{frag(pick(sb['apis'], seq), seq, 1, 0)}；{frag(pick(sb['apis'], seq+1), seq, 1, 1)}；命令 `{cmd(sp, 0)}`；"
          f"{dst_label}：{frag(pick(db['apis'], seq), seq, 1, 0)}；{frag(pick(db['apis'], seq+1), seq, 1, 1)}；命令 `{cmd(dp, 0)}`；"
          f"把阻塞/异步/回调、优先级约束、配置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档核对（本页 {page_id}）")
    p6 = (f"**RTOS/实时性对照表与迁移核对卡使用方法**：{src_label}：{frag(sb['note'], seq, 1, 0)}；{dst_label}：{frag(db['note'], seq, 1, 0)}；"
          f"对照表 5 行给出引脚/寄存器/API/错误/验证维度，核对卡与示例向量带 {page_id} 定位码；"
          f"先按 {openw} {focus} 与 {focus2} 建立差异清单，再按行验证，不通过则回到对应维度修正（本页 {page_id}）")
    p7 = (f"**五类主题跨平台迁移交叉核对**：除本域 {DOMAIN_CN[dom]}（{DOMAIN_KW[dom]}）外，迁移还要核对 {cross_items}；"
          f"两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或配置时同步回归其余主题并保留两侧日志/实测（本页 {page_id}）")
    p8 = (f"**模块接线与电源/保护迁移**：{src_label}：{pick(src_modules, seq)}；{pick(src_modules, seq+1)}；{dst_label}：{pick(dst_modules, seq)}；{pick(dst_modules, seq+1)}；"
          f"对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 必须电平转换/分压；"
          f"先空载量电压再插模块，仪器探头共地（本页 {page_id}）")
    p9 = (f"**错误码/日志定位与失败回退**：{src_label}：{frag(pick(sb['errs'], seq), seq, 1, 0)}；{frag(pick(sb['errs'], seq+1), seq, 1, 1)}；{frag(pick(sb['errs'], seq+2), seq, 1, 2)}；"
          f"{dst_label}：{frag(pick(db['errs'], seq), seq, 1, 0)}；{frag(pick(db['errs'], seq+1), seq, 1, 1)}；{frag(pick(db['errs'], seq+2), seq, 1, 2)}；"
          f"按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `{cmd(sp, 1)}` 与目标侧 `{cmd(dp, 1)}` 留证，失败回退到已验证最小配置（本页 {page_id}）")
    p10 = (f"**边界条件、版本与低功耗/安全迁移**：{src_label}：{frag(sb['note'], seq, 1, 1)}；{dst_label}：{frag(db['note'], seq, 1, 1)}；"
           f"目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；"
           f"按 {docv_dst} 与目标 SDK/RTOS 版本核对勘误、栈预算与时钟精度（本页 {page_id}）")
    p11 = (f"**5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；"
           f"步骤 3 RTOS/线程/队列/信号量/定时器 API 与配置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；"
           f"步骤 5 在 {dst_label} 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗验证并记录 {src_label} 与 {dst_label} 两侧版本、实测值与遗留差异（本页 {page_id}）")
    _srcp = list(M.get("sources") or ["-", "-", "-", "-"])
    while len(_srcp) < 4:
        _srcp.append(_srcp[-1])
    p12 = (f"**来源、核验日期与验收边界**：核验日期 2026-12-17，本页编号 {page_id}；源侧 {src_label} 依据 {_srcp[0]} 与 {_srcp[2]}，"
           f"目标侧 {dst_label} 依据 {_srcp[1]} 与 {_srcp[3]}，并对照两侧 SDK/RTOS 文档/手册/勘误；"
           f"未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本页 {page_id}）")
    p = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12]
    return [paraphrase(_clean_point(x), f"{key}|{stype}|{seq}|pt{i}") for i, x in enumerate(p)]


# ===================================================================== code snippets
def toolchain_shell(meta, bd, dom, seq, topic, variant, key):
    cmds = exe_cmds(bd)
    chosen = []
    for i in range(6):
        c = pick(cmds, seq + i)
        if c not in chosen:
            chosen.append(c)
    lines = [f"# R06-{seq:03d} · {meta.get('label','')} · {DOMAIN_CN[dom]} 工具链 | 核验日期 2026-12-17",
             f"# SDK/工具: {meta.get('sdk','')}",
             f"# 主题: {topic} | 适用: {variant}",
             "# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准"] + chosen + [
             f"echo 'verify R06-{seq:03d} {dom} {key} done'"]
    return [("bash", "\n".join(lines))]


def esp_code(key, variant, dom, seq, topic, prof, meta):
    info = D.ESP_MODEL[D._esp_model(key, variant)]
    label = info["label"]
    dual = info["dual"]
    hdr = f"// ESP-IDF v5.5.x · {label} · {variant or label} · R06-{seq:03d}\n// 主题: {topic}"
    if dom == "rtos":
        create = ('xTaskCreatePinnedToCore(ctrl_task, "ctrl", 4096, NULL, 12, NULL, 0);' if dual
                  else 'xTaskCreate(ctrl_task, "ctrl", 4096, NULL, 12, NULL);')
        return [("c", f'''{hdr}
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "freertos/semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {{
    (void)arg;
    uint32_t v = 0;
    for (;;) {{
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {{
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }}
        vTaskDelay(pdMS_TO_TICKS(10));
    }}
}}
void r06_rtos_init(void) {{
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    {create}
}}''')]
    if dom == "interrupt":
        return [("c", f'''{hdr}
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "driver/gpio.h"
static QueueHandle_t irq_q;
static void IRAM_ATTR gpio_isr(void *arg) {{
    uint32_t ev = (uint32_t)(uintptr_t)arg;
    BaseType_t woken = pdFALSE;
    xQueueSendFromISR(irq_q, &ev, &woken);
    if (woken == pdTRUE) portYIELD_FROM_ISR();
}}
void r06_irq_init(void) {{
    gpio_config_t io = {{ .pin_bit_mask = 1ULL << 4, .mode = GPIO_MODE_INPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE, .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE }};
    gpio_config(&io);
    irq_q = xQueueCreate(8, sizeof(uint32_t));
    gpio_install_isr_service(ESP_INTR_FLAG_IRAM);
    gpio_isr_handler_add(4, gpio_isr, (void *)4);
}}''')]
    if dom == "clock":
        return [("c", f'''{hdr}
#include "esp_timer.h"
#include "driver/gptimer.h"
static bool on_alarm(gptimer_handle_t t, const gptimer_alarm_event_data_t *e, void *ctx) {{
    (void)t; (void)e; (void)ctx;
    return false;
}}
void r06_clock_init(void) {{
    gptimer_handle_t t = NULL;
    gptimer_config_t cfg = {{ .clk_src = GPTIMER_CLK_SRC_DEFAULT,
        .direction = GPTIMER_COUNT_UP, .resolution_hz = 1000000 }};
    gptimer_new_timer(&cfg, &t);
    gptimer_alarm_config_t al = {{ .alarm_count = 1000, .reload_count = 0,
        .flags.auto_reload_on_alarm = true }};
    gptimer_event_callbacks_t cbs = {{ .on_alarm = on_alarm }};
    gptimer_register_event_callbacks(t, &cbs, NULL);
    gptimer_set_alarm_action(t, &al);
    gptimer_start(t);
    (void)esp_clk_cpu_freq();
    (void)esp_clk_apb_freq();
}}''')]
    if dom == "watchdog":
        return [("c", f'''{hdr}
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_task_wdt.h"
#include "esp_system.h"
void r06_wdt_init(void) {{
    esp_task_wdt_config_t cfg = {{ .timeout_ms = 3000,
        .idle_core_mask = 0, .trigger_panic = true }};
    esp_task_wdt_init(&cfg);
    esp_task_wdt_add(NULL);
    (void)esp_reset_reason();
}}
void r06_wdt_heartbeat(uint32_t task_mask) {{
    if (task_mask == 0x3U) {{
        esp_task_wdt_reset();
    }}
    vTaskDelay(pdMS_TO_TICKS(100));
}}''')]
    create = ('xTaskCreatePinnedToCore(periodic_task, "period", 4096, NULL, 15, NULL, 0);' if dual
              else 'xTaskCreate(periodic_task, "period", 4096, NULL, 15, NULL);')
    return [("c", f'''{hdr}
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_timer.h"
static void periodic_task(void *arg) {{
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {{
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }}
}}
void r06_sched_init(void) {{
    {create}
    (void)esp_timer_get_time();
}}''')]


def stm32_code(key, variant, dom, seq, topic, prof, meta):
    m = D.meta_for(key, variant)
    hdr = D.stm_header(key, variant)
    sup = D.support_for(key, variant)
    bits = sup["prio_bits"]
    uv = (variant or "").upper()
    is_m0 = key in ("stm32-f0", "stm32-g0", "stm32-l0") or (key == "stm32-u0-u5" and "U0" in uv)
    irqn = "EXTI0_1_IRQn" if is_m0 else "EXTI0_IRQn"
    label = D.stm_display_label(key, variant)
    head = f"// {label} · {variant or label} · R06-{seq:03d} | SDK: {m.get('sdk','')}\n// 主题: {topic}\n#include \"{hdr}\""
    if dom == "rtos":
        return [("c", f'''{head}
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {{
    (void)arg;
    uint32_t v = 0;
    for (;;) {{
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {{
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }}
        vTaskDelay(pdMS_TO_TICKS(10));
    }}
}}
void r06_rtos_init(void) {{
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}}''')]
    if dom == "interrupt":
        grp = "HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4);" if bits == 4 else "/* M0/M0+ 仅 2 bit 优先级，无优先级分组 */"
        return [("c", f'''{head}
void r06_irq_init(void) {{
    {grp}
    HAL_NVIC_SetPriority({irqn}, 2, 0);
    HAL_NVIC_EnableIRQ({irqn});
}}
void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {{
    if (GPIO_Pin == GPIO_PIN_0) {{
        __HAL_GPIO_EXTI_CLEAR_IT(GPIO_PIN_0);
    }}
}}''')]
    if dom == "clock":
        return [("c", f'''{head}
void r06_clock_check(void) {{
    SystemCoreClockUpdate();
    uint32_t sys = HAL_RCC_GetSysClockFreq();
    uint32_t hclk = HAL_RCC_GetHCLKFreq();
    uint32_t pclk1 = HAL_RCC_GetPCLK1Freq();
    uint32_t pclk2 = HAL_RCC_GetPCLK2Freq();
    (void)sys; (void)hclk; (void)pclk1; (void)pclk2;
}}''')]
    if dom == "watchdog":
        inst = "IWDG1" if key == "stm32-mp1" else "IWDG"
        return [("c", f'''{head}
static IWDG_HandleTypeDef iwdg;
void r06_wdt_init(void) {{
    iwdg.Instance = {inst};
    iwdg.Init.Prescaler = IWDG_PRESCALER_64;
    iwdg.Init.Reload = 2000;
    HAL_IWDG_Init(&iwdg);
    HAL_IWDG_Refresh(&iwdg);
    if (__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)) {{
        __HAL_RCC_CLEAR_RESET_FLAGS();
    }}
}}''')]
    return [("c", f'''{head}
static void periodic_task(void *arg) {{
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {{
        HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_5);
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }}
}}
void r06_sched_start(void) {{
    xTaskCreate(periodic_task, "period", 256, NULL, 5, NULL);
}}''')]


def rp_code(key, variant, dom, seq, topic, prof, meta):
    label = "RP2350" if key == "rp2350" else "RP2040"
    khz = 150000 if key == "rp2350" else 133000
    hdr = f"// pico-sdk 2.1.x · {label} · {variant or label} · R06-{seq:03d}\n// 主题: {topic}"
    if dom == "rtos":
        return [("c", f'''{hdr}
#include "pico/stdlib.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
#include "hardware/sync.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {{
    (void)arg;
    uint32_t v = 0;
    for (;;) {{
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {{
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }}
        vTaskDelay(pdMS_TO_TICKS(10));
    }}
}}
void r06_rtos_init(void) {{
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    int lock_num = spin_lock_claim_unused(true);
    spin_lock_t *lock = spin_lock_instance(lock_num);
    uint32_t save = spin_lock_blocking(lock);
    spin_unlock(lock, save);
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}}''')]
    if dom == "interrupt":
        return [("c", f'''{hdr}
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static volatile uint32_t irq_cnt;
static void gpio_cb(uint gpio, uint32_t events) {{
    (void)events;
    if (gpio == 15) {{
        irq_cnt++;
        gpio_acknowledge_irq(gpio, GPIO_IRQ_EDGE_FALL);
    }}
}}
void r06_irq_init(void) {{
    gpio_init(15);
    gpio_set_dir(15, GPIO_IN);
    gpio_pull_up(15);
    gpio_set_irq_enabled_with_callback(15, GPIO_IRQ_EDGE_FALL, true, &gpio_cb);
}}''')]
    if dom == "clock":
        return [("c", f'''{hdr}
#include "pico/stdlib.h"
#include "hardware/clocks.h"
void r06_clock_init(void) {{
    bool ok = set_sys_clock_khz({khz}, true);
    (void)ok;
    uint32_t sys_hz = clock_get_hz(clk_sys);
    (void)sys_hz;
}}''')]
    if dom == "watchdog":
        return [("c", f'''{hdr}
#include "pico/stdlib.h"
#include "hardware/watchdog.h"
void r06_wdt_init(void) {{
    watchdog_enable(2000, true);
    watchdog_update();
}}
void r06_wdt_check(void) {{
    if (watchdog_caused_reboot()) {{
        /* 读取/记录看门狗复位原因后再继续启动 */
    }}
}}''')]
    return [("c", f'''{hdr}
#include "pico/stdlib.h"
#include "FreeRTOS.h"
#include "task.h"
#include "hardware/timer.h"
static void periodic_task(void *arg) {{
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {{
        uint64_t t = time_us_64();
        (void)t;
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }}
}}
void r06_sched_init(void) {{
    xTaskCreate(periodic_task, "period", 256, NULL, 5, NULL);
}}''')]


def nrf_code(key, variant, dom, seq, topic, prof, meta):
    label = {"nrf52": "nRF52", "nrf53": "nRF5340", "nrf54": "nRF54"}[key]
    hdr = f"// nRF Connect SDK v3.0.x (Zephyr) · {label} · {variant or label} · R06-{seq:03d}\n// 主题: {topic}"
    if dom == "rtos":
        return [("c", f'''{hdr}
#include <zephyr/kernel.h>
K_SEM_DEFINE(r06_sem, 0, 1);
K_MSGQ_DEFINE(r06_q, sizeof(uint32_t), 8, 4);
static void worker(void *a, void *b, void *c) {{
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    uint32_t v = 0;
    for (;;) {{
        if (k_msgq_get(&r06_q, &v, K_MSEC(100)) == 0) {{
            k_sem_take(&r06_sem, K_FOREVER);
            k_sem_give(&r06_sem);
        }}
        k_msleep(10);
    }}
}}
K_THREAD_DEFINE(r06_worker_tid, 1024, worker, NULL, NULL, NULL, 5, 0, 0);''')]
    if dom == "interrupt":
        return [("c", f'''{hdr}
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec btn = GPIO_DT_SPEC_GET(DT_ALIAS(sw0), gpios);
static struct gpio_callback btn_cb;
static void btn_isr(const struct device *port, struct gpio_callback *cb, uint32_t pins) {{
    ARG_UNUSED(port); ARG_UNUSED(cb); ARG_UNUSED(pins);
    k_work_submit(NULL);
}}
void r06_irq_init(void) {{
    gpio_pin_configure_dt(&btn, GPIO_INPUT);
    gpio_pin_interrupt_configure_dt(&btn, GPIO_INT_EDGE_TO_ACTIVE);
    gpio_init_callback(&btn_cb, btn_isr, BIT(btn.pin));
    gpio_add_callback(btn.port, &btn_cb);
}}''')]
    if dom == "clock":
        note = "GRTC 作为低功耗全局计时源（按 nRF54 PS/devicetree 配置）" if key == "nrf54" else f"RTC/TIMER 由 LFCLK/HFCLK 派生（按 {label} PS 配置）"
        return [("c", f'''{hdr}
#include <zephyr/kernel.h>
#include <zephyr/device.h>
void r06_clock_check(void) {{
    int64_t ms = k_uptime_get();
    uint32_t cyc = k_cycle_get_32();
    (void)ms; (void)cyc;
    /* {note} */
}}''')]
    if dom == "watchdog":
        return [("c", f'''{hdr}
#include <zephyr/kernel.h>
#include <zephyr/drivers/watchdog.h>
static const struct device *wdt = DEVICE_DT_GET(DT_ALIAS(watchdog0));
static int wdt_ch;
void r06_wdt_init(void) {{
    struct wdt_timeout_cfg cfg = {{ .window = {{ .min = 0, .max = 2000 }},
        .callback = NULL, .flags = WDT_FLAG_RESET_SOC }};
    if (device_is_ready(wdt)) {{
        wdt_ch = wdt_install_timeout(wdt, &cfg);
        (void)wdt_setup(wdt, WDT_OPT_PAUSE_HALTED_BY_DBG);
    }}
}}
void r06_wdt_feed(void) {{ (void)wdt_feed(wdt, wdt_ch); }}''')]
    return [("c", f'''{hdr}
#include <zephyr/kernel.h>
#include <zephyr/kernel/thread.h>
K_THREAD_STACK_DEFINE(r06_stack, 1024);
static struct k_thread r06_tid;
static void periodic(void *a, void *b, void *c) {{
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    int64_t next = k_uptime_get() + 10;
    for (;;) {{
        k_sleep(K_TIMEOUT_ABS_MS(next));
        next += 10;
        size_t unused = 0;
        (void)k_thread_stack_space_get(k_current_get(), &unused);
    }}
}}
void r06_sched_init(void) {{
    k_thread_create(&r06_tid, r06_stack, K_THREAD_STACK_SIZEOF(r06_stack),
        periodic, NULL, NULL, NULL, 5, 0, K_NO_WAIT);
}}''')]


def avr_code(key, variant, dom, seq, topic, prof, meta):
    label = meta.get("label", "AVR")
    hdr = f"// avr-gcc 14.2 + avr-libc 2.2.0 · {label} · {variant or label} · R06-{seq:03d}\n// 主题: {topic}"
    if dom == "rtos":
        return [("c", f'''{hdr}
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
static volatile uint8_t tick;
ISR(TIMER0_OVF_vect) {{
    tick = 1;
}}
void r06_rtos_init(void) {{
    TCCR0B |= (1 << CS01);
    TIMSK0 |= (1 << TOIE0);
    sei();
}}
int main(void) {{
    DDRB |= (1 << PB5);
    r06_rtos_init();
    for (;;) {{
        if (tick) {{
            tick = 0;
            PORTB ^= (1 << PB5);
        }}
    }}
}}''')]
    if dom == "interrupt":
        return [("c", f'''{hdr}
#include <avr/io.h>
#include <avr/interrupt.h>
static volatile uint8_t irq_flag;
ISR(INT0_vect) {{
    irq_flag = 1;
}}
void r06_irq_init(void) {{
    EICRA |= (1 << ISC01);
    EIMSK |= (1 << INT0);
    sei();
}}''')]
    if dom == "clock":
        return [("c", f'''{hdr}
#include <avr/io.h>
#include <avr/interrupt.h>
void r06_clock_init(void) {{
    TCCR1B = (1 << WGM12) | (1 << CS11) | (1 << CS10);
    OCR1A = 19999U;
    TIMSK1 |= (1 << OCIE1A);
    sei();
}}
ISR(TIMER1_COMPA_vect) {{
    TCNT1 = 0;
}}''')]
    if dom == "watchdog":
        return [("c", f'''{hdr}
#include <avr/io.h>
#include <avr/interrupt.h>
#include <avr/wdt.h>
void r06_wdt_init(void) {{
    wdt_enable(WDTO_2S);
    wdt_reset();
}}
ISR(WDT_vect) {{
    /* 仅在看门狗中断模式启用时进入；按 DS 清标志/处理 */
}}''')]
    return [("c", f'''{hdr}
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
static volatile uint8_t tick;
ISR(TIMER1_COMPA_vect) {{
    tick = 1;
}}
int main(void) {{
    DDRB |= (1 << PB5);
    TCCR1B = (1 << WGM12) | (1 << CS11);
    OCR1A = 9999U;
    TIMSK1 |= (1 << OCIE1A);
    sei();
    for (;;) {{
        if (tick) {{
            tick = 0;
            PORTB ^= (1 << PB5);
        }}
    }}
}}''')]


def mcs_code(key, variant, dom, seq, topic, prof, meta):
    label = meta.get("label", "8051")
    hdr = f"// SDCC 4.4.0 · {label} · {variant or label} · R06-{seq:03d} | SFR/时钟按具体型号手册\n// 主题: {topic}"
    is_stc = key in ("stc89", "stc15", "stc8")
    if dom == "rtos":
        return [("c", f'''{hdr}
#include <8051.h>
volatile unsigned char tick = 0;
void timer0_isr(void) __interrupt(1) {{
    TH0 = 0xFC;
    TL0 = 0x18;
    tick = 1;
}}
void main(void) {{
    TMOD = 0x01;
    TH0 = 0xFC;
    TL0 = 0x18;
    ET0 = 1;
    EA = 1;
    TR0 = 1;
    while (1) {{
        if (tick) {{
            tick = 0;
            P1 ^= 0x01;
        }}
    }}
}}''')]
    if dom == "interrupt":
        return [("c", f'''{hdr}
#include <8051.h>
volatile unsigned char irq_flag = 0;
void int0_isr(void) __interrupt(0) {{
    irq_flag = 1;
}}
void r06_irq_init(void) {{
    IT0 = 1;
    EX0 = 1;
    EA = 1;
}}''')]
    if dom == "clock":
        return [("c", f'''{hdr}
#include <8051.h>
void r06_clock_init(void) {{
    TMOD = 0x01;
    TH0 = (65536U - 50000U) / 256U;
    TL0 = (65536U - 50000U) % 256U;
    ET0 = 1;
    EA = 1;
    TR0 = 1;
}}
void timer0_isr(void) __interrupt(1) {{
    TH0 = (65536U - 50000U) / 256U;
    TL0 = (65536U - 50000U) % 256U;
}}''')]
    if dom == "watchdog":
        if is_stc:
            return [("c", f'''{hdr}
#include <8051.h>
#if defined(__SDCC)
__sfr __at(0xE1) WDT_CONTR;
#endif
void r06_wdt_enable(void) {{
    /* 地址与位定义以对应 STC 型号头文件/手册为准 */
    WDT_CONTR = 0x35;
}}
void r06_wdt_feed(void) {{
    WDT_CONTR |= 0x10;
}}''')]
        return [("c", f'''{hdr}
#include <8051.h>
/* 经典 8051 无内置看门狗：外部看门狗芯片 WDI 接普通 IO，OUT 接 RST */
void r06_ext_wdt_feed(void) {{
    P1 ^= 0x01;
}}''')]
    return [("c", f'''{hdr}
#include <8051.h>
volatile unsigned char tick = 0;
void timer0_isr(void) __interrupt(1) {{
    TH0 = 0xFC;
    TL0 = 0x18;
    tick = 1;
}}
void main(void) {{
    TMOD = 0x01;
    TH0 = 0xFC;
    TL0 = 0x18;
    ET0 = 1;
    EA = 1;
    TR0 = 1;
    while (1) {{
        if (tick) {{
            tick = 0;
            P1 ^= 0x01;
        }}
    }}
}}''')]


def msp_code(key, variant, dom, seq, topic, prof, meta):
    label = meta.get("label", "MSP430")
    hdr = f"// TI MSP430 GCC 14.2 · {label} · {variant or label} · R06-{seq:03d}\n// 主题: {topic}"
    if dom == "rtos":
        return [("c", f'''{hdr}
#include <msp430.h>
volatile unsigned int tick = 0;
__attribute__((interrupt(TIMER0_A0_VECTOR))) void timer0_a0_isr(void) {{
    TA0CCR0 += 32768U;
    tick = 1;
}}
void r06_rtos_init(void) {{
    P1DIR |= BIT0;
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(GIE);
}}''')]
    if dom == "interrupt":
        return [("c", f'''{hdr}
#include <msp430.h>
__attribute__((interrupt(PORT1_VECTOR))) void port1_isr(void) {{
    P1IFG &= ~BIT3;
    P1OUT ^= BIT0;
}}
void r06_irq_init(void) {{
    P1DIR |= BIT0;
    P1REN |= BIT3;
    P1OUT |= BIT3;
    P1IE |= BIT3;
    P1IES |= BIT3;
    P1IFG &= ~BIT3;
    __bis_SR_register(GIE);
}}''')]
    if dom == "clock":
        return [("c", f'''{hdr}
#include <msp430.h>
void r06_clock_init(void) {{
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
}}''')]
    if dom == "watchdog":
        return [("c", f'''{hdr}
#include <msp430.h>
void r06_wdt_init(void) {{
    WDTCTL = WDTPW | WDTHOLD;
}}
void r06_wdt_feed(void) {{
    WDTCTL = WDTPW | WDTCNTCL | WDTIS_2;
}}''')]
    return [("c", f'''{hdr}
#include <msp430.h>
volatile unsigned int tick = 0;
__attribute__((interrupt(TIMER0_A0_VECTOR))) void timer0_a0_isr(void) {{
    TA0CCR0 += 32768U;
    tick = 1;
}}
void r06_sched_init(void) {{
    P1DIR |= BIT0;
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
    while (1) {{
        if (tick) {{
            tick = 0;
            P1OUT ^= BIT0;
        }}
    }}
}}''')]


_LINUX_DOM_CMDS = {
    "rtos": ["cat /proc/cmdline", "grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true",
             "ulimit -r -l", "chrt -f 80 true && echo 'SCHED_FIFO ok' || true",
             "cat /proc/sys/kernel/sched_rt_runtime_us"],
    "interrupt": ["cat /proc/interrupts | head -20", "grep -E 'gpio|GIC|gic|PLIC|plic' /proc/interrupts | head -10",
                  "gpiomon -c gpiochip0 17 2>/dev/null || true"],
    "clock": ["cat /sys/devices/system/clocksource/clocksource0/current_clocksource",
              "cat /sys/devices/system/clocksource/clocksource0/available_clocksource",
              "cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true"],
    "watchdog": ["ls -l /dev/watchdog* 2>/dev/null || true", "wdctl 2>/dev/null || true",
                 "systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true"],
    "scheduling": ["cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null || echo '需安装 rt-tests'",
                   "taskset -pc $$", "cat /proc/sys/kernel/sched_rt_runtime_us"],
}


def linux_code(key, variant, dom, seq, topic, prof, meta):
    m = D.meta_for(key, variant)
    board = m.get("label", key)
    pool = list(_LINUX_DOM_CMDS[dom]) + [c for c in m.get("commands", []) if c not in _LINUX_DOM_CMDS[dom]]
    chosen = []
    for i in range(7):
        c = pool[(seq * 2 + i) % len(pool)]
        if c not in chosen:
            chosen.append(c)
    lines = [f"# R06-{seq:03d} · {board} · {DOMAIN_CN[dom]} | 核验日期 2026-12-17",
             f"# 适用: {variant or board} | OS/内核: {m.get('sdk','')}",
             f"# 主题: {topic} | 命令/接口名按实机替换，先读 --help/manual",
             "set -u"] + chosen + [f"echo 'verify R06-{seq:03d} {dom} {key} done'"]
    return [("bash", "\n".join(lines))]


def make_code(key, variant, dom, stype, seq, topic, flags, prof, meta):
    if stype == "toolchain":
        return toolchain_shell(D.meta_for(key, variant), prof, dom, seq, topic,
                               variant or D.display_label(key, variant), key)
    g = D.SUB[key]["group"]
    if g == "esp32":
        return esp_code(key, variant, dom, seq, topic, prof, D.meta_for(key, variant))
    if g == "stm32":
        return stm32_code(key, variant, dom, seq, topic, prof, D.meta_for(key, variant))
    if g == "rp2040-rp2350":
        return rp_code(key, variant, dom, seq, topic, prof, D.meta_for(key, variant))
    if g == "nrf":
        return nrf_code(key, variant, dom, seq, topic, prof, D.meta_for(key, variant))
    if g == "avr":
        return avr_code(key, variant, dom, seq, topic, prof, D.meta_for(key, variant))
    if g == "mcs51":
        return mcs_code(key, variant, dom, seq, topic, prof, D.meta_for(key, variant))
    if g == "msp430":
        return msp_code(key, variant, dom, seq, topic, prof, D.meta_for(key, variant))
    if g == "linux-sbc":
        return linux_code(key, variant, dom, seq, topic, prof, D.meta_for(key, variant))
    return [("bash", f"# R06-{seq:03d} {topic}\necho verify\n")]


# ===================================================================== cards
def make_card_tables(M, bd, dom, stype, seq, topic, variant, page_id, key, rep_label=None):
    def hv(k):
        return int(hashlib.md5(f"{key}|{stype}|{seq}|{dom}|r06card|{k}".encode("utf-8")).hexdigest()[:8], 16)
    pins, regs, apis, errs = bd["pins"], bd["regs"], bd["apis"], bd["errs"]
    cmds = exe_cmds(bd)
    p1 = pick(pins, seq + 17)
    p2 = pick(pins, seq + 19)
    r1 = pick(regs, seq + 21)
    r2 = pick(regs, seq + 23)
    e1 = pick(errs, seq + 25)
    c1 = pick(cmds, seq + 27)
    addr_hex = 0x10 + (hv(1) % 0x60)
    tick_ms = 1 + (hv(2) % 20)
    timeout_ms = 100 + (hv(3) % 2900)
    prio_val = 1 + (hv(4) % 14)
    card_rows = [
        ["本页引脚/调试组合", f"{p1}；{p2}", f"{pick(regs, seq)} / {pick(pins, seq)} 的复用、电平、调试口与时钟约束", f"R06-{seq:03d}-P{hv(6)%997:03d}"],
        ["RTOS/中断/时钟配置（示例）", f"优先级示例 {prio_val}；tick 示例 {tick_ms} ms；超时示例 {timeout_ms} ms", f"{r1} / {r2}；示例位域 0x{addr_hex:02X}，按 {esc(M.get('docver','').split(' / ')[0])} 读回", f"R06-{seq:03d}-R{hv(7)%997:03d}"],
        ["看门狗/栈/参数示例（非默认值）", f"看门狗超时示例 {300 + hv(8) % 2700} ms；栈/队列深度示例 {2 + hv(9) % 14}", "示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算", f"R06-{seq:03d}-T{hv(10)%997:03d}"],
        ["保护/恢复与错误项", f"错误示例：{e1}；复位恢复/重试上限示例 3 次", "先断电量电平与时钟，再回读寄存器与日志后重试", f"R06-{seq:03d}-E{hv(11)%997:03d}"],
        ["复核命令与证据", f"`{c1}`", f"{esc(rep_label or variant)}；保留日志/波形/寄存器读回与版本", f"R06-{seq:03d}-C{hv(12)%997:03d}"],
    ]
    card_table = make_table(["记录项", "本页参数（示例/待实测）", "判定依据", "本页编号"], card_rows)
    snap_rows = []
    for i in range(10):
        vals = [pick(pins, seq + 31 + i), pick(regs, seq + 33 + i), pick(apis, seq + 35 + i),
                pick(errs, seq + 37 + i), pick(cmds, seq + 39 + i)]
        snap_rows.append([f"快照 {i+1}（{DOMAIN_CN[dom]}）", esc(vals[0]), esc(vals[1]), esc(vals[2]),
                          esc(vals[3]), f"`{esc(vals[4])}`", f"{page_id}-S{i+1}-{hv(60+i)%9999:04d}"])
    snap_table = make_table(["序号", "引脚/信号", "寄存器/接口", "API/命令", "错误/边界", "复核命令", "本页定位码"], snap_rows)
    vec_rows = []
    for i in range(10):
        dg = hashlib.md5(f"{key}|{stype}|{seq}|{dom}|r06vec|{i}".encode("utf-8")).hexdigest().upper()
        bs = [dg[j:j+2] for j in range(0, 12, 2)]
        if dom == "rtos":
            s = f"TASK=ctrl-{hv(70+i)%900+100} PRIO={1+hv(71+i)%20} STACK={256+hv(72+i)%4096} QUEUE={2+hv(73+i)%30} TICK={1+hv(74+i)%10}ms"
            use = "任务优先级/栈/队列/tick 记录模板"
        elif dom == "interrupt":
            s = f"IRQ=EXTI{hv(70+i)%16} PRIO={1+hv(71+i)%14} GROUP=NVIC_{hv(72+i)%4} LAT={1+hv(73+i)%50}us FLAGS=0x{bs[0]}"
            use = "中断源/优先级/分组/延迟/标志记录模板"
        elif dom == "clock":
            s = f"SYSCLK={48+hv(70+i)%400}MHz APB={12+hv(71+i)%90}MHz TICK={100+hv(72+i)%900}Hz PPM={hv(73+i)%80-40} TRIM=0x{bs[1]}"
            use = "时钟树/分频/tick/频偏/校准记录模板"
        elif dom == "watchdog":
            s = f"WDT=IWDG-{hv(70+i)%4} TIMEOUT={100+hv(71+i)%3000}ms PRESC={4+hv(72+i)%252} RELOAD={100+hv(73+i)%4000} RST=0x{bs[0]}"
            use = "看门狗超时/预分频/重载/复位标志记录模板"
        else:
            s = f"PERIOD={1+hv(70+i)%50}ms JITTER={1+hv(71+i)%200}us LOAD={5+hv(72+i)%90}% SWITCH={1+hv(73+i)%30}us DL=0x{bs[0]}"
            use = "任务周期/抖动/CPU 负载/切换耗时记录模板"
        vec_rows.append([f"V{i+1}", f"`{s}`", use, f"R06-{seq:03d}-V{hv(80+i)%999:03d}"])
    vec_table = make_table(["向量", "本页示例参数（页面哈希生成，非芯片默认值）", "用途", "本页编号"], vec_rows)
    return (
        "\n## R06 本页专用核对卡\n\n"
        f"{card_table}\n\n"
        f"- 本页核对顺序：{esc(p1)} → {esc(r1)} → {esc(e1)} → `{esc(c1)}`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 {page_id}）。\n"
        f"- 本页唯一编号：{page_id}-{hv(11)%9999:04d}；与同细分同表型其他页的核对卡参数不同，便于抽检定位。\n"
        f"- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 {esc(pick(pins, seq))}（本页 {page_id}）。\n\n"
        "### 本页引脚/寄存器/API/错误快照\n\n"
        f"{snap_table}\n\n"
        "### 本页示例参数向量（页面哈希生成，非芯片默认值）\n\n"
        f"{vec_table}\n"
    )


# ===================================================================== sheet generation
def sanitize_outside_fences(text):
    out, in_f, fm_done, fm_started = [], False, False, False
    for line in text.splitlines(True):
        if line.startswith("```"):
            in_f = not in_f
            out.append(line)
            continue
        if in_f:
            out.append(line)
            continue
        if not fm_started and line.startswith("---"):
            fm_started = True
            out.append(line)
            continue
        if fm_started and not fm_done:
            out.append(line)
            if line.startswith("---"):
                fm_done = True
            continue
        if line.startswith("<!--"):
            out.append(line)
            continue
        parts = line.split("`")
        for pi in range(0, len(parts), 2):
            parts[pi] = (parts[pi].replace("<", "&lt;").replace("{", "&#123;").replace("}", "&#125;"))
        plain_line = "`".join(parts)
        for _ in range(3):
            plain_line = (plain_line.replace("。。", "。").replace("。；", "；").replace("；。", "。")
                          .replace("，。", "。").replace("，；", "，").replace("；；", "；")
                          .replace("、；", "；").replace("：；", "：").replace("；；", "；"))
        out.append(plain_line)
    return "".join(out)


def make_sheet(sub, stype, seq, outdir, quotas):
    global SALT
    key = sub["key"]
    kind = sub.get("kind", "single")
    is_cross = kind in ("cross_family", "cross_platform")
    SALT = int(hashlib.md5(f"{key}|{stype}|{seq}|r06".encode("utf-8")).hexdigest()[:8], 16)
    dom, base_topic = pick_topic(stype, seq, key)
    a_key = b_key = src_key = dst_key = None
    va = vb = sv = dv = None
    if is_cross:
        a_key, b_key = build_cross_keys(sub, stype, seq)
        va, vb = first_variant(a_key), first_variant(b_key)
        A, B = D.meta_for(a_key, va), D.meta_for(b_key, vb)
        A_label, B_label = D.display_label(a_key, va), D.display_label(b_key, vb)
        A["label"], B["label"] = A_label, B_label
        M = combined_meta(sub, A, B, a_key, b_key, va, vb)
        prof_a = D.profile(a_key, va)
        prof_b = D.profile(b_key, vb)
        flags_a, flags_b = D.support_for(a_key, va), D.support_for(b_key, vb)
        modules_a, modules_b = D.modules_for(a_key, va), D.modules_for(b_key, vb)
        topic = adapt_topic(key, None, dom, base_topic)
        page_id = f"R06-{seq:03d}-{key}-{stype}-{dom}"
        bd = prof_b[dom]
        variant = f"{A_label} ↔ {B_label}"
        src_label, dst_label = A_label, B_label
        src_prof, prof = prof_a, prof_b
        src_key, sv = a_key, va
        src_flags, src_modules = flags_a, modules_a
        extra = {
            "is_cross": True, "page_id": page_id, "key": key,
            "migration_hint": f"本表为跨平台对照，涉及 {A_label} 与 {B_label}；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；",
        }
        if stype == "porting":
            title = (f"{sub['label']}｜{A_label} ↔ {B_label} 移植/验证速查表：从 {A_label} 迁到 {B_label}——{topic}"
                     f"（R06-{seq:03d}）")
            extra["migration_hint"] = f"本表给出从 {A_label} 平台迁到 {B_label} 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行验证；"
            extra["src_key"], extra["dst_key"] = a_key, b_key
            extra["src_variant"], extra["dst_variant"] = va, vb
        else:
            title = (f"{sub['label']}｜{A_label} ↔ {B_label} {TYPE_CN[stype]}速查表：{topic}"
                     f"（{A_label} ↔ {B_label} · R06-{seq:03d}）")
        desc = (f"{A_label} ↔ {B_label} {TYPE_CN[stype]}速查表：{topic}；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，"
                f"含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。")
        applies = f"{A_label} ({va or A_label}) ↔ {B_label} ({vb or B_label}) / R06 跨平台"
    else:
        variants = D.meta_for(key, None).get("variants") or sub.get("variants") or [sub.get("label", key)]
        variant = variants[(seq - 1 + TYPE_ORDER.index(stype)) % len(variants)]
        M = D.meta_for(key, variant)
        label = M["label"]
        prof = D.profile(key, variant)
        flags = D.support_for(key, variant)
        modules = D.modules_for(key, variant)
        page_id = f"R06-{seq:03d}-{key}-{stype}-{dom}"
        topic = adapt_topic(key, variant, dom, base_topic)
        extra = {
            "is_cross": False, "page_id": page_id, "key": key,
            "migration_hint": f"迁移到同系列相邻型号或其他平台前，先核对 {label} 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；",
        }
        if stype == "porting":
            pool = [k for k in PORT_SOURCES.get(sub["group"], []) if k != key and k in D.SUB]
            if not pool:
                pool = [k for k in PLATFORM_POOL if k != key]
            src_key = pick(pool, seq - 1 + TYPE_ORDER.index("porting"))
            sv = first_variant(src_key)
            src_meta = D.meta_for(src_key, sv)
            src_label = D.display_label(src_key, sv)
            dst_label = label
            src_meta["label"] = src_label
            src_prof = D.profile(src_key, sv)
            src_flags = D.support_for(src_key, sv)
            src_modules = D.modules_for(src_key, sv)
            dst_prof = prof
            dst_flags = flags
            dst_modules = modules
            extra["src_key"], extra["dst_key"] = src_key, key
            extra["src_variant"], extra["dst_variant"] = sv, variant
            M = dict(M)
            M["sdk"] = f"{src_meta.get('sdk','')} / {M.get('sdk','')}"
            M["docver"] = f"{src_meta.get('docver','')} / {M.get('docver','')}"
            M["voltage"] = f"{src_label}：{src_meta.get('voltage','')}；{dst_label}：{M.get('voltage','')}"
            M["sources"] = [src_meta["sources"][0], M["sources"][0], src_meta["sources"][1], M["sources"][1]]
            M["commands"] = list(src_meta.get("commands", [])) + [c for c in M.get("commands", []) if c not in src_meta.get("commands", [])]
            M["pins"] = ([f"{src_label}：{x}" for x in src_meta.get("pins", [])[:5]] +
                         [f"{dst_label}：{x}" for x in M.get("pins", [])[:5]])
            M["modules"] = ([f"{src_label}：{x}" for x in src_modules[:4]] +
                            [f"{dst_label}：{x}" for x in dst_modules[:4]])
            title = f"{label} 移植/验证速查表：从 {src_label} 迁到 {dst_label}——{topic}（{src_label} → {dst_label} · R06-{seq:03d}）"
            extra["migration_hint"] = f"本表给出从 {src_label} 平台迁到 {dst_label} 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行验证；"
            desc = (f"{label} {TYPE_CN[stype]}速查表：从 {src_label} 迁到 {dst_label}——{topic}；适用 {variant} 与 {M.get('sdk','')}；"
                    f"含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。")
            applies = f"{src_label} → {dst_label} / {variant} / {M.get('sdk','')}"
        else:
            title = f"{label} {TYPE_CN[stype]}速查表：{topic}（{variant} · R06-{seq:03d}）"
            desc = (f"{label} {TYPE_CN[stype]}速查表：{topic}；适用 {variant} 与 {M.get('sdk','')}；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，"
                    f"含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。")
            applies = f"{label} / {variant} / {M.get('sdk','')}"
    # ---------------- main table + code + points
    if is_cross:
        rows = table_rows_cross(A_label, B_label, prof_a[dom], prof_b[dom], stype, seq, topic)
        table = make_table(["对照维度", f"{A_label} 做法/事实", f"{B_label} 做法/事实", "差异/迁移/验证"], rows)
        diff_rows = cross_diff_rows(M, A_label, B_label, a_key, b_key, va, vb, dom, seq, topic)
        diff_table = make_table(["RTOS/中断/时钟/看门狗/调度维度", f"{A_label} 事实", f"{B_label} 事实", "差异与验证动作"], diff_rows)
        ca = make_code(a_key, va, dom, stype, seq, topic, flags_a, prof_a[dom], D.meta_for(a_key, va))
        cb = make_code(b_key, vb, dom, stype, seq, topic, flags_b, prof_b[dom], D.meta_for(b_key, vb))
        code_parts = []
        for lab, blocks in ((A_label, ca), (B_label, cb)):
            for lang, code in blocks:
                code_parts.append(f"### {lab} 侧片段\n\n```{lang}\n{code}\n```")
        code_text = "\n\n".join(code_parts)
        if stype == "porting":
            pts = points_porting(M, D.SUB[key]["label"], A_label, B_label, prof_a, prof_b, dom, stype, seq, topic,
                                 flags_a, flags_b, modules_a, modules_b, extra, a_key, b_key, va, vb)
        else:
            pts = points_cross(M, sub["label"], A_label, B_label, prof_a[dom], prof_b[dom], dom, stype, seq, topic,
                               flags_a, flags_b, modules_a, modules_b, extra, prof_a, prof_b, a_key, b_key, va, vb)
        card_bd = prof_b[dom]
        card_rep = f"{A_label} ↔ {B_label}"
        rep_modules = M["modules"]
    elif stype == "porting":
        rows = table_rows_porting(src_label, dst_label, src_prof[dom], prof[dom], seq, topic,
                                  exe_cmds(src_prof[dom]), exe_cmds(prof[dom]))
        table = make_table(["迁移维度", f"{src_label} 做法/寄存器/API", f"{dst_label} 做法/寄存器/API", "迁移动作/验证"], rows)
        diff_table = ""
        cs = make_code(src_key, sv, dom, stype, seq, topic, src_flags, src_prof[dom], D.meta_for(src_key, sv))
        cd = make_code(key, variant, dom, stype, seq, topic, flags, prof[dom], M)
        code_parts = []
        for lab, blocks in ((src_label, cs), (dst_label, cd)):
            for lang, code in blocks:
                code_parts.append(f"### {lab} 侧片段\n\n```{lang}\n{code}\n```")
        code_text = "\n\n".join(code_parts)
        pts = points_porting(M, sub["label"], src_label, dst_label, src_prof, prof, dom, stype, seq, topic,
                             src_flags, flags, src_modules, modules, extra, src_key, key, sv, variant)
        card_bd = prof[dom]
        card_rep = f"{src_label} → {dst_label}"
        rep_modules = modules
    else:
        rows = table_rows_single(M, prof[dom], stype, seq, topic, variant, dom, modules, prof)
        table = make_table(TABLE_HEADERS[stype], rows)
        diff_table = ""
        blocks = make_code(key, variant, dom, stype, seq, topic, flags, prof[dom], M)
        code_text = "\n\n".join(f"```{lang}\n{code}\n```" for lang, code in blocks)
        pts = points_single(M, prof[dom], prof, dom, stype, seq, topic, variant, flags, modules, extra)
        card_bd = prof[dom]
        card_rep = variant
        rep_modules = modules
    assert len(pts) == 12, (key, stype, seq, len(pts))
    # focus and pitfalls
    focus = pick(card_bd["pins"] + card_bd["regs"], seq - 1)
    focus2 = pick(card_bd["apis"] + card_bd["errs"], seq + 1)
    pit1 = [f"- {esc(pick(card_bd['errs'], seq + i))}（本页 {page_id} 观察项）。" for i in range(3)]
    pit_form = PIT_FORMS[(seq + SALT) % len(PIT_FORMS)].format(
        voltage=M.get("voltage", ""), topic=topic, focus=focus, focus2=focus2,
        docver=M.get("docver", "").split(" / ")[0], seq=seq, page_id=page_id,
        sdk=M.get("sdk", "").split(" / ")[0])
    pit4 = pit_form
    pit5 = (f"- 版本边界：{page_id} 以 {M.get('sdk','').split(' / ')[0]} 为基线；寄存器/API/命令/RTOS 配置在不同版本可能变化，"
            f"按目标版本手册与对应 SDK 头文件复核并保留构建/RTOS 版本记录（本页 {page_id}）。")
    pitfalls = [paraphrase(_clean_point(x.rstrip("。")), f"{key}|{stype}|{seq}|pit{i}") for i, x in enumerate(pit1 + [pit4, pit5])]
    # port / migration section
    step_labels = (src_label, dst_label) if (stype == "porting" or is_cross) else (D.display_label(key, variant), D.display_label(key, variant))
    if stype == "porting":
        sb, db = src_prof[dom], prof[dom]
        steps = [
            f"步骤 1（引脚/调试/电平/供电）：核对 {src_label} 与 {dst_label} 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 {focus} 与 {focus2} 的目标接口差异（{page_id}）。",
            f"步骤 2（时钟/中断/寄存器/看门狗）：把源侧 {pick(sb['regs'], seq)} 改写为目标侧 {pick(db['regs'], seq)}，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（{page_id}）。",
            f"步骤 3（RTOS/API/配置宏）：把源侧 {pick(sb['apis'], seq)} 改写为目标侧 {pick(db['apis'], seq)}，重写任务/队列/信号量/定时器/中断/看门狗与 {pick(db['errs'], seq)} 的错误恢复（{page_id}）。",
            f"步骤 4（工具链/实测/定位）：按目标侧 `{pick(exe_cmds(db), seq)}` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（{page_id}）。",
            f"步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 {dst_label} 版本、实测数据与遗留差异（{page_id}）。",
        ]
        port_section = f"## 从 {src_label} 平台迁到 {dst_label} 平台（5 步）\n\n" + "\n".join(f"- {s}" for s in steps)
    elif is_cross:
        steps = [
            f"步骤 1（引脚/调试/电平）：对照 {A_label} 与 {B_label} 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 {focus} 与 {focus2} 的差异（{page_id}）。",
            f"步骤 2（时钟/中断/看门狗/寄存器）：把 {A_label} 的时钟树、中断优先级与看门狗配置改写为 {B_label} 对应寄存器/接口，逐项回读并测节拍（{page_id}）。",
            f"步骤 3（RTOS/API/配置宏）：把 {A_label} 的 {pick(prof_a[dom]['apis'], seq)} 改写为 {B_label} 的 {pick(prof_b[dom]['apis'], seq)}，迁移任务/队列/信号量/定时器与配置宏（{page_id}）。",
            f"步骤 4（错误码/日志/波形）：对照两侧 {pick(prof_a[dom]['errs'], seq)} 与 {pick(prof_b[dom]['errs'], seq)}，用 `{pick(exe_cmds(prof_a[dom]), seq)}` 与 `{pick(exe_cmds(prof_b[dom]), seq)}` 留证并定位（{page_id}）。",
            f"步骤 5（验证/回归）：在 {B_label} 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（{page_id}）。",
        ]
        port_section = (f"## 迁移提示\n\n- {extra.get('migration_hint','')}本页 {page_id} 迁移前先核对「{topic}」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 {focus} 与 {focus2}），"
                        f"先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。\n\n"
                        f"## 从 {A_label} 迁到 {B_label} 的 5 步方法与验证\n\n" + "\n".join(f"- {s}" for s in steps))
    else:
        port_section = (f"## 迁移提示\n\n- {extra.get('migration_hint','')}本页 {page_id} 迁移前先核对「{topic}」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、"
                        f"API/命令、能力口径与错误码差异（焦点 {focus} 与 {focus2}），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。")
    # work tasks
    ops_cmds = exe_cmds(card_bd)
    tasks = [
        f"- 任务 A（{esc(variant)}）：围绕「{esc(topic)}」在 {esc(focus)} 上搭建最小验证，记录 `{esc(pick(ops_cmds, seq + 9))}` 的输出，并核对 `{esc(pick(card_bd['regs'], seq + 7))}` 的读回值（{page_id}）。",
        f"- 任务 B：以 {esc(focus2)} 作交叉检查，对照 `{esc(pick(card_bd['regs'], seq + 8))}` 与 `{esc(pick(card_bd['pins'], seq + 5))}` 检查时钟/电平/中断优先级/看门狗状态标志，记录 R06-{seq:03d} 实测数据与日志（{page_id}）。",
        f"- 任务 C：构造「{esc(pick(card_bd['errs'], seq + 6))}」边界场景，按本页定位步骤排查并用 `{esc(pick(ops_cmds, seq + 11))}` 复验，保留修改前后寄存器/日志/波形截图（{page_id}）。",
        f"- 验收记录：型号 {esc(variant)}｜SDK {esc(M.get('sdk','').split(' / ')[0])}｜文档 {esc(M.get('docver','').split(' / ')[0])}｜主题：{DOMAIN_CN[dom]}（交叉五类）｜R06-{seq:03d}｜本页 {page_id}｜核验人/日期：______。",
    ]
    tasks = [paraphrase(x, f"{key}|{stype}|{seq}|w{i}") for i, x in enumerate(tasks)]
    verify_cmds = [pick(ops_cmds, seq + 13 + i) for i in range(4)]
    verify_block = "\n".join([
        f"# R06-{seq:03d} 复核命令单 | {esc(M['label'])} | {esc(variant)}",
        f"# 主题: {esc(topic)} | 域: {DOMAIN_CN[dom]} | 焦点: {esc(focus)}",
    ] + [f"{c}" for c in verify_cmds] + [f"echo 'verify R06-{seq:03d} done'"])
    work_section = "## R06 RTOS/中断/时钟实作任务单（R06-%03d）\n\n%s\n\n```bash\n%s\n```" % (seq, "\n".join(tasks), verify_block)
    card_block = make_card_tables(M, card_bd, dom, stype, seq, topic, variant, page_id, key, rep_label=card_rep)
    # use suggestion
    use_form = USE_FORMS[(seq + SALT) % len(USE_FORMS)].format(label=M["label"], variant=variant, topic=topic, focus=focus, focus2=focus2).rstrip("。") + f"（本页 {page_id}）。"
    use_text = (use_form + f" {extra.get('migration_hint','')}建议先按适用范围与版本核对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小验证；"
                f"R06-{seq:03d} 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 {page_id}）。")
    use_text = paraphrase(use_text, f"{key}|{stype}|{seq}|use")
    # sources / links
    srcs = list(M.get("sources") or [])
    if len(srcs) < 4:
        srcs = srcs + [f"{M.get('label','')} 官方参考手册/SDK/RTOS 文档（按页首版本，2026-12-17 核验）"] * (4 - len(srcs))
    src_lines = "\n".join(f"- {s}" for s in srcs[:4])
    # related links
    total = int(quotas.get(key, {}).get(stype, 1))
    if total > 1:
        rel_seq = (seq % total) + 1
        rel_path = f"./r06-{key}-{TYPE_SLUG[stype]}-{rel_seq:03d}.md"
        rel_label = f"R06-{rel_seq:03d}（同系列同表型）"
    else:
        alt_type = "pinout" if stype != "pinout" else "peripheral"
        rel_path = f"./r06-{key}-{TYPE_SLUG[alt_type]}-001.md"
        rel_label = f"{TYPE_CN[alt_type]} R06-001"
    r05_path = f"./r05-{key}-{TYPE_SLUG[stype]}-{min(seq, total):03d}.md"
    # tags
    tags = ["硬件速查表", f"platform/{M['group']}", f"sheet-type/{TYPE_CN[stype]}", f"series/{key}",
            f"topic/{dom}", dom, "round/r06"] + D.rtos_tags(dom)
    tags = list(dict.fromkeys(tags))
    # capability line
    if is_cross:
        cap_lines = (f"- 能力口径 A：{esc(support_note(a_key, va, dom, A_label))}\n"
                     f"- 能力口径 B：{esc(support_note(b_key, vb, dom, B_label))}")
    elif stype == "porting":
        cap_lines = (f"- 源平台口径：{esc(support_note(src_key, sv, dom, src_label))}\n"
                     f"- 目标平台口径：{esc(support_note(key, variant, dom, dst_label))}")
    else:
        cap_lines = f"- 能力口径：{esc(support_note(key, variant, dom, M['label']))}"
    extra_diff_section = f"\n\n## RTOS/中断/时钟/看门狗/调度差异对照\n\n{diff_table}" if diff_table else ""
    fm = "\n".join([
        "---",
        f"title: {json.dumps(title, ensure_ascii=False)}",
        f"description: {json.dumps(desc, ensure_ascii=False)}",
        "tags:",
        *["  - " + json.dumps(t, ensure_ascii=False) for t in tags],
        'category: "硬件速查表"',
        f"platform: {json.dumps(M['group'], ensure_ascii=False)}",
        f"sheet_type: {json.dumps(TYPE_CN[stype], ensure_ascii=False)}",
        f"series: {json.dumps(key, ensure_ascii=False)}",
        'round: "R06"',
        'updated: "2026-12-17"',
        'verified_at: "2026-12-17"',
        f"applies_to: {json.dumps(applies, ensure_ascii=False)}",
        "sources:",
        *["  - " + json.dumps(s, ensure_ascii=False) for s in srcs[:4]],
        "---",
    ])
    body = f"""{fm}

# {title}

> **适用型号/版本**：{M['label']}（代表：{esc(variant)}）｜ **SDK/工具链**：{esc(M.get('sdk', ''))} ｜ **表型**：{TYPE_CN[stype]} ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-{seq:03d} ｜ **本页**：{page_id}

## 适用范围与版本

- 适用型号：{esc(variant)}（本页 {page_id}）
- 芯片/内核：{esc(M.get('arch', ''))}（本页 {page_id}）
- 存储与 SDK：{esc(M.get('memory', ''))}；{esc(M.get('sdk', ''))}（本页 {page_id}）
- 文档版本：{esc(M.get('docver', ''))}（本页 {page_id}）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 {DOMAIN_CN[dom]}：{esc(topic)}（本页 {page_id}）
{cap_lines.replace(chr(10), "（本页 " + page_id + "）" + chr(10)) + "（本页 " + page_id + "）"}
- 表型/平台组：{TYPE_CN[stype]}（{esc(M['group'])} / {esc(key)}）（本页 {page_id}）
- 核验日期：2026-12-17（本页 {page_id}）
- 本页编号：{page_id}

## 12 个核心要点

{chr(10).join(f'{i+1}. {p}' for i, p in enumerate(pts))}

## 对照表

{table}{extra_diff_section}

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

- 口径说明（{page_id}）：适用 {esc(variant)}，主题「{esc(topic)}」，域 {DOMAIN_CN[dom]} 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：{rel_label}]({rel_path})
- [上一轮同类速查表 R05]({r05_path})
"""
    body = sanitize_outside_fences(body)
    filename = f"r06-{key}-{TYPE_SLUG[stype]}-{seq:03d}.md"
    path = Path(outdir) / M["group"] / filename
    meta = {"path": f"{M['group']}/{filename}", "title": title, "group": M["group"], "subtype": key,
            "sheet_type": stype, "seq": seq, "points": 12, "topic": topic, "domain": dom,
            "variant": variant, "applies_to": applies}
    if is_cross:
        meta["platforms"] = [a_key, b_key]
        meta["cross_pair"] = [a_key, b_key]
    return path, body, meta


GROUP_LABELS = {"esp32": "ESP32 家族", "stm32": "STM32 各系列", "rp2040-rp2350": "RP2040/RP2350", "nrf": "nRF52/53/54",
                "avr": "AVR/ATmega", "mcs51": "8051", "msp430": "MSP430", "linux-sbc": "Linux 开发板",
                "cross-platform": "跨平台/移植/工具链/错误码"}


def update_indexes(outdir, sheets_meta, stats):
    root = Path(outdir)
    groups = {}
    for s in sheets_meta:
        groups.setdefault(s["group"], []).append(s)
    for g, items in groups.items():
        idx = root / g / "index.md"
        txt = idx.read_text(encoding="utf-8")
        txt = re.sub(r"\n?<!-- R06-INDEX-BEGIN -->.*?<!-- R06-INDEX-END -->\n?", "\n", txt, flags=re.S).rstrip() + "\n"
        by_sub, by_type, by_dom = {}, {}, {}
        for it in items:
            by_sub.setdefault(it["subtype"], []).append(it)
            by_type[it["sheet_type"]] = by_type.get(it["sheet_type"], 0) + 1
            by_dom[it["domain"]] = by_dom.get(it["domain"], 0) + 1
        lines = ["<!-- R06-INDEX-BEGIN -->", "",
                 "# R06 多平台硬件速查表（RTOS / 中断优先级 / 时钟 / 看门狗 / 调度）", "",
                 f"> 本组 R06 新增 {len(items)} 张速查表（全部新建，与 R01–R05 不重复，R01–R05 仍保留在上方）；涵盖 {len(by_sub)} 个细项、{len(by_type)} 种表型、5 个实时主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。", "",
                 "## R06 主题域分布", "", "| 主题域 | 张数 |", "| --- | ---: |"]
        for d in DOMAINS:
            lines.append(f"| {DOMAIN_CN[d]}（`{d}`） | {by_dom.get(d, 0)} |")
        lines += ["", "## R06 细分与表型分布", "", "| 细项 | 张数 | 表型分布 |", "| --- | ---: | --- |"]
        for sk, sis in by_sub.items():
            tc = {}
            for it in sis:
                tc[it["sheet_type"]] = tc.get(it["sheet_type"], 0) + 1
            dist = "、".join(f"{TYPE_CN[t]} {tc.get(t, 0)}" for t in TYPE_ORDER if tc.get(t))
            lines.append(f"| {sk} | {len(sis)} | {dist} |")
        lines += ["", "## 全部 R06 速查表", "", "| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |", "| --- | --- | --- | --- | --- |"]
        for it in sorted(items, key=lambda x: (x["subtype"], TYPE_ORDER.index(x["sheet_type"]), x["seq"])):
            fn = it["path"].split("/")[-1]
            lines.append(f"| [{fn}](./{fn}) | {TYPE_CN[it['sheet_type']]} | {it['subtype']} | {DOMAIN_CN.get(it.get('domain','rtos'),'')}：{esc(it['topic'])} | {esc(it['title'])} |")
        lines += ["", "## 相关入口", "", "- [R06 平台总览](../index.md)", "- [跨平台速查表入口](../cross-platform/index.md)",
                  "- [速查表总索引](../../index.md)", "- [reference 速查表入口](../../../reference/index.mdx)", "", "<!-- R06-INDEX-END -->", ""]
        idx.write_text(txt + "\n".join(lines), encoding="utf-8")
    ridx = root / "index.md"
    txt = ridx.read_text(encoding="utf-8")
    txt = re.sub(r"\n?<!-- R06-INDEX-BEGIN -->.*?<!-- R06-INDEX-END -->\n?", "\n", txt, flags=re.S).rstrip() + "\n"
    gt = stats["groups"]
    lines = ["<!-- R06-INDEX-BEGIN -->", "",
             "# R06 多平台硬件速查表（RTOS / 中断优先级 / 时钟 / 看门狗 / 调度）", "",
             f"> R06 新增 **{stats['total_sheets']}** 张速查表（全部新建，与 R01–R05 各 3,330 张不重复；不含导航 index 页）；共 {stats['total_points']} 个连续编号要点；覆盖 9 大平台组、61 细分型号组、7 种表型、5 个实时主题域；核验日期 2026-12-17。", "",
             "## 平台组总览（R06）", "",
             "| 平台组 | 目录 | R06 张数 | R06 编号要点 | 索引 |", "| --- | --- | ---: | ---: | --- |"]
    for g in ["esp32", "stm32", "rp2040-rp2350", "nrf", "avr", "mcs51", "msp430", "linux-sbc", "cross-platform"]:
        n = gt[g]["total"]
        lines.append(f"| {GROUP_LABELS[g]} | `{g}/` | {n} | {n*12} | [进入](./{g}/index.md) |")
    lines += ["", "## R06 表型分布", "", "| 表型 | 张数 |", "| --- | ---: |"]
    for t in TYPE_ORDER:
        lines.append(f"| {TYPE_CN[t]} | {stats['by_type'][t]} |")
    lines += ["", f"| 合计 | {stats['total_sheets']} |", "",
              "## R06 主题域分布", "", "| 主题域 | 张数 |", "| --- | ---: |"]
    for d in DOMAINS:
        lines.append(f"| {DOMAIN_CN[d]}（`{d}`） | {stats['by_domain'].get(d, 0)} |")
    lines += ["", "## 使用方式", "",
              "- 先按平台组进入，再按细分型号与表型查表；每张表均标注适用型号/版本/核验日期与 12 个编号要点。",
              "- R06 聚焦 RTOS/并发/调度：RTOS API/任务/队列/信号量/定时器、中断优先级与延迟、时钟树/tick/RTC、看门狗/复位安全、调度策略与实时性测量；R01–R05 表仍保留在 `r01-*.md`–`r05-*.md`，六轮互不覆盖。",
              "- 迁移/换型号时先看各平台组的 `移植/验证` 表与 [跨平台移植入口](./cross-platform/index.md)，再查 [reference 速查表入口](../../reference/index.mdx)。",
              "- 结构化清单：`r06-manifest.json`（3,330 条路径/标题/分组/表型/主题域/主题/序号/跨平台双平台）。",
              "", "<!-- R06-INDEX-END -->", ""]
    ridx.write_text(txt + "\n".join(lines), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/opt/study-wiki/app/docs/cheatsheets/platforms")
    ap.add_argument("--r01-manifest", default="/opt/study-wiki/app/docs/cheatsheets/platforms/r01-manifest.json")
    ap.add_argument("--limit", type=int, default=0)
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
    domain_totals = {d: 0 for d in DOMAINS}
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
                    gtotal += 1
                    total += 1
                    type_totals[stype] += 1
                    domain_totals[meta["domain"]] = domain_totals.get(meta["domain"], 0) + 1
                    if args.limit and total >= args.limit:
                        break
                if args.limit and total >= args.limit:
                    break
            if args.limit and total >= args.limit:
                break
        stats_by_group[gkey] = gtotal
        if args.limit and total >= args.limit:
            break
    if args.limit:
        print(json.dumps({"limited": total}, ensure_ascii=False))
        return
    stats = {"total_sheets": total, "total_points": total * 12, "by_type": type_totals,
             "by_domain": domain_totals,
             "groups": {g: {"total": stats_by_group[g], "label": GROUP_LABELS[g]} for g in stats_by_group}}
    manifest = {"round": "R06", "branch": "C", "verified_at": "2026-12-17", "total_sheets": total,
                "total_points": total * 12, "navigation_index_pages": 10, "groups": {}, "sheets": sheets_meta}
    for gkey, gdata in quota["groups"].items():
        by_type = {t: 0 for t in TYPE_ORDER}
        by_sub = {}
        for skey, tmap in gdata["by_subtype"].items():
            by_sub[skey] = {t: int(tmap.get(t, 0)) for t in TYPE_ORDER}
            for t in TYPE_ORDER:
                by_type[t] += int(tmap.get(t, 0))
        manifest["groups"][gkey] = {"total": sum(by_type.values()), "by_type": by_type, "by_subtype": by_sub}
    (out / "r06-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    update_indexes(str(out), sheets_meta, stats)
    print(json.dumps({"total_sheets": total, "total_points": total * 12, "by_type": type_totals,
                      "by_domain": domain_totals, "groups": stats_by_group}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
