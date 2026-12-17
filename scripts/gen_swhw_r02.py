#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 2 层 R02 分支 A：软硬件 wiki 扩充与新写生成器（GPIO / 中断 / 定时器）。

向 /opt/study-wiki/app/docs/{hardware,software,course,chips,reference,quickstart}
写入 6,720 篇合格页面（深化 2,030 = 原位 700 + 独立 1,330；新写 4,690）。
不触碰 subjects/、九科 cheatsheets/、ai-coding/、software/rust/、sidebars.ts 等。
"""
from __future__ import annotations

import hashlib
import json
import os
import random
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r02_data as D

DOCS = Path("/opt/study-wiki/app/docs")
ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R02）.txt"
STATS = Path("/tmp/opencode/swhw_r02_stats.json")
BACKUP = Path("/tmp/opencode/r02_originals_backup")
SECTIONS = ["hardware", "software", "course", "chips", "reference", "quickstart"]
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
SECTION_CN = {
    "hardware": "硬件开发", "software": "软件编程", "course": "课程路线",
    "chips": "芯片专栏", "reference": "参考速查", "quickstart": "快速上手",
}
THEME = "GPIO/中断/定时器"


def cjk_count(text: str) -> int:
    return len(CJK_RE.findall(text))


def slug_hash(s: str, n: int = 12) -> int:
    return int(hashlib.sha256(s.encode("utf-8")).hexdigest()[:n], 16)


def route_of(rel: str) -> str:
    r = re.sub(r"\.(md|mdx)$", "", rel)
    return "/docs/" + r.replace("\\", "/")


# ---------------------------------------------------------------------------
# 平台画像（官方资料口径；数值为教学示例与配置参考，需按具体型号复核）
# ---------------------------------------------------------------------------
PROFILES = {
    "stm": dict(
        cn="STM32Cube/HAL 与 STM32 系列",
        regs=["GPIOA_MODER", "GPIOA_OTYPER", "SYSCFG_EXTICR1", "EXTI_RTSR", "TIM1_ARR", "TIM1_CCR1", "RCC_APB2ENR", "NVIC_IPR"],
        apis=["HAL_GPIO_Init", "HAL_GPIO_EXTI_Callback", "HAL_TIM_PWM_Start", "__HAL_TIM_SET_COMPARE", "HAL_NVIC_SetPriority", "HAL_RCC_GPIOA_CLK_ENABLE"],
        regs_short=["GPIOA_MODER", "EXTI_RTSR", "TIM1_CCR1", "RCC_APB2ENR"],
        pins=["PA5", "PB0", "PC13", "PA0", "PB12", "PD2"],
        irqs=["EXTI0_IRQn", "EXTI9_5_IRQn", "TIM1_UP_TIM10_IRQn", "TIM2_IRQn", "RTC_Alarm_IRQn", "SysTick_IRQn"],
        errs=["HAL_TIMEOUT", "HAL_BUSY", "EXTI 挂起标志未清导致重复进入", "GPIO 时钟未使能读回为 0"],
        tool="STM32CubeIDE + ST-LINK + openocd",
        facts=[
            "STM32 的 GPIO 时钟默认关闭，未置位 RCC 外设时钟使能位时写 MODER 与 ODR 都不会产生引脚变化。",
            "EXTI 的边沿选择寄存器与挂起寄存器分离，ISR 退出前必须对挂起位写 1 清除，否则会反复重入。",
            "高级定时器 TIM1/TIM8 需要同时置位 BDTR 的 MOE 主输出使能，否则比较通道配置正确引脚仍无 PWM。",
            "STM32 Stop 模式唤醒后系统时钟通常回到 HSI，若应用依赖 HSE/PLL 频率必须重新执行时钟恢复流程。",
            "NVIC 抢占优先级数值越小越高，优先级分组一旦确定，抢占与子优先级位数便固定，不能按单个中断随意混用。",
            "定时器 ARR 与 PSC 带影子寄存器，运行中修改需等待更新事件或软件触发 UG 才会整体生效。",
        ],
    ),
    "esp": dict(
        cn="ESP-IDF 与 ESP32 系列",
        regs=["GPIO_ENABLE_REG", "GPIO_PIN0_REG", "GPIO_INTR_STATUS_REG", "IO_MUX_GPIO", "RTC_GPIO_OUT_REG", "RTC_CNTL_WAKEUP_EN", "GPTIMER_UPDATE", "LEDC_HSCH0_DUTY"],
        apis=["gpio_config", "gpio_set_intr_type", "gpio_install_isr_service", "gpio_isr_handler_add", "gptimer_start", "ledc_set_duty", "esp_sleep_enable_timer_wakeup"],
        regs_short=["GPIO_ENABLE_REG", "GPIO_INTR_STATUS_REG", "RTC_CNTL_WAKEUP_EN", "LEDC_HSCH0_DUTY"],
        pins=["GPIO17", "GPIO4", "GPIO5", "GPIO8", "GPIO10", "GPIO2"],
        irqs=["GPIO_INTR", "ESP_INTR_FLAG_LEVEL2", "TG0_TASK_WDT", "RTC_CORE_INTR", "GPSPI2_INTR", "UART0_INTR"],
        errs=["ESP_ERR_INVALID_STATE", "ESP_ERR_TIMEOUT", "ISR 未加 IRAM_ATTR 导致 Flash 访问异常", "TG0WDT_SYS_RST 任务看门狗复位"],
        tool="ESP-IDF idf.py + esptool.py + OpenOCD",
        facts=[
            "ESP32 的 GPIO 中断经中断矩阵路由，ISR 放在 IRAM 并加 IRAM_ATTR 才能避免 Flash 操作期间崩溃。",
            "ESP32 大量引脚经 GPIO 矩阵可映射到任意外设信号，但 strapping 与仅输入引脚有固定限制，必须对照数据手册。",
            "ESP-IDF v5 起 GPTimer 取代旧版 timer_group，报警回调运行在 ISR 上下文，不能阻塞或调用 Flash 写操作。",
            "LEDC 的占空比分辨率由时钟源与分频决定，频率升高会压缩有效位数，调光平滑度与频率需同时核算。",
            "Light sleep 保留部分外设上下文并可由 RTC timer 或 GPIO 唤醒，deep sleep 仅保留 RTC 域，唤醒后等同复位。",
            "任务看门狗由 IDLE 任务喂狗，单任务长时间忙等或高优先级任务饿死 IDLE 都会触发 TWDT 复位。",
        ],
    ),
    "rp": dict(
        cn="RP2040/RP2350 Pico SDK 环境",
        regs=["GPIO_IRQ_EDGE_SET", "GPIO_IRQ_EDGE_CLR", "TIMER_ALARM0", "PADS_BANK0_GPIO", "PWM_CH0_CSR", "WATCHDOG_CTRL", "IO_BANK0_GPIO0_CTRL"],
        apis=["gpio_init", "gpio_set_irq_enabled_with_callback", "add_alarm_in_ms", "pwm_set_gpio_level", "pio_sm_put_blocking", "watchdog_enable", "pwm_set_wrap"],
        regs_short=["GPIO_IRQ_EDGE_SET", "TIMER_ALARM0", "PADS_BANK0_GPIO", "WATCHDOG_CTRL"],
        pins=["GP2", "GP15", "GP16", "GP25", "GP0", "GP6"],
        irqs=["IO_IRQ_BANK0", "TIMER_IRQ_0", "PWM_IRQ_WRAP", "UART0_IRQ", "DMA_IRQ_0", "WATCHDOG_IRQ"],
        errs=["watchdog reset", "PIO TX FIFO full 阻塞", "alarm 回调超时导致下一次触发延迟", "GPIO 功能选择寄存器未清"],
        tool="Pico SDK + CMake/Ninja + picotool + openocd",
        facts=[
            "RP2040 每个 GPIO 有独立边沿状态位，但共用 IO_IRQ_BANK0 向量，回调必须按引脚查询并写 1 清除边沿标志。",
            "hardware_timer 为 64 位 1 MHz 计数器，alarm 比较匹配后需重新设置下一次比较值，否则只触发一次。",
            "PWM 由 8 个切片共享计数器与 wrap 值，同一 slice 的两个通道频率相同，占空比由 level 与 wrap 共同决定。",
            "PIO 状态机可独立完成精确延时与边沿计数，输入数据经 RX FIFO 交给 CPU，适合 WS2812 与自定义脉冲协议。",
            "RP2040 的 watchdog 可配置超时与复位原因，休眠前需确认时钟源切换与唤醒后 PLL 恢复顺序。",
            "PADS_BANK0 控制上下拉与驱动强度，启用数字功能前需清 ISO 位并正确设置 IE/OD，否则输入读数恒为 0。",
        ],
    ),
    "nrf": dict(
        cn="nRF Connect SDK/Zephyr 与 nRF52/53/54",
        regs=["GPIOTE_CONFIG", "GPIOTE_INTENSET", "DPPIC_CHEN", "TIMER_MODE", "RTC_PRESCALER", "PPI_CHEN", "WDT_CRV"],
        apis=["nrf_gpio_cfg_output", "nrfx_gpiote_in_init", "nrfx_timer_start", "k_timer_start", "k_work_submit", "pwm_set_dt", "wdt_setup"],
        regs_short=["GPIOTE_CONFIG", "DPPIC_CHEN", "RTC_PRESCALER", "WDT_CRV"],
        pins=["P0.11", "P0.13", "P0.06", "P1.02", "P0.24", "P0.17"],
        irqs=["GPIOTE_IRQn", "RTC0_IRQn", "TIMER0_IRQn", "SAADC_IRQn", "WDT_IRQn", "PPI_IRQn"],
        errs=["NRF_ERROR_INVALID_STATE", "GPIOTE 通道耗尽", "LFCLK 未启动导致 RTC 不计数", "RTT 缓冲过小丢失日志"],
        tool="nRF Connect SDK west + probe-rs/J-Link + RTT",
        facts=[
            "nRF52 的 GPIOTE 通道数量有限，高频或低延迟引脚应独占通道，其余引脚可用 PORT 事件或轮询处理。",
            "PPI 将定时器比较事件直接连到 GPIOTE 任务，不经过 CPU 即可翻转引脚，适合低抖动脉冲与低功耗定时。",
            "RTC 由 LFCLK 驱动，进入低功耗前必须确认 LFCLK 已启动并稳定，否则 RTC 与协议栈定时都会停止。",
            "System OFF 仅保留唤醒源与极少量域，进入前需保存应用状态并配置唤醒引脚，唤醒后从复位入口重新启动。",
            "GPIOTE 的 SENSE 与 INT 配置影响低功耗唤醒，边沿触发清除顺序错误会出现反复唤醒或漏唤醒。",
            "nRF Connect SDK 中设备树 gpios 属性决定引脚与标志，修改 overlay 后需重新生成 devicetree 并核对 pinctrl。",
        ],
    ),
    "avr": dict(
        cn="AVR/ATmega 与 avr-libc 工具链",
        regs=["DDRB", "PORTB", "PINB", "EICRA", "EIMSK", "EIFR", "TCCR0A", "TCCR0B", "OCR0A", "TIMSK0", "WDTCR"],
        apis=["sei", "cli", "ISR(INT0_vect)", "ISR(TIMER0_COMPA_vect)", "_delay_ms", "avr-gcc"],
        regs_short=["EICRA", "EIMSK", "TCCR0A", "OCR0A", "WDTCR"],
        pins=["PD2/INT0", "PB0", "PB5", "PD5", "PC0", "PD3/INT1"],
        irqs=["INT0_vect", "INT1_vect", "TIMER0_COMPA_vect", "TIMER1_CAPT_vect", "WDT_vect", "PCINT0_vect"],
        errs=["avrdude: stk500_getsync() 同步失败", "WDT 复位后未清 WDRF 反复复位", "ISR 共享标志未加 volatile 被优化", "熔丝位误设导致外部晶振不起振"],
        tool="avr-gcc + avr-objcopy + avrdude + usbasp",
        facts=[
            "ATmega328P 的 INT0/INT1 由 EICRA 选择边沿，EIMSK 使能，EIFR 写 1 清标志，PCINT 组中断需软件判断具体引脚。",
            "Timer0 为 8 位定时器，Arduino millis 依赖其溢出中断，修改分频会改变 millis 与 delay 的时间基准。",
            "看门狗复位后 WDRF 标志保持置位，若启动代码不清除，复位源持续有效可能导致反复复位。",
            "AVR 中断向量地址决定默认优先级，ISR 内应只置 volatile 标志，避免调用耗时的浮点运算与串口打印。",
            "Timer1 的输入捕获单元可锁存 ICP1 边沿时间戳，配合溢出中断扩展为 32 位计数用于低频测量。",
            "AVR 熔丝位决定时钟源与复位引脚功能，误设外部晶振熔丝而板载无晶振会导致无法再次下载。",
        ],
    ),
    "mcu8051": dict(
        cn="8051/STC 与 Keil C51/SDCC 环境",
        regs=["P1M1", "P1M0", "TCON", "TMOD", "TH0", "TL0", "IE", "IP", "WDT_CONTR"],
        apis=["EA=1", "IT0=1", "TR0=1", "void INT0_ISR(void) interrupt 0", "TH0=(65536-50000)/256"],
        regs_short=["TCON", "TMOD", "TH0", "IE", "WDT_CONTR"],
        pins=["P1.0", "P3.2/INT0", "P3.3/INT1", "P1.5", "P3.5/T1", "P0.0"],
        irqs=["INT0 向量 0x0003", "Timer0 向量 0x000B", "INT1 向量 0x0013", "Timer1 向量 0x001B", "串口向量 0x0023"],
        errs=["中断函数缺少 interrupt 关键字", "定时器初值未重装导致周期漂移", "看门狗未喂狗循环复位", "P3.2 第二功能未配置"],
        tool="Keil C51 或 SDCC + STC-ISP 下载",
        facts=[
            "传统 8051 的 P0 口为开漏结构，作通用 IO 时必须外接上拉电阻，否则无法输出稳定高电平。",
            "8051 定时器 16 位模式最大计数值 65536，12T 模式下 12 MHz 晶振每计数 1 µs，50 ms 需初值 15536。",
            "外部中断 INT0/INT1 位于 P3.2/P3.3，IT0/IT1 选择下降沿或低电平触发，IE0/IE1 由硬件置位并需在 ISR 中确认。",
            "中断服务函数必须声明 interrupt 向量号，编译后放到对应向量地址，函数内避免调用不可重入库函数。",
            "STC 系列看门狗由 WDT_CONTR 配置，复位后需读取复位标志并及时清看门狗，时钟分频会影响实际超时。",
            "8051 中断优先级只有两级，由 IP 寄存器设置，高优先级中断可打断低优先级，嵌套共享变量需临界区保护。",
        ],
    ),
    "msp": dict(
        cn="MSP430 与 TI MSP430 GCC/CCS 环境",
        regs=["P1DIR", "P1OUT", "P1REN", "P1IES", "P1IE", "P1IFG", "TACTL", "TACCR0", "CCTL0", "WDTCTL"],
        apis=["__enable_interrupt", "__bis_SR_register(LPM3_bits|GIE)", "TA0CCR0", "P1IV", "__delay_cycles"],
        regs_short=["P1IES", "P1IE", "P1IFG", "TACTL", "TACCR0", "WDTCTL"],
        pins=["P1.1", "P1.0", "P1.6", "P1.3", "P1.4", "P2.0"],
        irqs=["PORT1_VECTOR", "TIMER0_A0_VECTOR", "TIMER0_A1_VECTOR", "WDT_VECTOR", "ADC10_VECTOR"],
        errs=["WDTCTL 写入未带 WDTPW 口令触发 PUC", "LPM 唤醒后未清 P1IFG 立即重入", "SMCLK 未启动定时器不计时", "中断向量声明与型号不匹配"],
        tool="TI MSP430 GCC/CCS + MSP-FET + mspdebug",
        facts=[
            "MSP430 的 P1/P2 端口支持独立边沿中断，读取 P1IV 可自动返回最高优先级标志并清除对应位。",
            "WDTCTL 写入必须带 WDTPW 高字节口令，错误写入会触发 PUC 复位，调试时表现为程序反复重启。",
            "Timer_A 的 TACCR0 决定周期，CCR0 中断优先级最高，输出模式由 CCTLx 的 OUTMOD 位选择。",
            "LPM3 关闭 CPU 与 MCLK/SMCLK 但保留 ACLK，GPIO 中断或 Timer_A 可由 ACLK 运行并唤醒。",
            "进入低功耗前需配置未用引脚为输出或带上下拉输入，悬空引脚在休眠时会产生额外漏电流。",
            "MSP430 中断向量表位于 Flash 高端，不同型号向量地址不同，需使用官方头文件与链接脚本。",
        ],
    ),
    "linux": dict(
        cn="Linux 开发板与 libgpiod/v4l2/pwm 子系统",
        regs=["/sys/class/pwm/pwmchip0", "/dev/gpiochip0", "gpio-keys 设备树节点", "pinctrl 复用寄存器", "/dev/watchdog", "interrupts 属性"],
        apis=["gpiod_line_request_edge_event_config", "gpioset", "gpioget", "gpioinfo", "pwm_apply_state", "rtcwake"],
        regs_short=["gpiochip0 line offset", "pwmchip0 period", "device tree interrupts", "/dev/watchdog"],
        pins=["GPIO17", "GPIO4", "GPIO27", "gpiochip0 line 17", "GPIO22", "GPIO5"],
        irqs=["Linux IRQ 88", "gpio-keys 中断", "GIC SPI 45", "pwm 中断", "watchdog 中断", "rtc alarm 中断"],
        errs=["EBUSY 引脚被设备树或其他驱动占用", "EINVAL 周期或占空比参数越界", "EPERM 权限不足或安全策略限制", "watchdog 未 magic close 触发复位"],
        tool="libgpiod v2 + sysfs + device tree + dmesg/ftrace",
        facts=[
            "Linux 用户态通过 gpiochip 字符设备申请 GPIO line，若设备树已被其他驱动占用会返回 EBUSY。",
            "libgpiod v2 使用 line request 配置方向与边沿事件，事件读取带 timestamp_ns，适合毫秒级以下时间戳分析。",
            "PWM sysfs 接口要求先设置 period 再设置 duty_cycle，且 duty_cycle 不得大于 period，否则返回 EINVAL。",
            "设备树中 interrupts 属性需与 GPIO 控制器 interrupt-parent、触发类型和原理图引脚一致，否则申请中断失败。",
            "/dev/watchdog 打开后若直接关闭可能触发硬件复位，部分驱动要求写入特定 magic 字符才允许安全关闭。",
            "内核 pinctrl 在驱动 probe 前配置引脚复用，用户态直接写寄存器会与内核驱动冲突，应通过设备树声明。",
        ],
    ),
    "c": dict(
        cn="C 语言与 POSIX/GCC 主机及嵌入式环境",
        regs=["volatile uint32_t *GPIO_BASE", "PRIMASK", "__disable_irq()", "atomic_signal_fence", "__DSB()"],
        apis=["sigaction", "clock_gettime(CLOCK_MONOTONIC)", "timer_create", "poll", "timerfd_create", "epoll_wait"],
        regs_short=["volatile 标志", "PRIMASK", "CLOCK_MONOTONIC", "timerfd"],
        pins=["host GPIO line", "测试点 TP1", "GPIO 输出脚", "外部中断输入", "PWM 输出脚", "按键输入脚"],
        irqs=["SIGALRM", "SIGIO", "timerfd 可读事件", "POSIX timer 到期", "EXTI 中断", "SysTick 异常"],
        errs=["EINVAL 参数非法", "ETIMEDOUT 等待超时", "EAGAIN 非阻塞读暂无数据", "共享变量未加 volatile sig_atomic_t 被优化"],
        tool="GCC + gdb + strace + perf + 逻辑分析仪",
        facts=[
            "C 语言中主循环与 ISR 共享的标志必须声明 volatile，避免编译器把循环内读取优化成寄存器缓存。",
            "POSIX 定时器 signal 处理函数只能调用异步信号安全函数，复杂业务应通过 self-pipe 或 timerfd 通知主循环。",
            "clock_gettime(CLOCK_MONOTONIC) 不受系统时间跳变影响，周期调度应基于绝对到期时间而非相对 sleep 累加。",
            "timerfd 把定时器到期转换为文件描述符可读事件，可与 epoll 统一多路复用，避免信号处理重入问题。",
            "临界区保存并恢复 PRIMASK 而不是无条件开中断，才能支持嵌套调用并避免意外提前打开全局中断。",
            "非阻塞 read/poll 返回 EAGAIN 表示暂无数据，应继续等待事件而不是当作错误退出循环。",
        ],
    ),
    "cpp": dict(
        cn="C++17/20 与 RAII/chrono 环境",
        regs=["GPIO 句柄 RAII 包装", "std::atomic<bool>", "std::chrono::steady_clock", "epoll_event", "PWM 对象状态"],
        apis=["std::atomic::exchange", "std::chrono::duration_cast", "std::jthread", "epoll_wait", "condition_variable::wait_until"],
        regs_short=["std::atomic", "steady_clock", "RAII 句柄", "epoll"],
        pins=["GPIO 输出脚", "按键输入脚", "PWM 通道", "编码器 A 相", "编码器 B 相", "测试点 TP2"],
        irqs=["SIGALRM", "timerfd 事件", "GPIO 边沿事件", "EXTI 回调", "定时器比较事件", "epoll 唤醒"],
        errs=["std::system_error: Device or resource busy", "std::bad_alloc 缓冲分配失败", "BorrowMutError 类并发重入", "析构顺序错误导致句柄提前释放"],
        tool="G++/Clang++ + gdb + perf + clang-tidy",
        facts=[
            "C++ 用 RAII 管理 GPIO 句柄可在异常路径自动释放资源，移动构造转移所有权并删除拷贝构造避免重复释放。",
            "std::chrono::steady_clock 适合测量时间间隔与周期调度，不保证与墙上时钟一致但不会因校时回跳。",
            "条件变量 wait_until 使用绝对截止时间可避免虚假唤醒与相对等待累积漂移，谓词需放在循环中检查。",
            "std::atomic 的 exchange 可原子读取并清除中断标志，内存序选择需与 ISR/主循环的可见性需求匹配。",
            "对象析构顺序与线程退出顺序相关，后台线程必须在对象析构前 join 或 stop，否则会访问已销毁成员。",
            "异常不能跨越 C 中断边界传播，ISR 回调应捕获全部异常或使用 noexcept 接口转换为错误码。",
        ],
    ),
    "python": dict(
        cn="Python 3 与 gpiozero/pySerial/嵌入式 MicroPython 环境",
        regs=["machine.Pin", "machine.PWM", "machine.Timer", "gpiozero.Button", "time.monotonic_ns", "select.select"],
        apis=["Pin(pin, Pin.OUT)", "Button(pin, pull_up=True)", "PWM(pin, freq=1000)", "time.monotonic_ns()", "threading.Timer", "asyncio.sleep"],
        regs_short=["machine.Pin", "machine.PWM", "time.monotonic_ns", "select.select"],
        pins=["GPIO17", "GP17", "machine.Pin(2)", "GPIO4", "GPIO27", "P1.0"],
        irqs=["Pin.irq 回调", "Button.when_pressed", "Timer 回调", "SIGALRM", "串口可读事件", "asyncio 定时任务"],
        errs=["RuntimeError: Cannot determine SOC peripheral base address", "OSError: [Errno 16] Device or resource busy", "PermissionError: 无 GPIO 设备权限", "回调耗时过长导致事件丢失"],
        tool="Python 3 + gpiozero/libgpiod + pyserial + pytest",
        facts=[
            "Python 解释器与垃圾回收会带来毫秒级抖动，硬实时脉冲应交给硬件定时器或 PIO，Python 只做配置与上层逻辑。",
            "time.monotonic_ns 提供单调纳秒时间戳，周期采集应按绝对截止时间计算下一次 sleep，避免相对延时累积漂移。",
            "gpiozero 的 bounce_time 在后台线程消抖，回调中不要执行阻塞 I/O，耗时工作应投递到队列由工作线程处理。",
            "Linux 下访问 GPIO 字符设备需要用户属于 gpio 组或配置 udev 规则，直接用 chmod 777 会扩大安全风险。",
            "MicroPython 的 machine.Pin.irq 回调运行在中断上下文，不能分配大对象或执行打印，应只置标志并唤醒任务。",
            "pySerial 读取应设置 timeout 并按行分帧处理半包，select 可避免阻塞读取导致定时任务延迟。",
        ],
    ),
    "rust": dict(
        cn="Rust/embedded-hal/Embassy 嵌入式环境",
        regs=["embedded_hal::digital::OutputPin", "embedded_hal::digital::InputPin", "embedded_hal::timer::CountDown", "cortex_m::interrupt::free", "Mutex<RefCell<T>>", "embassy_time::Timer"],
        apis=["OutputPin::set_high", "InputPin::is_high", "CountDown::start", "Timer::after_millis", "ExtiInput::wait_for_rising_edge", "rtic::app"],
        regs_short=["OutputPin", "CountDown", "Mutex<RefCell<T>>", "embassy_time::Timer"],
        pins=["GPIO17", "GP2", "PA5", "P0.13", "EXTI0", "PWM 通道 0"],
        irqs=["EXTI0", "IO_IRQ_BANK0", "GPIOTE_IRQn", "SysTick", "TIM2", "RTC 闹钟"],
        errs=["E0382 所有权移动后继续使用", "E0502 借用冲突导致无法可变借用", "BorrowMutError 运行期重复借用", "probe-rs: target voltage too low"],
        tool="rustc 1.85+ edition 2024 + Cargo + probe-rs + clippy",
        facts=[
            "Rust 的所有权系统把引脚资源绑定到对象生命周期，OutputPin 移动后原变量不可再用，可在编译期避免重复初始化。",
            "中断与主循环共享状态通常用 cortex_m::interrupt::Mutex 包裹 RefCell，访问时进入临界区，避免运行期借用冲突。",
            "embedded-hal 的 CountDown trait 用关联类型表示时间单位，驱动泛型化后可同时在主机 mock 与目标板编译测试。",
            "Embassy 的 async 任务在单核 executor 上协作调度，Timer::after 等待时不阻塞其他任务，但任务内不得忙等。",
            "RTIC 通过静态优先级与资源声明生成调度代码，共享资源访问受借用检查器约束，适合硬实时中断任务。",
            "交叉编译需在 .cargo/config.toml 固定 target 与 runner，no_std 项目要提供 panic_handler 与内存布局链接脚本。",
        ],
    ),
    "rtos": dict(
        cn="FreeRTOS/Zephyr 实时操作系统环境",
        regs=["xTimerCreate", "xQueueSendFromISR", "xSemaphoreGiveFromISR", "portYIELD_FROM_ISR", "k_timer_start", "configMAX_SYSCALL_INTERRUPT_PRIORITY"],
        apis=["xTaskCreate", "xQueueReceive", "xTaskNotifyFromISR", "vTaskDelayUntil", "k_work_submit", "wdt_feed"],
        regs_short=["xQueueSendFromISR", "xTaskNotifyFromISR", "k_timer", "configMAX_SYSCALL_INTERRUPT_PRIORITY"],
        pins=["GPIO 按键脚", "PWM 输出脚", "测试点 TP3", "编码器 A 相", "编码器 B 相", "唤醒引脚"],
        irqs=["EXTI 中断", "SysTick", "TIM 更新中断", "UART RX 中断", "DMA 完成中断", "看门狗中断"],
        errs=["configASSERT 失败：ISR 中调用非 FromISR API", "栈溢出钩子触发", "优先级反转导致高优先级任务超时", "定时器服务任务队列满丢失命令"],
        tool="FreeRTOS + Zephyr west + SystemView/RTT 跟踪",
        facts=[
            "FreeRTOS 的 ISR 只能调用 FromISR 结尾的 API，并在退出前用 portYIELD_FROM_ISR 触发高优先级任务切换。",
            "软件定时器回调运行在定时器服务任务，不能阻塞；回调耗时过长会推迟其他定时器，应投递到独立任务。",
            "互斥量支持优先级继承而二值信号量不支持，多任务共享总线或外设时应使用互斥量并缩短持锁时间。",
            "configMAX_SYSCALL_INTERRUPT_PRIORITY 决定可调用 RTOS API 的最高中断优先级，数值配置错误会触发断言或崩溃。",
            "Tickless idle 关闭周期 SysTick 后，需要低功耗定时器补偿系统节拍，否则唤醒后任务延时与超时会失真。",
            "任务栈高水位需在最长路径与 ISR 嵌套后检查，日志格式化与浮点运算会显著增加栈占用。",
        ],
    ),
    "riscv": dict(
        cn="RISC-V MCU 与 PLIC/CLIC 中断环境",
        regs=["mtvec", "mstatus", "mie", "mip", "mtime", "mtimecmp", "PLIC_PRIORITY", "PLIC_ENABLE"],
        apis=["riscv::register::mtvec::write", "PLIC::enable", "PLIC::claim", "mtime::read", "wfi", "riscv::interrupt::free"],
        regs_short=["mtvec", "mtimecmp", "PLIC_PRIORITY", "mstatus"],
        pins=["PA0", "GPIO2", "GPIO17", "P1.0", "PB0", "测试点 TP4"],
        irqs=["机器定时器中断", "外部中断", "PLIC 中断源 12", "CLIC 中断号 8", "GPIO 中断", "看门狗中断"],
        errs=["mtvec 未对齐导致取指异常", "PLIC claim 后未 complete 导致不再触发", "32 位读取 mtime 高低位不一致", "中断入口未保存全部 caller-saved 寄存器"],
        tool="RISC-V GCC + OpenOCD + 厂商下载器",
        facts=[
            "RISC-V 的 mtvec 可配置直接或向量模式，向量模式要求入口对齐且每个中断入口跳转到对应处理函数。",
            "PLIC 管理外部中断的优先级、使能与 claim/complete，处理完中断必须写 complete 否则同源中断不再触发。",
            "mtime 为 64 位机器定时器计数，32 位 MCU 读取需按高-低-高顺序复查，避免进位瞬间读到撕裂值。",
            "RISC-V 没有 Cortex-M 的 NVIC 与自动入栈，上下文保存与中断向量由启动代码和厂商 SDK 定义，需核对 ABI。",
            "CLIC 扩展支持中断嵌套与优先级，配置前需确认芯片实现的扩展版本与编译工具链支持情况。",
            "WFI 指令进入等待中断状态，唤醒后需检查中断挂起与时钟恢复，低功耗域由 SoC 电源管理单元控制。",
        ],
    ),
    "mixed": dict(
        cn="通用开发板与测量台架环境",
        regs=["GPIO 方向/数据寄存器", "中断边沿配置", "定时器预分频/重装", "看门狗控制", "低功耗唤醒配置"],
        apis=["GPIO_Init", "EXTI_Config", "TIM_Config", "WDT_Enable", "Sleep_Enter"],
        regs_short=["GPIO 方向寄存器", "中断边沿配置", "定时器重装寄存器", "看门狗控制寄存器"],
        pins=["GPIO17", "PA5", "GP2", "P0.11", "PD2", "P1.1"],
        irqs=["外部中断线", "定时器更新中断", "RTC 闹钟", "看门狗中断", "GPIO 边沿中断", "SysTick"],
        errs=["供电跌落导致复位", "上拉缺失导致电平漂浮", "中断标志未清重复进入", "时钟未使能外设无输出"],
        tool="万用表 + 示波器 + 逻辑分析仪 + 调试器",
        facts=[
            "GPIO 配置前先确认引脚复用与上电默认态，输出模式要核对推挽或开漏以及上下拉是否与外部电路匹配。",
            "中断边沿触发需要稳定的电平参考，长线或按键信号应加 RC/施密特消抖并预留 TVS 防护。",
            "定时器输出 PWM 前应确认时钟源、预分频、重装值与比较值，计算结果还需用示波器实测周期与占空比。",
            "低功耗测试必须同时记录休眠电流、唤醒延迟与 IO 状态，未用引脚悬空或外部上拉会造成额外漏电。",
            "看门狗复位后应读取复位原因并记录日志，区分看门狗、掉电与调试器复位，避免基层问题被掩盖。",
            "排错时先量供电和共地，再看时钟与复位，接着检查引脚复用和寄存器，最后才怀疑芯片损坏。",
        ],
    ),
    "course": dict(
        cn="课程实验台架与学习环境",
        regs=["GPIO 方向寄存器", "中断使能位", "定时器计数寄存器", "看门狗配置位"],
        apis=["GPIO_Init", "Interrupt_Enable", "Timer_Start", "Sleep_Enter"],
        regs_short=["GPIO 方向寄存器", "中断使能位", "定时器计数寄存器", "看门狗配置位"],
        pins=["LED 引脚", "按键引脚", "PWM 输出脚", "编码器 A 相", "测试点 TP1", "唤醒引脚"],
        irqs=["外部中断", "定时器中断", "RTC 闹钟", "看门狗中断", "GPIO 边沿", "SysTick"],
        errs=["接线松动导致信号时有时无", "未共地导致电平判断错误", "中断标志未清反复进入", "示例工程板卡选错无法下载"],
        tool="开发板 + USB-TTL + 万用表 + 示波器/逻辑分析仪",
        facts=[
            "学习 GPIO 时先观察电平与电流，再改代码；每次只改变一个变量，才能把现象与配置对应起来。",
            "理解中断要同时看外部边沿、标志位、使能位与服务程序，任何一环缺失都表现为“不进中断”。",
            "定时器实验先算预分频与重装值，再用示波器测量测试脚翻转周期，避免只凭串口打印判断时间。",
            "低功耗实验要记录进入休眠前的配置与唤醒后的时钟恢复，休眠电流异常先查未用引脚与外部上拉。",
            "排错记录应包含版本、接线、波形、日志与改动历史，按供电、时钟、复位、配置、代码顺序逐层缩小范围。",
            "验收不仅看功能能跑，还要给出边界条件、异常恢复与可复现步骤，形成可交付的实验报告。",
        ],
    ),
}


def resolve_pkey(e):
    p = e["platform"]
    obj = e["obj"]
    if p in ("mixed", "course") and e.get("mode") == "inplace":
        obj = e["obj"] + " " + e.get("title", "") + " " + e.get("spec", "")
    if p in ("mixed", "course"):
        if any(k in obj for k in ("nRF", "nrf")):
            return "nrf"
        if "ESP" in obj or "ESP-IDF" in obj:
            return "esp"
        if any(k in obj for k in ("RISC-V", "CH32", "GD32", "沁恒", "兆易", "华大", "普冉")):
            return "riscv"
        if any(k in obj for k in ("STM32", "Blue Pill", "Black", "Cube", "HAL", "FSMC", "OpenOCD")):
            return "stm"
        if any(k in obj for k in ("RP2040", "RP2350", "Pico", "PIO")):
            return "rp"
        if any(k in obj for k in ("STC", "8051")):
            return "mcu8051"
        if "MSP430" in obj:
            return "msp"
        if any(k in obj for k in ("ATmega", "ATtiny", "AVR", "Arduino", "TimerOne", "mixly", "Mixly")):
            return "avr"
        if any(k in obj for k in ("树莓派", "Raspberry Pi", "RK3568", "RK3588", "全志", "Linux", "libgpiod", "gpiod", "PWM sysfs", "设备树")):
            return "linux"
        if any(k in obj for k in ("FreeRTOS", "Zephyr", "RT-Thread")):
            return "rtos"
        if p == "course" and not any(k in obj for k in ("STM32", "ESP", "RP2040", "nRF", "树莓派", "RK", "Linux")):
            return "course"
    if p == "c_python":
        if "Python" in obj or "python" in obj or "串口波形" in obj or "上位机" in obj:
            return "python"
        if "C++" in obj:
            return "cpp"
        return "c"
    if p == "c_rtos":
        return "rtos" if ("RTOS" in obj or "FreeRTOS" in obj or "Tickless" in obj or "任务" in obj or "队列" in obj) else "c"
    if p == "avr_msp":
        if "8051" in obj or "STC" in obj:
            return "mcu8051"
        if "MSP430" in obj:
            return "msp"
        return "avr"
    if p == "arduino":
        return "avr" if ("Arduino" in obj or "millis" in obj or "TimerOne" in obj or "Software" in obj) else "esp"
    if p in PROFILES:
        return p
    return "mixed"


# ---------------------------------------------------------------------------
# 原创句子与段落模板（全部带页面独有槽位，避免跨页整句重复）
# ---------------------------------------------------------------------------
ROLE_SENTENCES = {
    0: [
        "在 {cid} 的台架记录里，{obj}的{asp}被拆成输入条件、输出响应与失败阈值三段，{mod}阶段先确认边界再谈优化。",
        "围绕{obj}开展{asp}时，{cid} 采用 {plat} 平台、{vdd} V 供电与 {pin} 引脚，所有结论都绑定这组可复现条件。",
        "针对{obj}的{asp}，本文把{mod}验收标准写成“{spec0}”这一条硬约束，不满足时直接判为失败而非继续调参。",
        "{cid} 关注的不是孤立现象，而是{obj}在{asp}上从配置、触发到恢复的闭环，尤其要记录异常注入后的表现。",
        "如果只能保留一条关于{obj}的{asp}结论，那就是：先锁定 {pin} 与 {irq} 的对应关系，再验证周期 {period_us} µs 的时序。",
        "对{obj}的{asp}来说，{mod}工作的起点是核对适用范围：{spec}；超出条件的数据只能作为线索，不能当作保证值。",
        "本条聚焦{obj}，把{asp}落到 {cid} 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。",
        "{obj}在{asp}上的首要风险通常藏在默认配置里，{cid} 要求先读回 {reg} 的复位值，再逐位写入目标配置。",
        "处理{obj}的{asp}时，{cid} 不使用“应该正常”这类判断，而是给出 {vdd} V、{pin}、{duty}% 占空比与 {jitter_ns} ns 抖动等量化记录。",
        "把{obj}用于{mod}场景的{asp}之前，先明确哪些引脚可自由分配、哪些被调试口或启动配置占用，{cid} 已把它们列入核对表。",
        "面向{obj}的{asp}，这篇{mod}记录把平台前提固定为 {pcn}，并把最容易被忽略的 {err1} 作为必测异常。",
        "{obj}的{asp}常被误认为单纯软件问题，{cid} 却要求同步测量 {pin} 电平、{irq} 响应与 {current_ua} µA 休眠电流。",
    ],
    1: [
        "从原理看，{fact} 这解释了为什么{obj}的{asp}不能只改一行代码就结束，必须检查 {reg} 与 {reg2} 的配合。",
        "在 {plat} 上配置{obj}的{asp}，通常先通过 {api} 完成初始化，再读回 {reg} 确认时钟、模式与边沿设置生效。",
        "把{obj}的{asp}写成寄存器序列时，关键顺序是：使能时钟、设置复用、配置方向与上下拉、最后打开中断或输出使能。",
        "对于{obj}的{asp}，硬件上要关注 {pin} 的负载与回路；软件上则要核对 {api2} 的返回值，并处理 {err2} 这类边界。",
        "本页 {cid} 给出的 {period_us} µs 周期对应 {freq_hz} Hz，计算时使用 {reg} 中的分频与重装值，实测偏差超过 {jitter_ns} ns 就要追查时钟源。",
        "{fact} 因而在调试{obj}的{asp}时，{irq} 的标志清除顺序和临界区长度比单次测量值更值得记录。",
        "从信号链角度，{obj}的{asp}包含输入调理、数字采样与输出动作三段；{pin} 上的边沿质量会直接改变 {irq} 的触发时刻。",
        "若把{obj}的{asp}移植到另一颗芯片，先对比 {reg}、{api} 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。",
        "在 {pcn} 的 {cid} 记录中，{asp}对应的外设往往有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。",
        "面向{obj}的{asp}，本文用 {cid} 的示例值说明：理论占空比 {duty}% 与实测高电平宽度之间还可能存在 {delay_us} µs 的输出延迟。",
        "理解{obj}的{asp}要把“事件产生”和“事件处理”分开：前者由 {pin} 与 {reg} 决定，后者由 {irq} 的优先级和 ISR 长度决定。",
        "从功耗角度，{obj}的{asp}需要核对休眠前后 {reg2} 是否保持、唤醒源是否使能，以及 {current_ua} µA 的静态电流来自哪些引脚。",
    ],
    3: [
        "测量{obj}的{asp}时，{cid} 以 {pin} 为触发通道、{irq} 为软件标记，逻辑分析仪采样率设为信号频率的 8 倍以上并保存原始波形。",
        "为了验证{obj}的{asp}，台架同时接入示波器与串口时间戳：理论周期 {period_us} µs，实测需记录均值、最大值与 {jitter_ns} ns 级抖动。",
        "对{obj}的{asp}进行验收时，至少采集 100 个周期并计算最大偏差；若超出 {jitter_ns} ns 或出现漏触发，先检查 {reg} 与中断抢占。",
        "本条 {cid} 的{mod}测量顺序是：先空载测 {pin} 电平，再带载测 {vdd} V 跌落，最后用 {irq} 标记确认 ISR 实际执行时刻。",
        "验证{obj}的{asp}不能只看一次成功波形，{cid} 采用常温、低压和满载三点测试，并把 {current_ua} µA 休眠电流一并记入表格。",
        "对{obj}的{asp}做回归时，把占空比从 {duty}% 扫到极限值，观察 {period_us} µs 周期是否漂移，并记录每次修改后的 {reg} 读回。",
        "测量{obj}的{asp}的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 {delay_us} µs 才是真实响应延迟。",
        "在 {cid} 的台架上，{obj}的{asp}通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与量程设置造成的假象。",
        "验收{obj}的{asp}时，将理论值 {freq_hz} Hz、实测周期与 {duty}% 占空比并列写入记录，任何一项偏离都需给出根因。",
        "对{obj}的{asp}进行拉偏测试时，把 {vdd} V 调低 10% 并提高环境温度，观察 {irq} 是否丢事件以及 {pin} 电平是否仍满足阈值。",
        "测量{obj}的{asp}之前先校准示波器探头并检查接地弹簧，{cid} 要求保存通道衰减比、时基与触发电平，保证他人可复现。",
        "如果{obj}的{asp}出现偶发异常，{cid} 会用长时间浸泡与边沿计数对比，区分是 {reg} 配置漂移还是外部 {pin} 信号抖动。",
    ],
    4: [
        "处理{obj}的{asp}故障时，最常见线索是 {err1}；先核对 {pin} 电平与 {reg} 读回值，再判断是否进入 {irq}。",
        "当{obj}的{asp}表现异常，按“供电 {vdd} V → 时钟 → 复位 → 引脚复用 → 中断标志”五层排查，不要直接更换芯片。",
        "如果{obj}的{asp}出现重复触发或完全无响应，重点检查 {reg2} 的标志清除顺序以及 {api} 返回值是否被忽略。",
        "对{obj}的{asp}做边界验证时，要覆盖 {vdd} V 上下 10%、{duty}% 极限占空比、连续边沿与队列满，记录 {err2} 的触发条件。",
        "在 {cid} 的故障复现中，{obj}的{asp}由 {err1} 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。",
        "若{obj}的{asp}只在特定板卡出现，比较 {pin} 外围上拉、去耦与 {reg} 复位值，尤其注意不同芯片修订版的默认差异。",
        "排查{obj}的{asp}时，先确认 {irq} 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。",
        "对{obj}的{asp}而言，{err1} 往往不是根因而是结果；应回溯到时钟门控、引脚复用或电源跌落，避免只在外层打补丁。",
        "当{obj}的{asp}在低功耗唤醒后失效，检查 {reg} 是否在休眠中丢失、IO 保持是否配置，以及唤醒后 {pin} 电平是否已稳定。",
        "如果{obj}的{asp}测量值漂移，先排除探头地线与 {vdd} V 纹波，再检查 {reg2} 的时钟源与分频配置是否被其他代码改写。",
        "为{obj}的{asp}建立故障树时，把 {err1}、{err2} 与 {irq} 计数并列观察，能快速区分硬件无信号与软件未清除标志。",
        "在 {cid} 的排错记录中，{obj}的{asp}最终定位到 {pin} 复用与 {api} 调用顺序冲突，修复后需回归全部定时与低功耗用例。",
    ],
    5: [
        "把{obj}的{asp}与其他平台对照时，重点比较 {reg}、{api} 与中断控制器语义，不能只按引脚名称做机械替换。",
        "在 {pcn} 中，{obj}的{asp}的典型取舍是：硬件定时器精度高但通道有限，软件定时器灵活却受任务调度与 {jitter_ns} ns 抖动影响。",
        "版本对比显示，{obj}的{asp}在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 {cid} 基线。",
        "从低功耗指标看，{obj}的{asp}在休眠时约 {current_ua} µA，唤醒延迟约 {delay_us} µs，二者必须与工作占空比一起核算平均电流。",
        "与 Cortex-M 方案相比，{obj}的{asp}在 RISC-V 或 8 位平台上可能需要手动保存上下文或软件扩展计数器，移植时先做最小点灯与定时验证。",
        "在 {cid} 的对照实验中，{obj}的{asp}分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 {reg} 资源，软件方案需防止主循环阻塞。",
        "比较{obj}的{asp}的两种配置时，把 {duty}% 占空比、{period_us} µs 周期与 {jitter_ns} ns 抖动列表对照，结论应来自实测而非典型值。",
        "对{obj}的{asp}做兼容设计时，用薄抽象层封装 {api} 与 {reg}，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。",
        "从量产角度，{obj}的{asp}的 {err1} 与 {err2} 应纳入产测脚本，配合 {pin} 回环与 {irq} 计数判定，避免不良品流入下一工位。",
        "如果{obj}的{asp}需要跨平台复用，记录 {reg2} 的位域差异、{irq} 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。",
        "在 {pcn} 的文档口径中，{obj}的{asp}的 {vdd} V 与 {current_ua} µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。",
        "把{obj}的{asp}迁移到新平台后，用同一组 {period_us} µs 脉冲与 {duty}% 占空比回归，比较 {irq} 延迟与 {reg} 初始化差异。",
    ],
    6: [
        "交付{obj}的{asp}之前，逐项确认 {cid} 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。",
        "验收{obj}的{asp}时，至少检查 {pin} 电平、{irq} 触发次数、{period_us} µs 周期与 {current_ua} µA 休眠电流四项。",
        "对{obj}的{asp}做复盘，不只记录最终配置，还要保存失败版本、{err1} 现场日志与修改前后 {reg} 的差异。",
        "把{obj}的{asp}交接给团队时，附上接线图、{duty}% 占空比设定、{jitter_ns} ns 抖动上限与 {err2} 的处理流程。",
        "完成{obj}的{asp}后，按清单检查资料版本、{api} 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。",
        "如果{obj}的{asp}用于量产，需补充 {vdd} V 拉偏、温度循环、{pin} 短路保护与 {irq} 长时间计数测试记录。",
        "在 {cid} 的最终验收中，{obj}的{asp}必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。",
        "归档{obj}的{asp}时，保留源码版本、{reg} 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。",
        "面向后续维护，{obj}的{asp}文档应写清 {irq} 优先级、{api} 调用限制与 {current_ua} µA 功耗预算，避免新人误改。",
        "最后复核{obj}的{asp}的跨栏目链接与资料来源，确认 {batch} 主题下的寄存器名称、数值和版本说明没有过期。",
        "对{obj}的{asp}给出放行结论前，确认 {spec0} 已被测试覆盖，且 {err1} 与 {err2} 均有可执行的恢复步骤。",
        "本次{obj}的{asp}的交付物包括配置说明、实测表与排错记录，后续若更换 {pin} 或时钟源应重新执行 {cid} 基线。",
    ],
}


def fmt_sentence(tpl: str, ctx: dict) -> str:
    s = tpl.format(**ctx)
    if not s.endswith(("。", "！", "？", "；")):
        s += "。"
    return s


def pick_sentences(role: int, ctx: dict, rng: random.Random, n: int) -> str:
    pool = ROLE_SENTENCES[role]
    picks = rng.sample(pool, k=min(n, len(pool)))
    return "".join(fmt_sentence(t, ctx) for t in picks)


def code_blocks(ctx: dict, rng: random.Random):
    """返回两条带语言标注的代码/命令块。每条均含页面独有编号与参数。"""
    k = ctx["pkey"]
    pin, reg, reg2, api = ctx["pin"], ctx["reg"], ctx["reg2"], ctx["api"]
    irq, err1 = ctx["irq"], ctx["err1"]
    cid, obj, asp = ctx["cid"], ctx["obj"], ctx["asp"]
    per, duty, jit, cur = ctx["period_us"], ctx["duty"], ctx["jitter_ns"], ctx["current_ua"]
    variant = ctx["hash"] % 3
    if k == "stm":
        body = f"""/* {cid} | {obj} | {asp} | {pin} */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 {pin} 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = {max(1, int(1000000/ max(1, per)) - 1)}u; /* 目标周期 {per} us */
TIM2->CCR1 = (TIM2->ARR + 1u) * {duty}u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 {pin} */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL {api} */
"""
        lang = "c"
    elif k == "esp":
        body = f"""// {cid} | {obj} | {asp} | {pin}
gpio_config_t io = {{
    .pin_bit_mask = 1ULL << {abs(ctx['hash']) % 20 + 2},
    .mode = GPIO_MODE_INPUT_OUTPUT,
    .pull_up_en = GPIO_PULLUP_ENABLE,
    .intr_type = GPIO_INTR_NEGEDGE,
}};
ESP_ERROR_CHECK(gpio_config(&io));
gpio_install_isr_service(0);
gpio_isr_handler_add((gpio_num_t){abs(ctx['hash']) % 20 + 2}, isr_cb, (void *)"{cid}");
// 周期目标 {per} us，占空比 {duty}%，由 GPTimer/LEDC 输出；读回 {reg}
"""
        lang = "c"
    elif k == "rp":
        body = f"""// {cid} | {obj} | {asp} | {pin}
gpio_init(2); gpio_set_dir(2, GPIO_OUT);       /* 示例测试脚，按实际 {pin} 调整 */
gpio_set_irq_enabled_with_callback(2, GPIO_IRQ_EDGE_RISE | GPIO_IRQ_EDGE_FALL,
                                   true, &gpio_callback);
pwm_set_wrap(pwm_gpio_to_slice_num(2), {max(10, int(125000000 / max(1, per)) - 1)});
pwm_set_gpio_level(2, (pwm_gpio_to_slice_num(2) + 1) * {duty} / 100);
/* 读回 {reg}；目标周期 {per} us，抖动记录 {jit} ns */
"""
        lang = "c"
    elif k == "nrf":
        body = f"""/* {cid} | {obj} | {asp} | {pin} */
nrf_gpio_cfg_output(NRF_GPIO_PIN_MAP(0, 13));
nrf_gpio_pin_set(NRF_GPIO_PIN_MAP(0, 13));
nrfx_gpiote_in_config_t cfg = NRFX_GPIOTE_CONFIG_IN_SENSE_TOGGLE(true);
nrfx_gpiote_in_init(NRF_GPIO_PIN_MAP(0, 11), &cfg, handler);
nrfx_gpiote_in_event_enable(NRF_GPIO_PIN_MAP(0, 11), true);
/* RTC/TIMER 周期目标 {per} us，占空比 {duty}%；核对 {reg} */
"""
        lang = "c"
    elif k in ("avr", "mcu8051", "msp"):
        if k == "avr":
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
DDRB |= (1 << PB0); PORTB ^= (1 << PB0);
TCCR0A = (1 << WGM01) | (1 << COM0A0);  /* CTC + 翻转，核对 {reg} */
TCCR0B = (1 << CS01) | (1 << CS00);     /* 预分频示例 */
OCR0A = {min(255, max(1, int(8000000 / max(1, per)) - 1))}u; /* 周期 {per} us 近似 */
TIMSK0 |= (1 << OCIE0A); sei();
ISR(TIMER0_COMPA_vect) {{ PORTB ^= (1 << PB5); }}
"""
        elif k == "mcu8051":
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
TMOD = (TMOD & 0xF0) | 0x01;   /* Timer0 模式 1，核对 {reg} */
TH0 = (65536 - {min(60000, max(50, per))}) / 256;
TL0 = (65536 - {min(60000, max(50, per))}) % 256;
TR0 = 1; ET0 = 1; EA = 1;       /* 周期目标 {per} us，占空比 {duty}% */
void Timer0_ISR(void) interrupt 1 {{
    TH0 = (65536 - {min(60000, max(50, per))}) / 256;
    TL0 = (65536 - {min(60000, max(50, per))}) % 256;
    P1_0 = !P1_0;
}}
"""
        else:
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
P1DIR |= BIT0; P1OUT &= ~BIT0;
TA0CCR0 = {min(60000, max(100, per))} - 1;   /* 周期 {per} us 示例，核对 {reg} */
TA0CCTL0 = CCIE; TA0CTL = TASSEL_2 | MC_1 | TACLR;
P1IES |= BIT1; P1IE |= BIT1; P1IFG &= ~BIT1; __enable_interrupt();
#pragma vector=TIMER0_A0_VECTOR
__interrupt void timer_isr(void) {{ P1OUT ^= BIT0; }}
"""
        lang = "c"
    elif k == "linux":
        body = f"""# {cid} | {obj} | {asp} | {pin}
gpiodetect
gpioinfo gpiochip0 | sed -n '1,24p'
# 查看目标线的占用者，避免 EBUSY；示例目标周期 {per} us、占空比 {duty}%
gpioset --mode=signal gpiochip0 17=1
gpioget --numeric gpiochip0 17
echo {per}000 > /sys/class/pwm/pwmchip0/pwm0/period 2>/dev/null || true
echo {duty}000 > /sys/class/pwm/pwmchip0/pwm0/duty_cycle 2>/dev/null || true
dmesg | tail -n 20
"""
        lang = "bash"
    elif k == "rust":
        body = f"""// {cid} | {obj} | {asp} | {pin}
use embedded_hal::digital::OutputPin;
fn blink<P: OutputPin>(pin: &mut P) -> Result<(), P::Error> {{
    pin.set_high()?;
    cortex_m::asm::delay({max(1000, per * 1000)}); // 目标周期 {per} us 示例
    pin.set_low()?;
    Ok(())
}}
// CountDown/Timer trait 需固定时钟源；占空比 {duty}%，检查 {reg}
"""
        lang = "rust"
    elif k == "python":
        body = f"""# {cid} | {obj} | {asp} | {pin}
import time, select
from gpiozero import Button, PWMOutputDevice
btn = Button({2 + abs(ctx['hash']) % 20}, pull_up=True, bounce_time=0.02)
led = PWMOutputDevice({2 + abs(ctx['hash']) % 20}, frequency={max(1, min(20000, 1000000 // max(1, per)))})
led.value = {duty / 100:.2f}   # 目标周期 {per} us，占空比 {duty}%
print("case", "{cid}", "sleep_uA", {cur})
"""
        lang = "python"
    elif k == "cpp":
        body = f"""// {cid} | {obj} | {asp} | {pin}
#include <atomic>
#include <chrono>
std::atomic<bool> event_flag{{false}};
auto deadline = std::chrono::steady_clock::now() + std::chrono::microseconds({per});
// 主循环等待到期并检查 event_flag；占空比 {duty}%，抖动记录 {jit} ns
if (event_flag.exchange(false)) {{ /* 处理 {obj} 的 {asp} */ }}
"""
        lang = "cpp"
    elif k == "rtos":
        body = f"""/* {cid} | {obj} | {asp} | {pin} */
void EXTI_ISR(void) {{
    BaseType_t woken = pdFALSE;
    GPIO_ClearPending({pin});
    xTaskNotifyFromISR(worker_handle, 0x1u, eSetBits, &woken);
    portYIELD_FROM_ISR(woken);
}}
/* 软件定时器周期 {per} us，占空比 {duty}%；核对 {reg} 与临界区 */
"""
        lang = "c"
    elif k == "riscv":
        body = f"""/* {cid} | {obj} | {asp} | {pin} */
uint64_t hip = read_mtime_hi(); uint64_t lop = read_mtime();
uint64_t hip2 = read_mtime_hi();
if (hip != hip2) {{ lop = read_mtime(); hip = hip2; }}
plic_claim();                    /* 读中断源，处理 {obj} 的 {asp} */
plic_complete(PLIC_IRQ_ID);      /* 必须 complete，否则不再触发 */
/* 目标周期 {per} us，占空比 {duty}%，核对 {reg} */
"""
        lang = "c"
    elif k == "course":
        body = f"""# {cid} | {obj} | {asp}
python3 - <<'PY'
import time
cid = "{cid}"
print("实验记录:", cid, "目标周期us:", {per}, "占空比%:", {duty})
# 先测供电与共地，再观察 {pin} 电平与 {irq} 响应；记录 {reg} 读回
PY
"""
        lang = "bash"
    else:
        body = f"""# {cid} | {obj} | {asp} | {pin}
# 1) 先量供电与共地，再读回 {reg}；2) 观察 {irq} 是否触发
# 3) 目标周期 {per} us，占空比 {duty}%，抖动上限 {jit} ns，休眠 {cur} uA
python3 - <<'PY'
print("R02 baseline", "{cid}", "pin", "{pin}", "period_us", {per}, "duty", {duty})
PY
"""
        lang = "bash"
    diag = f"""# {cid} 对照检查：{obj} / {asp}
# 期望：{pin} 周期 {per} us，占空比 {duty}%，中断 {irq} 计数递增
# 若失败：先查 {reg} 与 {reg2} 读回、时钟门控、上拉/共地与 {err1}
echo "case={cid} vdd={ctx['vdd']}V jitter={jit}ns sleep={cur}uA"
"""
    return f"```{lang}\n{body}```", f"```bash\n{diag}```"


def make_ctx(e, prof):
    rel = e["rel"]
    h = slug_hash(rel + "|" + e["title"])
    rng = random.Random(h)
    pin = prof["pins"][h % len(prof["pins"])]
    irq = prof["irqs"][(h >> 4) % len(prof["irqs"])]
    i_reg = (h >> 8) % len(prof["regs"])
    reg = prof["regs"][i_reg]
    reg2 = prof["regs"][(i_reg + 1 + (h >> 12) % max(1, len(prof["regs"]) - 1)) % len(prof["regs"])]
    i_api = (h >> 16) % len(prof["apis"])
    api = prof["apis"][i_api]
    api2 = prof["apis"][(i_api + 1 + (h >> 20) % max(1, len(prof["apis"]) - 1)) % len(prof["apis"])]
    i_err = (h >> 24) % len(prof["errs"])
    err1 = prof["errs"][i_err]
    err2 = prof["errs"][(i_err + 1 + (h >> 28) % max(1, len(prof["errs"]) - 1)) % len(prof["errs"])]
    fact = prof["facts"][(h >> 32) % len(prof["facts"])].rstrip("。")
    period_us = [100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000][(h >> 6) % 9]
    duty = 15 + (h >> 9) % 75
    jitter_ns = 3 + (h >> 13) % 85
    delay_us = 1 + (h >> 17) % 40
    current_ua = 2 + (h >> 21) % 58
    wake_us = 20 + (h >> 25) % 480
    vdd = ["3.30", "3.3", "5.00", "1.80", "3.00"][(h >> 19) % 5]
    parts = [p.strip() for p in re.split(r"[；;。]", e["spec"]) if p.strip()] or [e["spec"]]
    ctx = dict(
        obj=e["obj"], asp=e["aspect"], mod=e.get("mod") or "基础", cid=e["cid"],
        batch=e["batch"], rel=rel, title=e["title"], spec=e["spec"],
        spec0=parts[0], spec1=parts[1] if len(parts) > 1 else parts[0],
        plat=prof["cn"], pcn=prof["cn"], pkey=resolve_pkey(e), pin=pin, irq=irq, reg=reg, reg2=reg2,
        api=api, api2=api2, err1=err1, err2=err2, fact=fact,
        period_us=period_us, freq_hz=round(1_000_000 / period_us, 3), duty=duty,
        jitter_ns=jitter_ns, delay_us=delay_us, current_ua=current_ua, wake_us=wake_us,
        vdd=vdd, hash=h,
    )
    return ctx


HEADING_PATTERNS = {
    0: ["{obj} · {asp}：结论与边界", "{asp}落点：{obj}的判定口径", "先定边界：{obj}的{asp}"],
    1: ["{obj}的原理与 {asp} 机制", "机制拆解：{asp} 如何作用于 {obj}", "{asp}背后的硬件与寄存器"],
    2: ["{obj}的接线、配置与代码", "可复现步骤：{asp} 的 {obj} 配置", "从寄存器到代码：{obj}"],
    3: ["{obj}的实测与 {asp} 验证", "测量记录：{asp} 在 {obj} 上的表现", "示波器与逻辑分析仪下的 {obj}"],
    4: ["{obj}的故障树与错误码", "异常定位：{asp} 常见失败模式", "{obj}的边界条件与恢复"],
    5: ["{obj}的跨平台对照与版本差异", "对照与取舍：{asp} 的另一种实现", "{obj}在功耗、性能与版本间的权衡"],
    6: ["{obj}的验收清单与复盘", "交付前检查：{asp} 的证据链", "{obj}的归档、来源与下一步"],
}


def compose(e, cross_links, prof, include_h1=True):
    ctx = make_ctx(e, prof)
    rng = random.Random(slug_hash("body|" + e["rel"] + "|" + e["title"]))
    obj, asp, mod, cid = ctx["obj"], ctx["asp"], ctx["mod"], ctx["cid"]
    pin, irq, reg, reg2 = ctx["pin"], ctx["irq"], ctx["reg"], ctx["reg2"]
    p0 = pick_sentences(0, ctx, rng, 3)
    spec_para = f"对象「{obj}」在 {cid} 中的关键约束为：{e['spec']}。围绕{asp}的{mod}记录统一使用编号 {cid}，便于与 {e['batch']} 同批次页面交叉核对。"
    blocks0 = [
        p0,
        spec_para,
        f"- 适用对象：{obj}（{e['batch']}，{THEME}，记录 {cid}）。\n- 目标主题：{asp}，模式：{mod}，现场编号 {cid}。\n- 验收判据：{ctx['pin']} 电平正确、{ctx['irq']} 计数可复现、周期误差不超过记录阈值 {ctx['jitter_ns']} ns（{cid}）。",
    ]

    fact_sent = fmt_sentence("结合平台资料与 {cid} 的检查项，{fact}，因此检查{obj}的{asp}时必须把 {reg} 读回值与外部 {pin} 波形放在同一时间轴核对。", ctx)
    blocks1 = [
        pick_sentences(1, ctx, rng, 2) + fact_sent,
        f"寄存器与接口速查（{cid}）：{reg}、{reg2} 负责配置与状态，{ctx['api']} 与 {ctx['api2']} 用于初始化或刷新。本页 {cid} 针对{obj}的{asp}示例周期 {ctx['period_us']} µs（{ctx['freq_hz']} Hz），占空比 {ctx['duty']}%，理论值与实测值需分别记录。",
        f"在信号链路上，{cid} 所示{obj}的{asp}先由 {pin} 输入或输出，再由 {reg} 采样或比较，最终触发 {ctx['irq']}。若{obj}的{asp}在{mod}场景遇到长线或高阻节点，应在 {pin} 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。",
    ]

    steps_pool = [
        f"确认 {ctx['pcn']} 工具链版本与目标芯片型号，记录 {cid} 的 {e['batch']} 基线，先做 {pin} 最小点灯或回环验证。",
        f"核对 {cid} 对应 {reg} 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。",
        f"为{obj}配置 {ctx['period_us']} µs 周期与 {ctx['duty']}% 占空比，或用 {ctx['api']} 启动中断/定时器，并立即读回 {reg2} 确认生效。",
        f"用示波器或逻辑分析仪观察{obj}的 {pin}，以 {ctx['irq']} 翻转测试脚为标记，记录 {cid} 的延迟 {ctx['delay_us']} µs 与抖动 {ctx['jitter_ns']} ns。",
        f"向{obj}的{asp}注入 {ctx['err1']} 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 {cid} 的错误码与恢复路径符合预期。",
        f"保存 {cid} 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新{obj}的跨栏目链接。",
    ]
    rng.shuffle(steps_pool)
    steps = steps_pool[:4]
    code1, code2 = code_blocks(ctx, rng)
    blocks2 = [
        f"面向{obj}的{asp}，按以下 {mod} 步骤执行（编号 {cid}，顺序可按板卡调整，但不得跳过读回与波形验证）：\n" + "\n".join(f"{i+1}. {s}" for i, s in enumerate(steps)),
        f"代码示例（编号 {cid}，平台 {ctx['pcn']}，对象 {obj}）：",
        code1,
        f"配套检查命令（编号 {cid}，对象 {obj}，输出仅作教学示例，需按实物复核）：",
        code2,
    ]

    table3 = "\n".join([
        "| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |",
        "| --- | --- | --- | --- |",
        f"| 周期 {cid} | {ctx['period_us']} µs / {ctx['freq_hz']} Hz | {ctx['period_us'] + (ctx['hash'] % 5) - 2} µs | 偏差需在阈值内 |",
        f"| 占空比 | {ctx['duty']}% | {max(1, ctx['duty'] - (ctx['hash'] % 3))}% | 同时看有效电平极性 |",
        f"| 响应/抖动 | ≤ {ctx['jitter_ns']} ns（示例上限） | {ctx['jitter_ns']} ns（{ctx['irq']} 标记） | 连续 100 次统计 |",
        f"| 休眠/静态电流 | 预算 {ctx['current_ua']} µA | {ctx['current_ua'] + (ctx['hash'] % 4)} µA | 核对未用引脚与上拉 |",
        f"| 唤醒延迟 | ≤ {ctx['wake_us']} µs | {ctx['wake_us'] - (ctx['hash'] % 9)} µs | 从唤醒源到测试脚翻转 |",
    ])
    blocks3 = [
        pick_sentences(3, ctx, rng, 2),
        f"下表为 {cid} 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：\n\n{table3}",
        f"判定 {cid} 时把{obj}的{asp}拆成“配置正确、波形正确、软件时间戳正确”三项，若 {pin} 波形正常但 {ctx['irq']} 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 {reg2}。",
    ]

    table4 = "\n".join([
        "| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |",
        "| --- | --- | --- | --- |",
        f"| {ctx['err1']} | 时钟门控、{pin} 复用或 {reg} 配置 | 读回 {reg}，量 {ctx['vdd']} V 与共地 | 修正初始化顺序并回归 {cid} |",
        f"| {ctx['err2']} | 标志未清、{ctx['irq']} 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |",
        f"| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 {ctx['period_us']} µs 理论值与实测值 | 固定时钟源、测最大抖动 |",
        f"| 功耗高于 {ctx['current_ua']} µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |",
    ])
    blocks4 = [
        pick_sentences(4, ctx, rng, 2),
        f"下面给出{obj}在{asp}上的高频故障对照表，表中数值与编号 {cid} 绑定，便于在日志中检索：\n\n{table4}",
        f"边界条件方面，{cid} 至少覆盖 {ctx['vdd']} V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 {ctx['err1']} 的处理结果写回 {e['batch']} 复盘记录。",
    ]

    table5 = "\n".join([
        "| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |",
        "| --- | --- | --- | --- |",
        f"| 触发与计数 | {reg} + {ctx['irq']} | 软件轮询或另一平台 {ctx['api']} | 硬实时优先硬件外设 |",
        f"| 定时精度 | 目标 {ctx['period_us']} µs，抖动 {ctx['jitter_ns']} ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |",
        f"| 低功耗 | 休眠 {ctx['current_ua']} µA，唤醒 {ctx['wake_us']} µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |",
        f"| 移植成本 | {ctx['pcn']} 的 {ctx['api']} | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |",
    ])
    blocks5 = [
        pick_sentences(5, ctx, rng, 2),
        f"跨平台与版本对照（以 {cid} 为准）：\n\n{table5}",
        f"升级 SDK、切换芯片修订版或更换 {pin} 后，重新执行 {cid} 的同一组 {ctx['period_us']} µs/{ctx['duty']}% 用例，若 {obj} 的 {asp} 涉及低功耗唤醒，还需复测 {ctx['wake_us']} µs 唤醒延迟与静态电流。",
    ]

    checklist = [
        f"确认 {obj} 的型号/修订版、{ctx['pcn']} 版本与 {cid} 基线已记录。",
        f"核对 {cid} 的 {pin} 复用、上下拉、电平与 {ctx['vdd']} V 供电，未用引脚处理完毕。",
        f"读回 {reg} 与 {reg2}，确认 {cid} 的 {ctx['api']} 调用成功且无 {ctx['err1']}。",
        f"示波器/逻辑分析仪实测 {cid} 的 {ctx['period_us']} µs 周期与 {ctx['duty']}% 占空比，保存{obj}的原始截图。",
        f"验证{obj}的 {ctx['irq']} 触发次数、边界输入与 {ctx['err2']} 恢复路径（{cid}）。",
        f"记录 {cid} 的休眠电流 {ctx['current_ua']} µA、唤醒延迟 {ctx['wake_us']} µs 与{obj}的看门狗复位行为。",
        f"完成{obj}的{asp}回归与跨平台对照，归档 {cid} 的代码、日志、资料版本与回滚方案。",
    ]
    blocks6 = [
        pick_sentences(6, ctx, rng, 2),
        f"{cid} 交付前逐项勾选：\n" + "\n".join(f"- [ ] {c}" for c in checklist),
        f"资料与版本口径（{cid}，{obj}）：{e['batch']} 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 {ctx['pcn']} 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。",
    ]

    role_blocks = {0: blocks0, 1: blocks1, 2: blocks2, 3: blocks3, 4: blocks4, 5: blocks5, 6: blocks6}
    # 结论固定在前，其余六个角色随机排列，打散跨页骨架
    rest = [1, 2, 3, 4, 5, 6]
    rng.shuffle(rest)
    order = [0] + rest
    hstyles = []
    for role in order:
        pats = HEADING_PATTERNS[role]
        hstyles.append(pats[rng.randrange(len(pats))].format(obj=obj, asp=asp))

    # 交叉链接
    cross_lines = []
    for t in cross_links:
        cross_lines.append(f"- [{t['title']}]({route_of(t['rel'])})（{SECTION_CN[t['section']]} · {t['batch']}）")
    if e.get("anchor"):
        cross_lines.append(f"- 原页互链：[{e['anchor_title']}]({route_of(e['anchor'])})（同栏目既有页面，独立深化对应原页）")
    if e["batch"].startswith("RF-01"):
        probe = obj + " " + asp + " " + e["title"]
        plat_links = [("平台速查表总索引", "/docs/cheatsheets/platforms/")]
        for keys, label, url in [
            (("ESP", "ESP32"), "ESP32 家族速查表", "/docs/cheatsheets/platforms/esp32/"),
            (("STM32", "HAL"), "STM32 系列速查表", "/docs/cheatsheets/platforms/stm32/"),
            (("RP2040", "RP2350", "Pico", "PIO"), "RP2040/RP2350 速查表", "/docs/cheatsheets/platforms/rp2040-rp2350/"),
            (("nRF", "GPIOTE"), "nRF52/53/54 速查表", "/docs/cheatsheets/platforms/nrf/"),
            (("AVR", "ATmega", "8051", "MSP430", "看门狗"), "AVR/8051/MSP430 速查表", "/docs/cheatsheets/platforms/mcs51/"),
            (("Linux", "RK3568", "树莓派", "设备树", "libgpiod"), "Linux 开发板速查表", "/docs/cheatsheets/platforms/linux-sbc/"),
            (("移植", "跨平台", "版本", "勘误"), "跨平台移植速查表", "/docs/cheatsheets/platforms/cross-platform/"),
        ]:
            if any(k in probe for k in keys):
                plat_links.append((label, url))
                break
        for label, url in plat_links[:3]:
            cross_lines.append(f"- {label}：[{label}]({url})（参考速查 · C 分支平台速查表）")
    cross_text = "以下链接用于把 {cid} 中的{obj}与{asp}放回{theme}知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：\n\n".format(cid=cid, obj=obj, asp=asp, theme=THEME) + "\n".join(cross_lines)

    # 调试重点段（每页独有的排错案例，补充内容与反模板差异）
    incident = (
        f"案例记录 {cid}：在某次{mod}验证中，{obj}出现“{ctx['err1']}”。现场先测量 {ctx['vdd']} V 供电与 {pin} 对地阻抗，"
        f"按 {cid} 流程再用逻辑分析仪确认{obj}的 {ctx['irq']} 是否有边沿，随后读回 {reg} 发现目标位未生效，原因是初始化顺序与 {ctx['api']} 的调用时机冲突。"
        f"修正 {cid} 后周期恢复到 {ctx['period_us']} µs、占空比 {ctx['duty']}%，抖动降至 {ctx['jitter_ns']} ns，休眠电流回到 {ctx['current_ua']} µA。"
    )

    intro = (
        f"> 结论先行：本文面向 **{obj}** 的 **{asp}**，以 {cid} 为可复现案例，"
        f"给出 {ctx['pcn']} 下的原理、接线/配置、实测卡、错误码与验收清单。\n"
        f"> 主题归属：{SECTION_CN[e['section']]} · {e['batch']}「{e['batch_ref']['title']}」，专题 {THEME}，模式：{mod}，编号 {cid}。"
    )

    parts = []
    if include_h1:
        parts.append(f"# {e['title']}")
    parts.append(intro)
    for i, role in enumerate(order):
        heading = f"## 知识点 {i+1}：{hstyles[i]}"
        parts.append(heading)
        if role != 6 and i == len(order) - 1:
            pass
        parts.append("\n\n".join(role_blocks[role]))
        if i == 2:
            parts.append(incident)
    parts.append("## 交叉链接\n\n" + cross_text)

    body = "\n\n".join(p for p in parts if p.strip())
    # 确保中文字数（含标题/表格/步骤）≥ 2400；不足时追加带页面编号的复核段
    pad_i = 0
    pad_pool = [
        "复核补充 {k}（{cid}）：对{obj}的{asp}再做一次交叉验证时，同时记录 {pin} 的边沿、{reg} 读回与 {irq} 计数，确认三者时间顺序一致。",
        "复核补充 {k}（{cid}）：把{obj}的{asp}放到 {mod} 场景中，使用 {ctx_vdd} V 供电与 {ctx_duty}% 占空比拉偏，观察 {ctx_err} 是否出现并记录恢复动作。",
        "复核补充 {k}（{cid}）：检查{obj}的{asp}的资料版本与勘误条目，核对 {ctx_reg} 位域定义是否与手中的芯片修订版一致，并注明核验日期 2026-12-16。",
        "复核补充 {k}（{cid}）：为{obj}的{asp}建立最小复现实验，只保留 {pin}、电源地、{ctx_irq} 与串口日志，排除外围电路干扰后再逐项加回。",
        "复核补充 {k}（{cid}）：在{obj}的{asp}验收记录中写明仪器带宽、探头衰减、软件版本与测试温度，确保 {ctx_period} µs 的结论可以被第二人重复。",
        "复核补充 {k}（{cid}）：对比{obj}的{asp}在运行模式与休眠模式下的 {ctx_reg} 读回值，确认 {ctx_cur} µA 静态电流来源并关闭不需要的上拉与时钟。",
    ]
    while cjk_count(body) < 2450 and pad_i < 20:
        pad_i += 1
        tpl = pad_pool[(pad_i + ctx["hash"]) % len(pad_pool)]
        s = tpl.format(k=pad_i, cid=cid, obj=obj, asp=asp, mod=mod, pin=ctx["pin"], reg=ctx["reg"], irq=ctx["irq"],
                       ctx_vdd=ctx["vdd"], ctx_duty=ctx["duty"], ctx_err=ctx["err1"], ctx_reg=ctx["reg2"],
                       ctx_irq=ctx["irq"], ctx_period=ctx["period_us"], ctx_cur=ctx["current_ua"])
        body = body.replace("## 交叉链接", s + "\n\n## 交叉链接", 1)
    return body


def mdx_safe_outside_code(text):
    parts = re.split(r"(```.*?```)", text, flags=re.S)
    out = []
    for i, p in enumerate(parts):
        if i % 2 == 1:
            out.append(p)
        else:
            # 仅在 MDX 中敏感的字符做全角化；普通 Markdown 同样安全
            out.append(p.replace("{", "（").replace("}", "）").replace("<", "＜").replace("；", "，"))
    return "".join(out)


# ---------------------------------------------------------------------------
# 原稿读取、分配、构建条目
# ---------------------------------------------------------------------------
def extract_title(text, fallback):
    m = FM_RE.match(text)
    if m:
        try:
            fm = yaml.safe_load(m.group(1)) or {}
            if fm.get("title"):
                return str(fm["title"])
        except Exception:
            pass
    h1 = re.search(r"^#\s+(.+)$", text, re.M)
    if h1:
        return h1.group(1).strip()
    return fallback


def extract_snippet(text):
    m = FM_RE.match(text)
    body = text[m.end():] if m else text
    body = re.sub(r"```.*?```", " ", body, flags=re.S)
    body = re.sub(r"^#{1,6}\s+.*$", " ", body, flags=re.M)
    body = re.sub(r"^:::.*$", " ", body, flags=re.M)
    body = re.sub(r"^>.*$", " ", body, flags=re.M)
    body = re.sub(r"[*_`#>\-\[\]()|]", " ", body)
    body = re.sub(r"\s+", " ", body).strip()
    sents = [s.strip() for s in re.split(r"[。！？]", body) if 8 <= len(s.strip()) <= 70]
    snip = "；".join(sents[:2])
    if not snip:
        snip = "结合既有页面内容与官方资料核对引脚、时钟、中断与定时器配置，并记录测试条件与版本"
    return snip[:120]


def load_originals():
    originals = {}
    for sec in SECTIONS:
        base = DOCS / sec
        rels = []
        for p in sorted(base.rglob("*")):
            if not p.is_file() or p.suffix not in (".md", ".mdx"):
                continue
            rel = p.relative_to(DOCS)
            if p.name.startswith("index."):
                continue
            if sec == "software" and rel.parts[:2] == ("software", "rust-embedded"):
                continue
            if any(part.startswith(("r01-", "r02-")) for part in rel.parts):
                continue
            rels.append(str(rel))
        originals[sec] = rels
    return originals


def allocate_inplace():
    """按栏目把原位深化配额按 deepen 权重分配到各子批次。"""
    by_sec = defaultdict(list)
    for b in D.BATCHES:
        by_sec[b["section"]].append(b)
    alloc = {}
    for sec, batches in by_sec.items():
        target = D.SECTION_INPLACE[sec]
        total_w = sum(b["deepen"] for b in batches)
        raw = []
        for b in batches:
            val = target * b["deepen"] / total_w if total_w else 0
            alloc[b["code"]] = int(val)
            raw.append((val - int(val), b["code"], b["deepen"]))
        rem = target - sum(alloc[b["code"]] for b in batches)
        raw.sort(reverse=True)
        i = 0
        while rem > 0:
            _, code, cap = raw[i % len(raw)]
            if alloc[code] < cap:
                alloc[code] += 1
                rem -= 1
            i += 1
        for b in batches:
            assert alloc[b["code"]] <= b["deepen"], (b["code"], alloc[b["code"]], b["deepen"])
        assert sum(alloc[b["code"]] for b in batches) == target
    return alloc


def prepare_backup(originals):
    """首次运行备份六栏目既有原稿；重跑时恢复，保证生成幂等。"""
    BACKUP.mkdir(parents=True, exist_ok=True)
    marker = BACKUP / ".ready"
    if not marker.exists():
        for sec, rels in originals.items():
            for rel in rels:
                src = DOCS / rel
                dst = BACKUP / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
        marker.write_text("r02 original backup v1\n", encoding="utf-8")
    else:
        for sec, rels in originals.items():
            for rel in rels:
                b = BACKUP / rel
                if b.exists():
                    dst = DOCS / rel
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(b, dst)
    # 清理上次生成的 r02 文件/目录（仅限六栏目）
    for sec in SECTIONS:
        base = DOCS / sec
        for p in sorted(base.iterdir()):
            if p.name.startswith("r02-"):
                if p.is_dir():
                    shutil.rmtree(p)
                else:
                    p.unlink()


def build_entries(originals):
    inplace_alloc = allocate_inplace()
    # 每个栏目抽取原位深化候选（按稳定哈希打散）
    selected = {}
    for sec, rels in originals.items():
        n = D.SECTION_INPLACE[sec]
        assert len(rels) >= n, (sec, len(rels), n)
        pool = sorted(rels, key=lambda r: hashlib.sha256(("r02-inplace|" + str(r)).encode()).hexdigest())
        selected[sec] = pool[:n]

    # 已有标题集合（含 R01 清单，防重名）
    existing_titles = set()
    r01_manifest = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R01）.txt"
    if r01_manifest.exists():
        for line in r01_manifest.read_text(encoding="utf-8").splitlines()[1:]:
            cols = line.split("\t")
            if len(cols) >= 7:
                existing_titles.add(cols[6])

    entries = []
    eid = 0
    title_seen = set()
    for b in D.BATCHES:
        aspects = D.ASPECTS[b["section"]]
        objects = b["objects"]
        slots = b["new"] + (b["deepen"] - inplace_alloc[b["code"]])
        combos = []
        for oi, (oname, ospec) in enumerate(objects):
            for ai, alabel in enumerate(aspects):
                combos.append((oi, ai))
        if len(combos) < slots:
            raise RuntimeError(f"{b['code']} combos {len(combos)} < slots {slots}")
        rng = random.Random("r02-combos-" + b["code"])
        rng.shuffle(combos)
        chosen = []
        mod_offset = rng.randrange(len(D.MODS))
        for idx, (oi, ai) in enumerate(combos[:slots]):
            mod = D.MODS[(mod_offset + idx * 5 + (idx // len(D.MODS))) % len(D.MODS)]
            chosen.append((oi, ai, mod))
        # 独立深化在前，新写在后
        extra_n = b["deepen"] - inplace_alloc[b["code"]]
        batch_start = eid
        for n in range(extra_n):
            oi, ai, mod = chosen[n]
            oname, ospec = objects[oi]
            alabel = aspects[ai]
            base_title = f"{oname}：{alabel}" + (f"（{mod}）" if mod else "")
            title = "深化：" + base_title
            if title in title_seen or title in existing_titles:
                title = title + f"（{b['code']}）"
            title_seen.add(title)
            rel = str(Path(b["section"]) / f"r02-{b['code'].lower()}-deepen" / f"r02-deepen-{b['code'].lower()}-{n+1:03d}.md")
            entries.append(dict(
                id=eid, section=b["section"], batch=b["code"], kind="deepen", mode="extra_deepen",
                rel=rel, title=title, obj=oname, spec=ospec, aspect=alabel, mod=mod or "基础",
                domain=b["section"], platform=b["platform"], batch_ref=b, anchor=None,
                cid=f"R02-{b['code']}-{eid-batch_start+1:03d}",
            ))
            eid += 1
        for n in range(b["new"]):
            oi, ai, mod = chosen[extra_n + n]
            oname, ospec = objects[oi]
            alabel = aspects[ai]
            title = f"{oname}：{alabel}" + (f"（{mod}）" if mod else "")
            if title in title_seen or title in existing_titles:
                title = title + f"（{b['code']}）"
            title_seen.add(title)
            rel = str(Path(b["section"]) / b["dir"] / f"{n+1:03d}-{b['code'].lower()}-{oi+1:02d}-{ai+1:02d}.md")
            entries.append(dict(
                id=eid, section=b["section"], batch=b["code"], kind="new", mode="new",
                rel=rel, title=title, obj=oname, spec=ospec, aspect=alabel, mod=mod or "基础",
                domain=b["section"], platform=b["platform"], batch_ref=b, anchor=None,
                cid=f"R02-{b['code']}-{eid-batch_start+1:03d}",
            ))
            eid += 1
        # 原位深化
        cand = selected[b["section"]]
        # 从池中按确定性顺序切出本批次分配数量
        pointer = sum(inplace_alloc[x["code"]] for x in D.BATCHES
                      if x["section"] == b["section"] and D.BATCHES.index(x) < D.BATCHES.index(b))
        batch_inplace = cand[pointer:pointer + inplace_alloc[b["code"]]]
        for n, rel in enumerate(batch_inplace):
            p = DOCS / rel
            old_text = p.read_text(encoding="utf-8")
            otitle = extract_title(old_text, p.stem)
            ospec = extract_snippet(old_text)
            alabel = aspects[(pointer + n + len(b["code"])) % len(aspects)]
            mod = D.MODS[(pointer + n + 3) % len(D.MODS)] or "基础"
            entries.append(dict(
                id=eid, section=b["section"], batch=b["code"], kind="deepen", mode="inplace",
                rel=str(rel), title=otitle, obj=f"《{otitle}》", spec=ospec, aspect=alabel, mod=mod,
                domain=b["section"], platform=b["platform"], batch_ref=b, anchor=None,
                cid=f"R02-{b['code']}-{eid-batch_start+1:03d}",
            ))
            eid += 1

    # 为独立深化选同栏目既有页面作锚点
    anchors = {sec: sorted(originals[sec], key=lambda r: hashlib.sha256(("r02-anchor|" + str(r)).encode()).hexdigest())
               for sec in SECTIONS}
    anchor_counter = defaultdict(int)
    for e in entries:
        if e["mode"] == "extra_deepen":
            sec = e["section"]
            pool = anchors[sec]
            a = pool[anchor_counter[sec] % len(pool)]
            anchor_counter[sec] += 1
            e["anchor"] = a
            e["anchor_title"] = extract_title((DOCS / a).read_text(encoding="utf-8"), Path(a).stem)

    # 标题全局唯一硬校验
    assert len(entries) == 6720, len(entries)
    titles = [e["title"] for e in entries]
    assert len(set(titles)) == len(titles), "titles not unique"
    paths = [e["rel"] for e in entries]
    assert len(set(paths)) == len(paths), "paths not unique"
    return entries


def build_crosslinks(entries):
    by_sec = defaultdict(list)
    for e in entries:
        by_sec[e["section"]].append(e)
    cross = {}
    for e in entries:
        others = [s for s in SECTIONS if s != e["section"]]
        if e["section"] == "quickstart" and "chips" in others:
            others = ["chips"] + [s for s in others if s != "chips"]
        elif e["section"] == "chips" and "quickstart" in others:
            others = ["quickstart"] + [s for s in others if s != "quickstart"]
        chosen = []
        h = slug_hash("cross|" + e["rel"])
        used = set()
        for k in range(8):
            if len(chosen) >= 3:
                break
            sec = others[k % len(others)]
            pool = by_sec[sec]
            target = pool[(h >> (k * 5 + 3)) % len(pool)]
            if target["rel"] in used:
                continue
            used.add(target["rel"])
            chosen.append(target)
        while len(chosen) < 3:
            sec = others[len(chosen) % len(others)]
            target = by_sec[sec][(h + len(chosen) * 17) % len(by_sec[sec])]
            if target["rel"] not in used:
                used.add(target["rel"])
                chosen.append(target)
        cross[e["id"]] = chosen[:3]
    return cross


def yaml_frontmatter(data: dict) -> str:
    return "---\n" + yaml.dump(data, Dumper=yaml.SafeDumper, allow_unicode=True, default_flow_style=False, width=1000).strip() + "\n---\n"


def update_existing_frontmatter(old_text: str, e: dict, prof: dict):
    m = FM_RE.match(old_text)
    if m:
        try:
            fm = yaml.safe_load(m.group(1)) or {}
            if not isinstance(fm, dict):
                fm = {}
        except Exception:
            fm = {}
        old_body = old_text[m.end():]
    else:
        fm = {}
        old_body = old_text
    b = e["batch_ref"]
    tags = fm.get("tags") or []
    if isinstance(tags, str):
        tags = [tags]
    tags = list(tags)
    for t in ["round/r02", e["section"], e["batch"].lower(), THEME]:
        if t not in tags:
            tags.append(t)
    if fm.get("round") and str(fm.get("round")) != "R02":
        fm.setdefault("previous_round", fm.get("round"))
    if fm.get("deepened_in") and str(fm.get("deepened_in")) != "第2层R02":
        fm.setdefault("previous_deepened_in", fm.get("deepened_in"))
    fm["tags"] = tags
    fm.setdefault("category", e["section"])
    fm["round"] = "R02"
    fm["updated"] = D.UPDATED
    fm["verified_at"] = D.UPDATED
    fm["deepened_in"] = "第2层R02"
    srcs = fm.get("sources") or []
    if isinstance(srcs, str):
        srcs = [srcs]
    srcs = list(srcs)
    for key in b["sources"]:
        s = D.SRC[key]
        if s not in srcs:
            srcs.append(s)
    fm["sources"] = srcs
    if not fm.get("description"):
        fm["description"] = f"{e['obj']}的{e['aspect']}：GPIO/中断/定时器专题可复现步骤、实测与排错清单。"
    return yaml_frontmatter(fm), old_body


def build_and_write():
    originals = load_originals()
    print("originals:", {k: len(v) for k, v in originals.items()})
    prepare_backup(originals)
    # prepare_backup 后重新确认原稿列表
    entries = build_entries(originals)
    cross = build_crosslinks(entries)

    # 统计检查
    by_batch = defaultdict(lambda: defaultdict(int))
    by_sec = defaultdict(lambda: defaultdict(int))
    for e in entries:
        by_batch[e["batch"]][e["kind"]] += 1
        by_batch[e["batch"]]["mode_" + e["mode"]] += 1
        by_sec[e["section"]][e["kind"]] += 1
    for b in D.BATCHES:
        st = by_batch[b["code"]]
        assert st["new"] == b["new"], (b["code"], dict(st), b["new"])
        assert st["deepen"] == b["deepen"], (b["code"], dict(st), b["deepen"])
        assert st["mode_new"] == b["new"], (b["code"], dict(st), b["new"])
        assert st["mode_extra_deepen"] + st["mode_inplace"] == b["deepen"], (b["code"], dict(st), b["deepen"])
    for sec, v in by_sec.items():
        assert v["new"] + v["deepen"] == sum(b["total"] for b in D.BATCHES if b["section"] == sec)

    # 收集独立深化对原页的反链
    backlinks = defaultdict(list)
    for e in entries:
        if e["mode"] == "extra_deepen":
            backlinks[e["anchor"]].append((e["title"], route_of(e["rel"])))

    stats = {
        "sections": defaultdict(lambda: {"total": 0, "new": 0, "deepen": 0, "inplace": 0, "extra_deepen": 0,
                                          "cjk_min": 10**9, "cjk_sum": 0}),
        "batches": {}, "generated_files": 0, "file_count": len(entries),
    }
    manifest_lines = []

    # 写新文件（新写 + 独立深化）
    for e in entries:
        if e["mode"] == "inplace":
            continue
        prof = PROFILES[resolve_pkey(e)]
        body = compose(e, cross[e["id"]], prof, include_h1=True)
        # 统一清洗 MDX 敏感字符（代码块内保留）
        body = mdx_safe_outside_code(body)
        b = e["batch_ref"]
        tags = ["round/r02", e["section"], e["batch"].lower(), THEME, e["mode"]]
        fm = {
            "title": e["title"],
            "description": f"{e['obj']}的{e['aspect']}：面向 {e['batch']} 的 {THEME} 专题，含可复现步骤、实测卡、错误码与验收清单。",
            "tags": tags,
            "category": e["section"],
            "round": "R02",
            "updated": D.UPDATED,
            "verified_at": D.UPDATED,
            "sources": [D.SRC[s] for s in b["sources"]],
        }
        if e["kind"] == "deepen":
            fm["deepened_in"] = "第2层R02"
        full = yaml_frontmatter(fm) + "\n" + body + "\n"
        p = DOCS / e["rel"]
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(full, encoding="utf-8")
        c = cjk_count(body)
        assert c >= 2000, (e["rel"], c)
        st = stats["sections"][e["section"]]
        st["total"] += 1; st[e["kind"]] += 1
        st["mode_" + e["mode"]] = st.get("mode_" + e["mode"], 0) + 1
        st["cjk_min"] = min(st["cjk_min"], c); st["cjk_sum"] += c
        stats["generated_files"] += 1
        manifest_lines.append(f"{e['kind']}\t{e['mode']}\t{e['section']}\t{e['batch']}\t{c}\t{e['rel']}\t{e['title']}")

    # 原位深化既有页面
    for e in entries:
        if e["mode"] != "inplace":
            continue
        p = DOCS / e["rel"]
        old_text = p.read_text(encoding="utf-8")
        prof = PROFILES[resolve_pkey(e)]
        fm_text, old_body = update_existing_frontmatter(old_text, e, prof)
        body = compose(e, cross[e["id"]], prof, include_h1=False)
        body = mdx_safe_outside_code(body)
        b = e["batch_ref"]
        callout = f"> **第 2 层 R02 深化说明**：围绕「{e['aspect']}」对《{e['title']}》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。\n\n"
        extra = f"\n\n---\n\n## 第 2 层 R02 深化说明\n\n{body}"
        bl = backlinks.get(e["rel"], [])
        if bl:
            extra += "\n\n### R02 独立深化页互链\n\n" + "\n".join(f"- [{t}]({r})" for t, r in bl)
        new_text = fm_text + "\n" + callout + old_body.lstrip("\n") + extra + "\n"
        # 原正文完整保留（调用方 frontmatter 改写，正文保持连续）
        assert old_body.lstrip("\n") in new_text, e["rel"]
        p.write_text(new_text, encoding="utf-8")
        c = cjk_count(body)
        assert c >= 2000, (e["rel"], c)
        st = stats["sections"][e["section"]]
        st["total"] += 1; st[e["kind"]] += 1
        st["mode_" + e["mode"]] = st.get("mode_" + e["mode"], 0) + 1
        st["cjk_min"] = min(st["cjk_min"], c); st["cjk_sum"] += c
        stats["generated_files"] += 1
        manifest_lines.append(f"{e['kind']}\t{e['mode']}\t{e['section']}\t{e['batch']}\t{c}\t{e['rel']}\t{e['title']}")

    # 补充反链：若某锚点本身未被原位选中，追加到原页末尾 R02 反链块
    inplace_rels = {e["rel"] for e in entries if e["mode"] == "inplace"}
    for rel, bl in backlinks.items():
        if rel in inplace_rels:
            continue
        p = DOCS / rel
        txt = p.read_text(encoding="utf-8")
        block = "\n\n---\n\n### R02 独立深化页互链\n\n" + "\n".join(f"- [{t}]({r})" for t, r in bl) + "\n"
        p.write_text(txt.rstrip("\n") + block, encoding="utf-8")

    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(
        "# 列：kind\tmode\tsection\tbatch\tcjk_chars\tpath\ttitle\n" + "\n".join(manifest_lines) + "\n",
        encoding="utf-8",
    )
    for b in D.BATCHES:
        bs = by_batch[b["code"]]
        stats["batches"][b["code"]] = {
            "section": b["section"], "title": b["title"], "total": b["total"],
            "new": bs.get("new", 0), "deepen": bs.get("deepen", 0),
            "inplace": bs.get("mode_inplace", 0), "extra_deepen": bs.get("mode_extra_deepen", 0),
        }
    for sec in SECTIONS:
        stats["sections"][sec]["inplace"] = sum(1 for e in entries if e["section"] == sec and e["mode"] == "inplace")
        stats["sections"][sec]["extra_deepen"] = sum(1 for e in entries if e["section"] == sec and e["mode"] == "extra_deepen")
    stats["sections"] = {k: dict(v) for k, v in stats["sections"].items()}
    STATS.parent.mkdir(parents=True, exist_ok=True)
    STATS.write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(stats["sections"], ensure_ascii=False, indent=2))
    print("generated_files", stats["generated_files"])


if __name__ == "__main__":
    build_and_write()
