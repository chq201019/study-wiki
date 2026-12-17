# -*- coding: utf-8 -*-
"""第2层 R06 多平台硬件速查表 · RTOS / 中断优先级 / 时钟 / 看门狗 / 调度 元数据。

以 R02 的 61 个平台细分（系列、SDK、文档版本、引脚、命令、错误、来源）为平台事实基线，
按 9 大平台组与具体型号支持集生成 5 个主题域的 RTOS 实例、寄存器/接口、API、错误码、
命令、边界与核对卡数据。跨系列/跨平台能力只出现在 *_cross 与 cross-platform 子类中。
核验日期：2026-12-17。
"""
import re
import functools
import hashlib
import r02_platform_data as R2

SUB = R2.SUB
DOMAINS = ["rtos", "interrupt", "clock", "watchdog", "scheduling"]
DOMAIN_CN = {
    "rtos": "RTOS 内核与并发",
    "interrupt": "中断优先级与响应",
    "clock": "时钟树与定时源",
    "watchdog": "看门狗与复位安全",
    "scheduling": "调度与实时性",
}
DOMAIN_KW = {
    "rtos": "RTOS",
    "interrupt": "中断优先级",
    "clock": "时钟",
    "watchdog": "看门狗",
    "scheduling": "调度",
}
DOMAIN_TAG = {
    "rtos": "rtos",
    "interrupt": "interrupt-priority",
    "clock": "clock",
    "watchdog": "watchdog",
    "scheduling": "scheduling",
}
THEME_TAGS = ["rtos", "interrupt-priority", "clock", "watchdog", "scheduling"]

TOPICS = {
    "rtos": [
        "FreeRTOS 任务创建与优先级", "静态创建任务与内存预算", "任务栈大小与高水位线",
        "队列长度与阻塞超时", "二值信号量与计数信号量", "互斥量与优先级继承",
        "递归互斥量与临界区", "事件组与多任务同步", "任务通知替代队列",
        "流缓冲区与消息缓冲区", "软件定时器与定时器服务任务", "空闲任务与空闲钩子",
        "Tickless Idle 低功耗节拍", "RTOS 堆方案 heap_1 至 heap_5", "SMP 双核任务绑核",
        "ISR 到任务的延迟处理", "Zephyr 线程与 k_sem", "RTIC 与 Embassy 静态并发模型",
        "RT-Thread 线程与 IPC", "RTOS 启动顺序与调度器启动", "RTOS 钩子与断言配置",
        "RTOS 任务看门狗集成", "RTOS 运行统计与追踪", "RTOS 中断安全 API 规则",
    ],
    "interrupt": [
        "NVIC 优先级分组与抢占", "抢占优先级与子优先级", "中断延迟测量与抖动",
        "中断嵌套与 BASEPRI 屏蔽", "PRIMASK 与临界区保护", "向量表重定位与 Bootloader",
        "EXTI 线映射与触发沿", "GPIO 中断去抖与清除", "定时器更新与比较中断",
        "中断标志清除与重复进入", "ISR 最小化与延迟处理", "RTOS 中断优先级上限",
        "软件中断与 PendSV/SVC", "中断亲和性与多核分发", "PLIC 与 CLIC 中断控制器",
        "GIC 中断分发与亲和", "看门狗与唤醒中断", "中断优先级反转与屏蔽",
        "共享中断与中断风暴", "HardFault 与故障异常定位", "串口接收中断与环形缓冲",
        "DMA 完成中断与半传输", "按键中断与任务通知", "中断向量命名与启动文件",
    ],
    "clock": [
        "HSE 与 HSI 起振及切换", "PLL 倍频与分频配置", "AHB 与 APB 分频及定时器时钟",
        "SysTick 时钟源与重载值", "RTC 时钟源 LSE 与 LSI 校准", "MSI 多速内部时钟",
        "时钟安全系统 CSS", "MCO 时钟输出与测量", "LPTIM 低功耗定时器时钟",
        "看门狗时钟 LSI 偏差", "定时器预分频与计数周期", "晶振频偏与负载电容",
        "低功耗模式时钟切换", "双核时钟域与门控", "时钟门控与外设使能",
        "Linux clocksource 与 arch_timer", "Linux CPUfreq 与 cpuidle", "时钟精度与 RTOS tick 漂移",
        "RTC 日历与闹钟唤醒", "时钟树初始化顺序与回读", "外部 32.768 kHz 晶振",
        "内部 RC 时钟校准", "定时器时钟与 PWM 频率", "时钟故障与复位标志",
    ],
    "watchdog": [
        "独立看门狗 IWDG 超时计算", "窗口看门狗 WWDG 窗口", "任务看门狗 TWDT 与喂狗",
        "中断看门狗 IWDT", "RTC 看门狗与深睡", "看门狗复位标志与原因",
        "早期唤醒中断 EWI", "看门狗与调试冻结", "低优先级任务喂狗风险",
        "外部看门狗监控芯片", "看门狗超时与 LSI 公差", "看门狗在 Tickless 下的处理",
        "Linux /dev/watchdog 使用", "systemd 运行时看门狗", "wdctl 与 watchdog 状态",
        "AVR WDT 超时与睡眠唤醒", "MSP430 WDT_A 间隔模式", "8051 WDT_CONTR 喂狗",
        "nRF WDT 重载与配置", "RP2040 WATCHDOG 寄存器", "看门狗启动与关闭顺序",
        "看门狗与 Bootloader 交接", "看门狗复位后的状态恢复", "看门狗熔丝与选项字节",
    ],
    "scheduling": [
        "抢占式调度与时间片", "优先级调度与就绪队列", "速率单调调度 RMS",
        "最早截止优先 EDF", "优先级反转与继承", "上下文切换时间测量",
        "CPU 负载与空闲任务统计", "任务周期与截止时间", "抖动测量与周期抖动",
        "协同式调度与状态机", "事件驱动任务拆分", "看门狗与调度健康监控",
        "SMP 负载均衡与绑核", "Linux SCHED_FIFO 与 SCHED_RR", "Linux SCHED_DEADLINE",
        "isolcpus 与 nohz_full", "chrt 与 taskset 调度调试", "cyclictest 延迟测量",
        "irq affinity 与负载隔离", "PREEMPT_RT 抢占配置", "栈水位与任务栈规划",
        "死锁与锁顺序", "优先级天花板协议", "调度追踪与运行统计",
    ],
}


def clean(x):
    s = str(x).replace("(xxx)", "(log)").replace("xxx", "示例").replace("|", "/").strip()
    return s


def dedup(xs, limit=None):
    out = []
    for x in xs:
        x = clean(x)
        if x and x not in out:
            out.append(x)
    return out[:limit] if limit else out


def B(inst, pins, regs, apis, errs, note, cmds=None):
    return {
        "inst": clean(inst),
        "pins": dedup(pins),
        "regs": dedup(regs),
        "apis": dedup(apis),
        "errs": dedup(errs),
        "note": clean(note),
        "cmds": dedup(cmds or []),
    }


def _clauses(text):
    out, buf, depth, in_code = [], [], 0, False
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
        elif ch in "；;。" and not in_code and depth == 0:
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


def filter_clauses(text, drop_tokens):
    keep = []
    for c in _clauses(text):
        if any(t.upper() in c.upper() for t in drop_tokens):
            continue
        keep.append(c)
    return "；".join(keep)


# ===================================================================== support / variant caps
def _esp_model(key, variant):
    if key != "esp32-others":
        return key.split("-", 1)[1]
    u = (variant or "").upper()
    for m in ("C61", "C5", "C2", "H2", "P4"):
        if m in u:
            return m.lower()
    return "c2"


ESP_MODEL = {
    "classic": {"label": "ESP32 classic", "core": "Xtensa LX6", "cpu": "双核 240 MHz", "dual": True,
                "model_note": "ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发。"},
    "s2": {"label": "ESP32-S2", "core": "Xtensa LX7", "cpu": "单核 240 MHz", "dual": False,
           "model_note": "ESP32-S2 为 Xtensa LX7 单核，FreeRTOS 仅 CPU0 单核运行（CONFIG_FREERTOS_UNICORE=y），不存在双核绑核与核间调度。"},
    "s3": {"label": "ESP32-S3", "core": "Xtensa LX7", "cpu": "双核 240 MHz", "dual": True,
           "model_note": "ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1。"},
    "c3": {"label": "ESP32-C3", "core": "RISC-V", "cpu": "单核 160 MHz", "dual": False,
           "model_note": "ESP32-C3 为 RISC-V 单核 160 MHz，采用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度。"},
    "c6": {"label": "ESP32-C6", "core": "RISC-V", "cpu": "单核 160 MHz（HP）+ LP 核", "dual": False,
           "model_note": "ESP32-C6 为 RISC-V 单核 HP CPU（160 MHz）加 LP 核，FreeRTOS 运行在 HP 核；LP 核用于低功耗协处理，不是 SMP 调度对象。"},
    "c2": {"label": "ESP32-C2", "core": "RISC-V", "cpu": "单核 120 MHz", "dual": False,
           "model_note": "ESP32-C2 为 RISC-V 单核 120 MHz，RAM 与外设规模较小，FreeRTOS 任务数量、栈与堆需按型号内存裁剪，无 SMP 多核。"},
    "c5": {"label": "ESP32-C5", "core": "RISC-V", "cpu": "单核 160 MHz", "dual": False,
           "model_note": "ESP32-C5 为 RISC-V 单核 160 MHz（含 LP 域），FreeRTOS 仅单核 HP CPU 运行，中断经 CLIC/PLIC 风格控制器分发，无 SMP 多核。"},
    "c61": {"label": "ESP32-C61", "core": "RISC-V", "cpu": "单核 160 MHz", "dual": False,
            "model_note": "ESP32-C61 为 RISC-V 单核 160 MHz，IDF 支持度与具体外设裁剪以 v5.5.x 目标支持列表和对应 TRM 为准，FreeRTOS 为单核运行。"},
    "h2": {"label": "ESP32-H2", "core": "RISC-V", "cpu": "单核 96 MHz", "dual": False,
           "model_note": "ESP32-H2 为 RISC-V 单核 96 MHz，主频与内存较小，FreeRTOS 任务栈、软件定时器与日志缓冲需按 96 MHz 主频和型号内存预算裁剪。"},
    "p4": {"label": "ESP32-P4", "core": "RISC-V", "cpu": "双核 HP 360 MHz + LP 核", "dual": True,
           "model_note": "ESP32-P4 为双核 RISC-V HP CPU（360 MHz 级）加 LP 核，支持 FreeRTOS SMP 双核调度与绑核；具体主频、内核与 LP 配置以 v5.5.x 目标支持及 TRM 为准。"},
}


def _variant_flags(key, variant):
    meta = SUB[key]
    g = meta["group"]
    v = (variant or "").upper()
    f = {"group": g, "smp": False, "nvic": False, "trustzone": False,
         "prio_bits": 0, "prio_levels": 0, "prio_desc": "", "rtos": "", "rtos_kind": "",
         "core": meta.get("arch", ""), "tick_desc": "", "watchdog_desc": "",
         "config_macro": "", "stack_note": "", "rtos_doc": ""}
    if g == "esp32":
        mk = _esp_model(key, variant)
        info = ESP_MODEL[mk]
        dual = info["dual"]
        f.update({
            "smp": dual, "nvic": False, "core": f"{info['core']} {info['cpu']}",
            "rtos": "ESP-IDF FreeRTOS（%s）" % ("SMP 双核" if dual else "单核"),
            "rtos_kind": "esp-idf-freertos", "prio_bits": 0, "prio_levels": 25,
            "prio_desc": "FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）",
            "tick_desc": "configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基",
            "watchdog_desc": "Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）",
            "config_macro": "CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S",
            "stack_note": "任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量",
            "rtos_doc": "ESP-IDF v5.5.x FreeRTOS Guide（Tasks / Queues / Semaphores / Timers / SMP / Watchdogs）",
            "esp_model": mk, "esp_dual": dual,
        })
    elif g == "stm32":
        if key in ("stm32-f0", "stm32-g0", "stm32-l0"):
            bits = 2
        elif key == "stm32-u0-u5":
            bits = 2 if "U0" in v else 4
        else:
            bits = 4
        is_wb = key == "stm32-wb-wl" and "WL" not in v
        is_wl = key == "stm32-wb-wl" and "WL" in v
        f.update({
            "nvic": True, "prio_bits": bits, "prio_levels": 1 << bits,
            "prio_desc": f"Cortex-M NVIC 实现 {bits} bit 优先级 = {1 << bits} 级（数值越小优先级越高）" +
                         ("；NVIC_SetPriorityGrouping 配置抢占/子优先级划分" if bits == 4 else "；M0/M0+ 无优先级分组，仅高 2 bit 有效"),
            "rtos": "FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）",
            "rtos_kind": "freertos", "core": meta.get("arch", ""),
            "trustzone": key in ("stm32-h5", "stm32-l5") or (key == "stm32-u0-u5" and "U5" in v),
            "tick_desc": "configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7",
            "watchdog_desc": "IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志",
            "config_macro": "configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE",
            "stack_note": "FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大",
            "rtos_doc": "ST STM32Cube FreeRTOS/CMSIS-RTOS2 中间件与 FreeRTOS-Kernel 官方文档",
            "stm_wb": is_wb, "stm_wl": is_wl,
        })
    elif g == "rp2040-rp2350":
        if key == "rp2040":
            f.update({
                "nvic": True, "prio_bits": 2, "prio_levels": 4,
                "prio_desc": "Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）",
                "rtos": "FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）",
                "rtos_kind": "freertos-rp2040", "core": meta.get("arch", ""),
                "tick_desc": "configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配",
                "watchdog_desc": "RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务",
                "config_macro": "configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE",
                "stack_note": "任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池",
                "rtos_doc": "pico-sdk 2.1.x FreeRTOS/multicore 示例与 FreeRTOS-Kernel RP2040 移植文档",
            })
        else:
            f.update({
                "nvic": True, "prio_bits": 0, "prio_levels": 0,
                "prio_desc": "Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准",
                "rtos": "FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）",
                "rtos_kind": "freertos-rp2350", "core": meta.get("arch", ""),
                "tick_desc": "configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立",
                "watchdog_desc": "RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务",
                "config_macro": "configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / PICO_PLATFORM=rp2350",
                "stack_note": "任务栈以字计；520 KB SRAM + 8 KB OTP，双核栈与 FreeRTOS 堆按链接脚本分区",
                "rtos_doc": "pico-sdk 2.1.x RP2350 FreeRTOS/SMP 示例与 RP2350 TRM 中断/定时章节",
            })
        f["smp"] = True
        f["trustzone"] = key == "rp2350"
    elif g == "nrf":
        if key == "nrf52":
            f.update({
                "nvic": True, "prio_bits": 3, "prio_levels": 8,
                "prio_desc": "Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）",
                "rtos": "Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）",
                "rtos_kind": "zephyr", "core": meta.get("arch", ""),
                "tick_desc": "Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时",
                "watchdog_desc": "WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动",
                "config_macro": "CONFIG_NUM_IRQ_PRIO_BITS=3 / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_WDT_DISABLE_AT_BOOT",
                "stack_note": "Zephyr 线程栈以字节计（CONFIG_MAIN_STACK_SIZE/K_THREAD_STACK_DEFINE），用 k_thread_stack_space_get 查余量",
                "rtos_doc": "nRF Connect SDK v3.0.x Zephyr 文档（Threads / k_sem / k_timer / Interrupts / Watchdog）与 nRF52840 PS",
            })
        elif key == "nrf53":
            f.update({
                "nvic": True, "prio_bits": 0, "prio_levels": 0,
                "prio_desc": "应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）",
                "rtos": "Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）",
                "rtos_kind": "zephyr", "core": meta.get("arch", ""),
                "tick_desc": "Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域",
                "watchdog_desc": "应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）",
                "config_macro": "CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）",
                "stack_note": "应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估",
                "rtos_doc": "nRF Connect SDK v3.0.x nRF5340 双核 Zephyr 文档（app/net core、IPC service、DPPIC、Watchdog）",
            })
        else:
            is_h20 = "H20" in v
            f.update({
                "nvic": True, "prio_bits": 0, "prio_levels": 0,
                "prio_desc": ("nRF54H20 多核（Cortex-M33 + RISC-V 射频/外设核）各自中断控制器，优先级位数按 Zephyr DTS 与 PS 核对" if is_h20
                              else "nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对"),
                "rtos": ("Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54h20dk/nrf54h20/cpuapp 等多核目标）" if is_h20
                         else "Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）"),
                "rtos_kind": "zephyr", "core": meta.get("arch", ""),
                "tick_desc": "Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基",
                "watchdog_desc": ("nRF54H20 多核/多域 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时" if is_h20
                                  else "nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时"),
                "config_macro": "CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / GRTC devicetree 绑定",
                "stack_note": ("线程栈以字节计；nRF54H20 512 KB RAM 并按核/域划分" if is_h20
                               else "线程栈以字节计；nRF54L15 256 KB RAM"),
                "rtos_doc": "nRF Connect SDK v3.0.x nRF54 Zephyr 文档（GRTC、DPPIC、TrustZone、Watchdog）",
            })
        f["trustzone"] = key in ("nrf53", "nrf54")
    elif g == "avr":
        ram_map = {
            "atmega328p": "ATmega328P 仅 2 KB SRAM",
            "atmega2560": "ATmega2560 8 KB SRAM",
            "atmega32u4": "ATmega32U4 2.5 KB SRAM",
            "attiny": "ATtiny 512 B–1 KB SRAM（按型号）",
            "avr-other": "所选 AVR 1–16 KB SRAM（按型号）",
            "avr-toolchain": "按目标 AVR 型号 0.5–16 KB SRAM",
        }[key]
        f.update({
            "nvic": False, "prio_bits": 0, "prio_levels": 0,
            "prio_desc": "AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套",
            "rtos": "FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）",
            "rtos_kind": "freertos-avr", "core": meta.get("arch", ""),
            "tick_desc": f"FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；{meta.get('label', key)} 的 SRAM 预算：{ram_map}",
            "watchdog_desc": "WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位",
            "config_macro": "configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE（按 SRAM 预算）",
            "stack_note": f"AVR 栈位于 SRAM（{ram_map}），FreeRTOS 任务栈以字计但每任务 100–200 字节即占显著比例，需留 ISR/printf 余量",
            "rtos_doc": "FreeRTOS AVR 移植文档与 avr-libc 2.2.0 中断/看门狗/睡眠章节、Microchip AVR 数据手册",
        })
    elif g == "mcs51":
        levels = 2 if key in ("classic51", "stc89", "mcs51-toolchain") else 4
        if key == "classic51":
            prio = "经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占"
            tick = "定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置"
            stack = "8051 硬件栈位于内部 RAM（经典 128 B，8052 为 256 B），任务栈与递归深度必须严格限制"
            wd = "经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片"
        elif key == "stc89":
            prio = "STC89 为 2 级中断优先级（IP 高/低，部分型号有 IPH 扩展）；同优先级按自然优先级轮询，不抢占"
            tick = "定时器初值按机器周期计算：STC89 可选 12T/6T（按型号）；RTX51 Tiny 节拍按 Keil 配置"
            stack = "8051 硬件栈位于内部 RAM（STC89 128/256 B，XRAM 需 large 模型与手动栈策略）"
            wd = "STC89 部分型号带 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，按手册与下载选项）"
        elif key == "stc15":
            prio = "STC15 支持 4 级中断优先级（IP/IPH/扩展优先级寄存器，按具体型号手册配置），不同优先级可嵌套"
            tick = "定时器初值按机器周期计算：STC15 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置"
            stack = "STC15 扩展 XRAM 需 large 模型与栈策略，内部 RAM/栈深度按型号手册限制"
            wd = "STC WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC15 手册与下载选项）"
        elif key == "stc8":
            prio = "STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册配置），不同优先级可嵌套"
            tick = "定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置"
            stack = "STC8 8 KB SRAM/扩展 XRAM 需 large 模型与栈策略，栈深度按型号手册限制"
            wd = "STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）"
        else:
            prio = "8051 工具链页面：中断优先级寄存器（IP/IPH 等）按目标芯片头文件与手册配置，经典 2 级、STC15/STC8 4 级"
            tick = "定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc，STC15/STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置"
            stack = "8051 硬件栈位于内部 RAM（经典 128/256 B，STC 扩展 XRAM 需 large 模型与手动栈策略），任务栈与递归深度必须严格限制"
            wd = "经典 8051 无内置看门狗；STC89/STC15/STC8 使用 WDT_CONTR（按型号手册与下载选项）"
        f.update({
            "nvic": False, "prio_bits": 0, "prio_levels": levels,
            "prio_desc": prio,
            "rtos": "前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）",
            "rtos_kind": "rtx51-or-coop", "core": meta.get("arch", ""),
            "tick_desc": tick,
            "watchdog_desc": wd,
            "config_macro": "时钟模式（12T/1T）/ 定时器初值 / 中断优先级寄存器 / WDT_CONTR",
            "stack_note": stack,
            "rtos_doc": "SDCC 4.4.0 mcs51 手册、Keil C51/RTX51 Tiny 文档与对应芯片数据手册",
        })
    elif g == "msp430":
        ram_map = {
            "msp430g2": "MSP430G2553 仅 512 B RAM",
            "msp430f5529": "MSP430F5529 8 KB RAM",
            "msp430f5525": "MSP430F5525 8 KB RAM（按型号）",
            "msp430f6xx": "MSP430F6xx 按型号 SRAM",
            "msp430fr59": "MSP430FR5969 2 KB SRAM + 64 KB FRAM",
            "msp430-tools": "按型号 512 B–8 KB RAM",
        }[key]
        f.update({
            "nvic": False, "prio_bits": 0, "prio_levels": 0,
            "prio_desc": "MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈",
            "rtos": ("FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度" if key == "msp430fr59"
                     else "FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度"),
            "rtos_kind": "freertos-msp430", "core": meta.get("arch", ""),
            "tick_desc": "FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择",
            "watchdog_desc": "WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR",
            "config_macro": "configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置",
            "stack_note": f"MSP430 栈与变量共用 RAM/FRAM（{ram_map}），任务栈以字计且必须避免深递归",
            "rtos_doc": "TI MSP430x5xx/6xx/FR59xx Family User's Guide、对应型号 Datasheet 与 FreeRTOS MSP430 移植说明",
        })
    elif g == "linux-sbc":
        if key == "rpi":
            if "PI 5" in v:
                bk, tick = "Raspberry Pi 5 内核/固件（BCM2712 + RP1）", "BCM2712 arch_timer 与 RP1 定时器"
            elif "PI 4" in v or "CM4" in v:
                bk, tick = "Raspberry Pi 4/CM4 内核/固件（BCM2711）", "ARM arch_timer 与 BCM2711 系统定时器"
            elif "ZERO" in v:
                bk, tick = "Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）", "ARM arch_timer 与 BCM2710 系统定时器"
            elif "PI 3" in v:
                bk, tick = "Raspberry Pi 3B+ 内核/固件（BCM2837）", "ARM arch_timer 与 BCM2837 系统定时器"
            else:
                bk, tick = "Raspberry Pi OS 内核/固件（按板型）", "ARM arch_timer 与板级系统定时器"
            wk, cfg = "bcm2835_wdt 或板型 watchdog 驱动", "/boot/firmware/cmdline.txt"
        elif key == "rockchip":
            if "RK3588" in v:
                bk, wk, tick, cfg = ("Rockchip RK3588/RK3588S BSP/mainline 内核",
                                     "dw_wdt", "ARM arch_timer 与 rockchip timer（RK3588）", "extlinux/extlinux.conf 或 boot.scr")
            elif "RK3566" in v:
                bk, wk, tick, cfg = ("Rockchip RK3566 BSP/mainline 内核",
                                     "dw_wdt", "ARM arch_timer 与 rockchip timer（RK3566）", "extlinux/extlinux.conf 或 boot.scr")
            else:
                bk, wk, tick, cfg = ("Rockchip RK3568 BSP/mainline 内核",
                                     "dw_wdt", "ARM arch_timer 与 rockchip timer（RK3568）", "extlinux/extlinux.conf 或 boot.scr")
        elif key == "allwinner":
            if any(x in v for x in ("D1", "LICHEE", "MANGO")):
                bk, wk, tick, cfg = ("Allwinner D1 mainline/Tina 内核", "sunxi_wdt 或 D1 watchdog", "RISC-V timer 与 sunxi timer（D1）", "boot.scr 或 extlinux.conf")
            elif "H616" in v:
                bk, wk, tick, cfg = ("Allwinner H616 mainline/Armbian 内核", "sunxi_wdt", "ARM arch_timer 与 sunxi timer（H616）", "boot.scr 或 extlinux.conf")
            elif "H6" in v:
                bk, wk, tick, cfg = ("Allwinner H6 mainline/Armbian 内核", "sunxi_wdt", "ARM arch_timer 与 sunxi timer（H6）", "boot.scr 或 extlinux.conf")
            elif "A64" in v:
                bk, wk, tick, cfg = ("Allwinner A64 mainline/Armbian 内核", "sunxi_wdt", "ARM arch_timer 与 sunxi timer（A64）", "boot.scr 或 extlinux.conf")
            elif "H3" in v:
                bk, wk, tick, cfg = ("Allwinner H3 mainline/Armbian 内核", "sunxi_wdt", "ARM arch_timer 与 sunxi timer（H3）", "boot.scr 或 extlinux.conf")
            else:
                bk, wk, tick, cfg = ("sunxi mainline/Armbian 内核（按板型）", "sunxi_wdt", "ARM arch_timer 与 sunxi timer", "boot.scr 或 extlinux.conf")
        elif key == "other-sbc":
            if "BEAGLE" in v or "AM335" in v:
                bk, wk, tick, cfg = ("BeagleBoard Debian 内核（AM335x）", "omap_wdt", "AM335x 定时器与 ARM arch_timer", "uEnv.txt/extlinux")
            elif "JETSON" in v or "ORIN" in v:
                bk, wk, tick, cfg = ("Jetson Linux（L4T）内核", "Tegra watchdog", "Tegra 定时器与 ARM arch_timer", "extlinux/extlinux.conf")
            elif "LICHEE" in v or "D1" in v or "MANGO" in v:
                bk, wk, tick, cfg = ("D1 mainline/Tina 内核", "sunxi_wdt 或 D1 watchdog", "RISC-V timer", "boot.scr")
            else:
                bk, wk, tick, cfg = ("Armbian 内核（板载 SoC）", "SoC watchdog 驱动", "ARM arch_timer 与 SoC timer", "extlinux.conf 或 uEnv.txt")
        else:
            bk, wk, tick, cfg = ("Linux 6.6/6.12 内核（按板卡）", "板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等）",
                                 "clocksource 框架（arch_timer/tsc 等）", "内核 cmdline（按引导方式）")
        f.update({
            "nvic": False, "prio_bits": 0, "prio_levels": 0,
            "prio_desc": "Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity",
            "rtos": f"Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；{bk}；用户态 cyclictest/chrt/taskset",
            "rtos_kind": "linux", "core": meta.get("arch", ""),
            "tick_desc": f"内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；{tick}；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)",
            "watchdog_desc": f"Linux /dev/watchdog（{wk}）+ wdctl 查询 + systemd RuntimeWatchdogSec",
            "config_macro": f"CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（{cfg}）/ RuntimeWatchdogSec=",
            "stack_note": "用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构",
            "rtos_doc": "Linux kernel 6.6/6.12 调度与 PREEMPT_RT 文档、rt-tests（cyclictest）、systemd/watchdog 文档与板级内核文档",
        })
    else:
        f.update({
            "prio_desc": "跨平台对照（见两侧平台能力口径）",
            "rtos": "跨平台对照", "rtos_kind": "cross", "core": meta.get("arch", ""),
            "tick_desc": "两侧分别按各自内核/RTOS 配置",
            "watchdog_desc": "两侧分别按各自看门狗外设",
            "config_macro": "两侧分别按各自配置宏/内核参数",
            "stack_note": "两侧分别核对任务栈/线程栈预算",
            "rtos_doc": "两侧官方手册与 RTOS/内核文档",
        })
    return f


@functools.lru_cache(maxsize=None)
def support_for(key, variant=None):
    return _variant_flags(key, variant)


# ===================================================================== 模块/调试接线
def modules_for(key, variant=None):
    g = SUB[key]["group"]
    v = (variant or "")
    if g == "esp32":
        info = ESP_MODEL[_esp_model(key, variant)]
        return dedup([
            f"{info['label']} 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）",
            "逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）",
            "SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）",
            "按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）",
            "状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）",
            "3.3V 电源与 10uF+100nF 去耦（调试器共地，避免供电跌落复位）",
        ])
    if g == "stm32":
        m0 = key in ("stm32-f0", "stm32-g0", "stm32-l0") or (key == "stm32-u0-u5" and "U0" in v.upper())
        swo = ("SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）" if not m0
               else "GPIO 翻转测量点（M0/M0+ 无 SWO，用 GPIO + 逻辑分析仪测中断/任务切换）")
        return dedup([
            "ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）",
            "USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）",
            swo,
            "逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）",
            "按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）",
        ])
    if g == "rp2040-rp2350":
        board = "RP2350 板卡" if key == "rp2350" else "RP2040 板卡"
        return dedup([
            f"{board} USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）",
            "逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）",
            "GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）",
            "按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）",
            "3.3V 电源与去耦（双核/无线板卡注意瞬态电流）",
        ])
    if g == "nrf":
        board = "nRF5340-DK" if key == "nrf53" else ("nRF54 DK" if key == "nrf54" else "nRF52-DK")
        inter_mod = "GPIOTE/PPI 事件与中断引脚测量" if key == "nrf52" else "GPIOTE/DPPIC 事件与中断引脚测量"
        return dedup([
            f"{board} 板载 J-Link（SWD 调试 + RTT 日志）" + ("或双核分别烧录" if key == "nrf53" else ""),
            f"逻辑分析仪（{inter_mod}）",
            "GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）",
            "按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）",
            "3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）",
        ])
    if g == "avr":
        return dedup([
            "USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）",
            "USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）",
            "逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）",
            "按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）",
            "5V 电源与 100nF 去耦（3.3V 模块需电平转换）",
        ])
    if g == "mcs51":
        return dedup([
            "USB-TTL 串口下载器（STC 冷启动下载或 AT89 ISP 编程器，TX/RX 交叉共地）",
            "逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）",
            "按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）",
            "5V/3.3V 电平与电源去耦（按 STC/AT89 型号与板卡核对）",
            "S51/uCsim 或 Keil 仿真器（单步查看 SFR/中断向量辅助定位）",
        ])
    if g == "msp430":
        return dedup([
            "MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）",
            "USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）",
            "逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）",
            "按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）",
            "3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）",
        ])
    if g == "linux-sbc":
        return dedup([
            "USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录",
            "示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）",
            "外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，避免 5V 直连）",
            "电流表/USB 功率计（功耗与 CPUfreq/cpuidle 验证）",
            "高质量电源与散热（PREEMPT_RT/cyclictest 压测时避免降频）",
        ])
    return dedup([
        "调试串口（3.3V/5V 电平核对，TX/RX 交叉共地）",
        "逻辑分析仪/示波器（中断/定时/看门狗测量）",
        "按键 + LED（普通 GPIO，上拉与限流）",
        "调试探针（SWD/JTAG/ISP，按目标板）",
    ])


# ===================================================================== ESP32
def _esp_profile(key, variant, meta):
    meta = meta_for(key, variant)
    mk = _esp_model(key, variant)
    info = ESP_MODEL[mk]
    label = info["label"]
    dual = info["dual"]
    sdk0 = meta.get("sdk", "ESP-IDF v5.5.x").split(" / ")[0]
    arch = "xtensa" if info["core"].startswith("Xtensa") else "riscv32"
    gdb = f"{arch}-esp-elf-gdb"
    idf_target = {"classic": "esp32", "s2": "esp32s2", "s3": "esp32s3", "c3": "esp32c3", "c6": "esp32c6",
                  "c2": "esp32c2", "c5": "esp32c5", "c61": "esp32c61", "h2": "esp32h2", "p4": "esp32p4"}[mk]
    base_cmds = ["idf.py --version", f"idf.py set-target {idf_target}", "idf.py menuconfig",
                 "idf.py build", "idf.py -p /dev/ttyACM0 flash monitor", "idf.py size-components",
                 f"{gdb} build/{mk}.elf"]
    if mk == "c61":
        base_cmds[1] = "idf.py set-target esp32c61  # 若当前 IDF v5.5.x 尚未提供该目标，按官方支持列表选择对应 preview/升级版本"
    if mk == "p4":
        base_cmds[1] = "idf.py set-target esp32p4  # 特性以 IDF v5.5.x 对应版本支持为准"
    cmds_all = dedup(base_cmds + meta.get("commands", []))
    pins = dedup(meta.get("pins", [])[:11] + [
        "普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对）",
        "UART0 默认日志/下载引脚（按具体封装 IO_MUX 表）",
        "EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）",
        "3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地）",
    ], 16)
    model_note = info["model_note"]
    if dual:
        smp_txt = (f"{label} 使用 ESP-IDF FreeRTOS SMP，双核（CPU0/CPU1）可同时运行任务；"
                   f"vTaskStartScheduler 由 ESP-IDF 启动流程调用，xTaskCreatePinnedToCore 可把控制/通信任务绑核，"
                   f"同优先级时间片由 configUSE_TIME_SLICING 控制。")
    else:
        smp_txt = (f"{label} 使用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 SMP 调度）；"
                   f"任务创建后由调度器在单个核上按优先级/时间片切换，configUSE_TIME_SLICING 控制同优先级轮转。")
    rtos = B(
        inst=(f"{label}（{info['core']} {info['cpu']}）运行 {sdk0} 自带的 FreeRTOS；{smp_txt}{model_note}"),
        pins=pins,
        regs=["FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE",
              "TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）",
              "RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）",
              "GPIO_PINn_REG（中断使能/状态）",
              "中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）",
              "任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）"],
        apis=(["xTaskCreatePinnedToCore()", "vTaskDelay()", "vTaskDelayUntil()",
               "xQueueCreate() / xQueueSend()", "xSemaphoreCreateBinary() / xSemaphoreTake()",
               "xSemaphoreCreateMutex()", "xEventGroupCreate()", "xTaskNotifyGive() / ulTaskNotifyTake()",
               "xTaskGetTickCount()", "uxTaskGetStackHighWaterMark()", "vTaskList()", "esp_timer_create()",
               "gptimer_new_timer()", "portYIELD_FROM_ISR()", "xTaskGetCoreID() / xPortGetCoreID()"] if dual else
              ["xTaskCreate()", "vTaskDelay()", "vTaskDelayUntil()",
               "xQueueCreate() / xQueueSend()", "xSemaphoreCreateBinary() / xSemaphoreTake()",
               "xSemaphoreCreateMutex()", "xEventGroupCreate()", "xTaskNotifyGive() / ulTaskNotifyTake()",
               "xTaskGetTickCount()", "uxTaskGetStackHighWaterMark()", "vTaskList()", "esp_timer_create()",
               "gptimer_new_timer()", "portYIELD_FROM_ISR()", "xPortGetCoreID()"]),
        errs=meta.get("errors", [])[:4] + [
            "xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）",
            "configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）",
            "E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）",
            "Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）",
            "vApplicationStackOverflowHook（任务栈溢出钩子）",
        ],
        note=(f"{model_note} FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），"
              f"高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；"
              f"回调/栈/中断上下文边界按 {meta.get('docver','').split(' / ')[0]} 与 {sdk0} 核对。"),
        cmds=cmds_all,
    )
    intc = meta.get("intc", "")
    irq_list = meta.get("irq", [])
    arch_port = "Xtensa" if info["core"].startswith("Xtensa") else "RISC-V"
    interrupt = B(
        inst=(f"{label} 中断体系：{intc} {arch_port} 中断由 ESP-IDF 中断分配器（esp_intr_alloc）映射到 CPU 中断，"
              f"ISR 应加 IRAM_ATTR 并保持短小；FreeRTOS 中断安全规则以 configMAX_SYSCALL_INTERRUPT_PRIORITY 为界。"),
        pins=dedup([p for p in meta.get("pins", []) if "GPIO" in p][:8] + [
            "GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置）",
            "调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟",
            "UART0 日志/下载与 EN 复位（中断调试时保留串口日志）",
        ], 12),
        regs=["GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP）", "GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除）",
              "中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）",
              "中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制）",
              "FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL()",
              "RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM）"] + irq_list[:3],
        apis=["gpio_install_isr_service()", "gpio_isr_handler_add()", "gpio_isr_handler_remove()",
              "esp_intr_alloc()", "esp_intr_free()", "gpio_intr_enable() / gpio_intr_disable()",
              "xQueueSendFromISR()", "xTaskNotifyFromISR() / vTaskNotifyGiveFromISR()", "portYIELD_FROM_ISR()",
              "portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR()", "taskENTER_CRITICAL() / taskEXIT_CRITICAL()",
              "gpio_install_isr_service(ESP_INTR_FLAG_IRAM)"],
        errs=["E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）",
              "E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）",
              "configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）",
              "中断反复进入（未清 GPIO_STATUS 或外设中断标志）",
              "Brownout detector was triggered（ISR 大电流/供电跌落）"] + meta.get("errors", [])[:2],
        note=(f"{label} 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；"
              f"ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；"
              f"ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；{model_note}"),
        cmds=dedup(["idf.py menuconfig", "idf.py -p /dev/ttyACM0 flash monitor", "idf.py build",
                    f"{gdb} build/{mk}.elf", "idf.py size-components"] + meta.get("commands", [])[-2:]),
    )
    clk_meta = meta.get("clock", "")
    timer_regs = meta.get("timer_regs", [])
    lp_regs = meta.get("lp_regs", [])
    clock = B(
        inst=(f"{label} 时钟树：{clk_meta}；主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，"
              f"RTC 域由 RTC 慢时钟（外部 32.768 kHz 晶振或内部 RC，按型号与板级配置）驱动；esp_timer 提供微秒级软件时基。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"晶振|XTAL|RTC|GPIO0|EN|电源|3V3", p)][:5] + [
            "主晶振与负载电容（按模组规格书，靠近芯片放置）",
            "32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对）",
            "测试点：GPIO 翻转输出时钟/定时中断供示波器测量",
            "3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）",
        ], 8),
        regs=dedup(timer_regs + lp_regs[:3] + [
            "时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq()",
            "RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器）",
            "esp_pm 电源管理配置：CONFIG_PM_ENABLE / esp_pm_configure()",
        ], 12),
        apis=["esp_clk_cpu_freq()", "esp_clk_apb_freq()", "esp_timer_get_time()", "esp_timer_create()",
              "gptimer_new_timer()", "gptimer_set_alarm_action()", "gptimer_start()",
              "esp_pm_configure()", "esp_sleep_enable_timer_wakeup()", "esp_rtc_get_time_us()  # 按 IDF 版本核对",
              "rtc_clk_slow_src_get()  # 按 IDF/型号支持核对"],
        errs=["CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号）",
              "APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常",
              "RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差",
              "esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调",
              "E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）"] + meta.get("errors", [])[:2],
        note=(f"{label} 的 CPU 时钟档位（{clk_meta}）与 APB 时钟共同决定外设与定时器基准；"
              f"修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；"
              f"RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；"
              f"SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对。"),
        cmds=dedup(["idf.py menuconfig", "idf.py -p /dev/ttyACM0 flash monitor", "idf.py build",
                    "idf.py size-components"] + [c for c in meta.get("commands", []) if "esptool" in c or "monitor" in c][:3]),
    )
    rtc_wdt = "RTC WDT（RTC_CNTL 域，深睡/系统复位路径，按型号 TRM）"
    watchdog = B(
        inst=(f"{label} 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包括 IDLE 任务，配置项 CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0/1）+ "
              f"Interrupt Watchdog（IWDT，检测中断长时间关闭，CONFIG_ESP_INT_WDT_TIMEOUT_MS）+ {rtc_wdt}；"
              f"复位原因可由 esp_reset_reason() 区分 ESP_RST_TASK_WDT / ESP_RST_INT_WDT / ESP_RST_WDT。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"EN|GPIO0|BOOT|3V3|电源", p)][:4] + [
            "EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）",
            "普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活）",
            "UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）",
            "3V3 电源去耦（Brownout 与看门狗复位区分）",
        ], 8),
        regs=["sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC",
              "sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1",
              "sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS",
              "RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）",
              "esp_reset_reason() / esp_task_wdt_status()（状态查询接口）"],
        apis=["esp_task_wdt_init()", "esp_task_wdt_add()", "esp_task_wdt_delete()", "esp_task_wdt_reset()",
              "esp_task_wdt_status()", "esp_reset_reason()", "esp_register_shutdown_handler()",
              "esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）"],
        errs=["E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0",
              "E (log) task_wdt: Tasks currently running: CPU 0: IDLE0",
              ("E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死）" if dual else "E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）"),
              "E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）",
              "Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）",
              "rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行"],
        note=(f"{label} 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；喂狗必须由真正存活的关键任务完成，"
              f"不能放在最低优先级任务或用定时器中断无条件喂狗；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；"
              f"双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗。"),
        cmds=dedup(["idf.py menuconfig", "idf.py -p /dev/ttyACM0 flash monitor", "idf.py build",
                    "idf.py size-components", f"esptool.py --chip {idf_target} chip_id"] + meta.get("commands", [])[-2:]),
    )
    if dual:
        sched_inst = (f"{label} 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，"
                      f"同优先级按时间片轮转；SMP 下就绪任务可由空闲核窃取执行，实时控制任务用 xTaskCreatePinnedToCore 绑定到指定核并评估另一核的总线争用。")
    else:
        sched_inst = (f"{label} 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，"
                      f"同优先级按时间片轮转；无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让路并避免长临界区。")
    scheduling = B(
        inst=sched_inst,
        pins=dedup([p for p in meta.get("pins", []) if "GPIO" in p][:6] + [
            "普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动）",
            "UART0 日志（vTaskList/vTaskGetRunTimeStats 输出）",
            ("3V3 电源去耦（双核/高主频瞬态）" if dual else "3V3 电源去耦（高主频瞬态）"),
        ], 8),
        regs=["FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS",
              "CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）",
              "esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）",
              "RTC_CNTL_STATE0_REG（低功耗调度与唤醒）",
              "任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()"],
        apis=(["vTaskDelay()", "vTaskDelayUntil()", "xTaskGetTickCount()", "xTaskGetTickCountFromISR()",
               "uxTaskGetStackHighWaterMark()", "eTaskGetState()", "vTaskPrioritySet()", "vTaskSuspend() / vTaskResume()",
               "vTaskGetRunTimeStats()", "vTaskList()", "taskYIELD()", "xTaskGetCoreID() / xPortGetCoreID()",
               "esp_timer_get_time()", "esp_cpu_get_cycle_count()"] if dual else
              ["vTaskDelay()", "vTaskDelayUntil()", "xTaskGetTickCount()", "xTaskGetTickCountFromISR()",
               "uxTaskGetStackHighWaterMark()", "eTaskGetState()", "vTaskPrioritySet()", "vTaskSuspend() / vTaskResume()",
               "vTaskGetRunTimeStats()", "vTaskList()", "taskYIELD()", "xPortGetCoreID()",
               "esp_timer_get_time()", "esp_cpu_get_cycle_count()"]),
        errs=["高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）",
              "vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍",
              "portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放",
              "vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期",
              ("双核绑核不当导致单核过载/优先级反转或共享总线争用" if dual else "单核任务优先级/时间片配置不当导致任务饥饿或周期抖动"),
              "栈水位不足导致打印/浮点/中断嵌套时栈溢出"] + meta.get("errors", [])[:1],
        note=(f"{label} 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，"
              f"用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；"
              f"关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配。"),
        cmds=dedup(["idf.py menuconfig", "idf.py build", "idf.py -p /dev/ttyACM0 flash monitor",
                    "idf.py size-components"] + meta.get("commands", [])[:2]),
    )
    return {"rtos": rtos, "interrupt": interrupt, "clock": clock, "watchdog": watchdog, "scheduling": scheduling}


# ===================================================================== STM32
def stm_header(key, variant):
    v = (variant or "").upper()
    if key == "stm32-u0-u5":
        return "stm32u0xx_hal.h" if "U0" in v else "stm32u5xx_hal.h"
    if key == "stm32-wb-wl":
        return "stm32wlxx_hal.h" if "WL" in v else "stm32wbxx_hal.h"
    if key == "stm32-mp1":
        return "stm32mp1xx_hal.h"
    return f"stm32{key.split('-')[1]}xx_hal.h"


def stm_display_label(key, variant):
    v = (variant or "").upper()
    if key == "stm32-u0-u5":
        return "STM32U0" if "U0" in v else "STM32U5"
    if key == "stm32-wb-wl":
        return "STM32WL" if "WL" in v else "STM32WB"
    return SUB[key]["label"]


def _stm_fields(key, variant, meta):
    v = (variant or "").upper()
    fields = {}
    for fld in ("clock", "intc", "timers", "lowpower", "timer_notes"):
        txt = meta.get(fld, "") or ""
        if key == "stm32-u0-u5":
            own, other = ("U0", "U5") if "U0" in v else ("U5", "U0")
            kept = []
            for c in _clauses(txt):
                if other in c and own not in c:
                    continue
                if re.search(r"^%s\s*[：:]" % other, c.strip()):
                    continue
                kept.append(c)
            txt = "；".join(kept)
        elif key == "stm32-wb-wl":
            if "WL" in v:
                kept = []
                for c in _clauses(txt):
                    if re.search(r"\bWB\b|WB：|STM32WB|双核|IPCC|HSEM|射频核", c):
                        continue
                    if re.search(r"\bWL\b|WL：|STM32WL", c):
                        kept.append(re.sub(r"^(WL|STM32WL)\s*[：:]", "", c.strip()))
                    else:
                        kept.append(c)
                txt = "；".join(kept)
            else:
                kept = []
                for c in _clauses(txt):
                    if re.search(r"\bWL\b|WL：|STM32WL", c) and not re.search(r"\bWB\b|WB：|STM32WB", c):
                        continue
                    kept.append(re.sub(r"^(WB|STM32WB)\s*[：:]", "", c.strip()))
                txt = "；".join(kept)
        fields[fld] = txt
    return fields


def _stm_profile(key, variant, meta):
    meta = meta_for(key, variant)
    label = stm_display_label(key, variant)
    sup = support_for(key, variant)
    bits = sup["prio_bits"]
    fc = _stm_fields(key, variant, meta)
    is_mp1 = key == "stm32-mp1"
    uv = (variant or "").upper()
    is_wb = key == "stm32-wb-wl" and "WL" not in uv
    is_wl = key == "stm32-wb-wl" and "WL" in uv
    is_dual_h7 = key == "stm32-h7" and ("H745" in uv or "H747" in uv)
    is_m0 = key in ("stm32-f0", "stm32-g0", "stm32-l0") or (key == "stm32-u0-u5" and "U0" in uv)
    is_f0 = key == "stm32-f0"
    has_fpu = key in ("stm32-f3", "stm32-f4", "stm32-f7", "stm32-g4", "stm32-h7", "stm32-l4", "stm32-l5", "stm32-h5") or (key == "stm32-u0-u5" and "U5" in uv)

    def noforb(xs):
        if key in ("stm32-l0", "stm32-l1"):
            xs = [x for x in xs if not re.search(r"TIM1_|BDTR|TIM8", x)]
        if key == "stm32-g0":
            xs = [x for x in xs if not re.search(r"TIM4|TIM8|GPIOE", x)]
        return xs

    timer_regs = noforb([r for r in meta.get("timer_regs", []) if not any(t in r for t in meta.get("forbidden", []))])
    lp_regs = noforb([r for r in meta.get("lp_regs", []) if not any(t in r for t in meta.get("forbidden", []))])
    errs_base = noforb(list(meta.get("errors", [])))
    target_cfg = {
        "stm32-f0": "stm32f0x", "stm32-f1": "stm32f1x", "stm32-f2": "stm32f2x", "stm32-f3": "stm32f3x",
        "stm32-f4": "stm32f4x", "stm32-f7": "stm32f7x", "stm32-g0": "stm32g0x", "stm32-g4": "stm32g4x",
        "stm32-h5": "stm32h5x", "stm32-h7": "stm32h7x", "stm32-l0": "stm32l0x", "stm32-l1": "stm32l1x",
        "stm32-l4": "stm32l4x", "stm32-l5": "stm32l5x", "stm32-u0-u5": "stm32u5x",
        "stm32-wb-wl": "stm32wlx" if is_wl else "stm32wbx", "stm32-mp1": "stm32mp15x_dk2",
    }[key]
    cmds_all = dedup(meta.get("commands", []) + [
        "arm-none-eabi-size build/firmware.elf",
        "STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst",
        f"openocd -f interface/stlink.cfg -f target/{target_cfg}.cfg",
    ])
    pins = dedup(meta.get("pins", [])[:10] + [
        "PA13/PA14（SWDIO/SWCLK，调试与烧录保留）",
        "NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对）",
        "USART1 TX/RX 或板载 VCP（日志打印）",
        "普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点）",
    ], 15)
    clock_txt = fc.get("clock", "")
    intc_txt = fc.get("intc", "")
    lowpower_txt = fc.get("lowpower", "")
    prio_txt = sup["prio_desc"]
    tickless_detail = ("Tickless 在 M0/M0+ 上需使用 configUSE_TICKLESS_IDLE=1 与对应 port 的睡眠实现，进入 Stop 前保存/恢复时钟与 SysTick" if bits == 2
                       else "Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复")
    rtos_inst = (
        f"{label}（{meta.get('arch','')}）使用 FreeRTOS-Kernel（常见经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务；"
        f"任务由 xTaskCreate/osThreadNew 创建，调度器由 vTaskStartScheduler/osKernelStart 启动；"
        f"{prio_txt}；HAL 时基（HAL_IncTick/HAL_GetTick）与 FreeRTOS SysTick 需明确分工（HAL 改用 TIM6/TIM7 或在 SysTick_Handler 中按版本协调）。")
    if is_mp1:
        rtos_inst += " STM32MP1 为异构双核：Cortex-A7 运行 OpenSTLinux（Linux 调度/PREEMPT_RT），Cortex-M4 运行 HDC 固件与 FreeRTOS，两侧经 IPCC/RPMSG/OpenAMP 与资源管理器协同。"
    if is_wb:
        rtos_inst += " STM32WB 为双核：Cortex-M4F 应用核运行 FreeRTOS，Cortex-M0+ 射频核运行无线协议栈，双核经 IPCC/HSEM 通信，协议栈中断优先级由无线栈保留。"
    if is_wl:
        rtos_inst += " STM32WL 为单核 Cortex-M4（含 Sub-GHz 射频），FreeRTOS 运行在 M4 上，射频栈中断优先级按 ST 无线协议栈约定保留。"
    if is_dual_h7:
        rtos_inst += " STM32H745/747 为异构双核（M7 + M4），两核各自可运行 RTOS，共享外设/GPIO 需用 HSEM 硬件信号量仲裁。"
    rtos = B(
        inst=rtos_inst,
        pins=pins,
        regs=noforb(dedup([
            f"FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS={bits}）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE",
            ("F0（Cortex-M0）无 SCB->VTOR，向量表重定位需通过启动地址/SYSCFG 重映射（按 RM0360）" if is_f0
             else "SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组）"),
            "SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基）",
            "RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位）",
            "基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）",
            "PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）",
        ] + timer_regs[:4] + lp_regs[:2])),
        apis=["xTaskCreate() / osThreadNew()", "vTaskDelay() / osDelay()", "vTaskDelayUntil()",
              "xQueueCreate() / osMessageQueueNew()", "xSemaphoreCreateMutex() / osMutexNew()",
              "xSemaphoreCreateBinary() / osSemaphoreNew()", "xEventGroupCreate()", "xTaskNotifyGive()",
              "xTaskGetTickCount()", "vTaskStartScheduler() / osKernelStart()",
              "uxTaskGetStackHighWaterMark()", "HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()",
              "HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）"],
        errs=noforb(errs_base + [
            "FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误",
            "在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault",
            "HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常",
            "xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）",
            "HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）",
        ]),
        note=(f"{label} 的 NVIC 优先级位数为 {bits} bit（{1 << bits} 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，"
              f"任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；"
              f"{tickless_detail}；FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计。"),
        cmds=cmds_all,
    )
    irq_cmds = dedup(cmds_all[:6] + [
        "arm-none-eabi-objdump -d build/firmware.elf | grep -A12 %s_IRQHandler" % (
            "EXTI0" if key not in ("stm32-f0", "stm32-g0", "stm32-l0") else "EXTI0_1"),
        "arm-none-eabi-readelf -S build/firmware.elf | grep -E 'isr_vector|text'",
    ])
    interrupt = B(
        inst=(f"{label} 中断控制器与优先级：{intc_txt} {prio_txt}；"
              f"EXTI 线经端口选择寄存器映射 GPIO，GPIO 中断在 HAL_GPIO_EXTI_Callback 中按引脚位处理并清 EXTI 挂起标志；"
              f"进入 ISR 默认屏蔽同/低优先级中断（Cortex-M），高优先级 ISR 可抢占低优先级 ISR。"),
        pins=dedup([p for p in meta.get("pins", []) if "EXTI" in p or "PA0" in p or "按键" in p][:5] + pins[:5], 12),
        regs=noforb(dedup([
            "NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）",
            ("NVIC 仅 2 bit/4 级优先级，M0/M0+ 无抢占/子优先级分组（SCB->AIRCR.PRIGROUP 不适用）" if bits == 2
             else "SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置）"),
            "EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）",
            "SysTick->CTRL（异常处理与节拍中断）",
            "SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）",
            ("PRIMASK（M0/M0+ 仅提供 PRIMASK 关中断临界区，无高优先级屏蔽寄存器）" if bits == 2
             else "PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用）"),
        ] + timer_regs[:3])),
        apis=["HAL_NVIC_SetPriority()", "HAL_NVIC_EnableIRQ()", "HAL_NVIC_DisableIRQ()",
              "HAL_NVIC_SetPriorityGrouping()", "HAL_GPIO_EXTI_Callback()", "__HAL_GPIO_EXTI_CLEAR_IT()",
              "__disable_irq() / __enable_irq()", "NVIC_SetPriority() / NVIC_EnableIRQ()",
              "taskENTER_CRITICAL() / taskEXIT_CRITICAL()", "xQueueSendFromISR() / portYIELD_FROM_ISR()",
              "HAL_NVIC_ClearPendingIRQ()"],
        errs=noforb(errs_base[:4] + [
            "中断反复进入（EXTI->PR 或外设状态标志未清）",
            "ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁",
            "优先级分组设置与 FreeRTOS 期望不一致导致临界区失效",
            "共享中断/未使能 NVIC 导致回调不进",
        ]),
        note=(f"{label} 的 NVIC 实现 {bits} bit 优先级（{1 << bits} 级），数值越小优先级越高；"
              f"FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，"
              f"最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；"
              f"EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；"
              f"{'M0/M0+ 无优先级分组且仅 4 级优先级，不能照搬更高优先级位宽系列的分组代码' if bits == 2 else '按 RM 设置分组后统一初始化各外设优先级'}。"),
        cmds=irq_cmds,
    )
    pin_clock = dedup([p for p in meta.get("pins", []) if re.search(r"PA0|OSC|HSE|晶振|SWD|LED", p)][:4] + [
        "HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）",
        "LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）",
        "MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）",
        "SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）",
    ], 8)
    clock = B(
        inst=(f"{label} 时钟树：{clock_txt}；系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2；"
              f"定时器时钟在 APB 分频不为 1 时通常为 PCLK 的 2 倍（H7 等另有 TIMPRE 配置，按系列 RM 核对）；"
              f"LSE/LSI 供 RTC、IWDG 与低功耗唤醒，MCO 可输出内部时钟供示波器测量。"),
        pins=pin_clock,
        regs=noforb(dedup([
            "RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）",
            "RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域）",
            "RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能）",
            "RCC->CSR（LSI/LSE 就绪、复位标志）",
            "FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整）",
            "RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM）",
            "MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM）",
        ] + lp_regs[:3] + timer_regs[:3])),
        apis=["HAL_RCC_OscConfig()", "HAL_RCC_ClockConfig()", "HAL_RCC_GetSysClockFreq()",
              "HAL_RCC_GetHCLKFreq()", "HAL_RCC_GetPCLK1Freq()", "HAL_RCC_GetPCLK2Freq()",
              "__HAL_RCC_GPIOA_CLK_ENABLE()", "__HAL_RCC_TIMx_CLK_ENABLE()", "SystemCoreClockUpdate()",
              "HAL_RCC_MCOConfig()", "HAL_SYSTICK_Config()", "HAL_InitTick()"],
        errs=noforb(errs_base[:3] + [
            "PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定",
            "HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）",
            "Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误",
            "未开外设时钟导致寄存器写入无效",
            "LSI 偏差导致 IWDG 超时与预期不符",
        ]),
        note=(f"{label} 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；"
              f"APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；"
              f"低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；MCO 引脚可用于实测验证。"),
        cmds=dedup(cmds_all[:5] + ["STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4  # RCC 寄存器读回，地址按系列 RM 核对"]),
    )
    lsi_txt = "LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同）"
    wdt_inst = (f"{label} 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI；{lsi_txt}）"
                f"+ WWDG（窗口看门狗，PCLK1 经 4096 分频与预分频驱动 7-bit 递减计数器，需在窗口内刷新，支持早期唤醒中断 EWI）"
                f"+ 复位标志与调试冻结（DBGMCU）；{lowpower_txt[:90] if lowpower_txt else ''}")
    if is_wb:
        wdt_inst += " STM32WB 的 Stop 前需经 IPCC 通知射频核，看门狗与低功耗配合以应用核 M4 为准。"
    if is_wl:
        wdt_inst += " STM32WL 的 Stop 唤醒源包含射频事件，IWDG 运行在低功耗域按 RM 核对。"
    if is_mp1:
        wdt_inst += " STM32MP1 的 A7 侧使用 Linux watchdog（/dev/watchdog 与 systemd），M4 侧使用 IWDG1/2，两侧复位域与资源管理器配置需一致。"
    watchdog = B(
        inst=wdt_inst,
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"NRST|PB|LED|SWD", p)][:4] + [
            "NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）",
            "普通 GPIO 喂狗心跳测试点（在关键任务中翻转）",
            "SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置）",
            "独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO",
        ], 8),
        regs=noforb(dedup([
            "IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）",
            "IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）",
            "WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）",
            "RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）",
            "DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）",
            "PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）",
        ] + lp_regs[:2])),
        apis=["HAL_IWDG_Init()", "HAL_IWDG_Refresh()", "HAL_WWDG_Init()", "HAL_WWDG_Refresh()",
              "HAL_WWDG_EarlyWakeupCallback()", "__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)",
              "__HAL_RCC_CLEAR_RESET_FLAGS()", "__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)",
              "HAL_DBGMCU_EnableDBGStopMode()  # 按系列 HAL 核对"],
        errs=noforb(errs_base[:3] + [
            "IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）",
            "WWDG 复位（刷新早于窗口或晚于 0x40 下溢）",
            "调试器连接时看门狗仍复位（DBGMCU 冻结未配置）",
            "IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）",
            "复位原因未清除导致启动逻辑反复进入错误分支",
        ]),
        note=(f"{label} 的 IWDG 由 LSI 驱动，{lsi_txt}，超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；"
              f"IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；"
              f"调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；复位后读取 RCC->CSR 标志并清除，记录复位原因。"),
        cmds=dedup(cmds_all[:5] + ["STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4  # IWDG 寄存器读回，按系列地址核对"]),
    )
    if is_mp1:
        sched_inst = (f"{label} 调度分为两层：Cortex-A7 运行 Linux（CFS/SCHED_FIFO/RR/DEADLINE，PREEMPT_RT 需对应内核配置），"
                      f"Cortex-M4 运行 FreeRTOS 实时任务；A7 与 M4 经 IPCC/RPMSG 通信，实时性需分别测量 Linux 侧 cyclictest 与 M4 侧任务抖动。")
    elif is_wb:
        sched_inst = (f"{label} 的 FreeRTOS 调度运行在 Cortex-M4F 应用核，优先级 {1 << bits} 级；无线协议栈在 M0+ 射频核并有保留中断优先级，"
                      f"应用任务不得长时间关中断或抢占协议栈关键临界区。")
    elif is_wl:
        sched_inst = (f"{label} 的 FreeRTOS 调度运行在单核 Cortex-M4，优先级 {1 << bits} 级；Sub-GHz 协议栈中断优先级按 ST 约定保留，"
                      f"应用任务需为射频收发中断让路。")
    elif is_dual_h7:
        sched_inst = (f"{label} 的 FreeRTOS 调度可在 M7 与 M4 两个核分别运行，各核有独立 NVIC/调度器；共享外设与 GPIO 需用 HSEM 仲裁，"
                      f"实时任务优先放在 M7（或按功耗/负载拆分到 M4），并分别测量两核上下文切换与任务抖动。")
    else:
        sched_inst = (f"{label} 的 FreeRTOS 抢占式调度器按任务优先级（{1 << bits} 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，"
                      f"同优先级时间片由 configUSE_TIME_SLICING/configTICK_RATE_HZ 控制；"
                      f"{'CPU 负载、上下文切换与抖动用 GPIO 翻转与运行统计测量（M0/M0+ 无 SWO/ITM）。' if is_m0 else 'CPU 负载、上下文切换与抖动用 GPIO 翻转、SWO/ITM 或运行统计测量。'}")
    sched_pin_trace = ("GPIO 翻转测量点（M0/M0+ 无 SWO/ITM，用于任务切换/中断追踪）" if is_m0
                       else "SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪")
    sched_fpu_err = ("浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号）" if has_fpu
                     else "中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈）")
    scheduling = B(
        inst=sched_inst,
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"LED|PA0|PA5|SWD", p)][:4] + [
            "普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）",
            sched_pin_trace,
            "USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList）",
            "3V3 电源去耦（高主频/双核瞬态）",
        ], 8),
        regs=noforb(dedup([
            "FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE",
            "configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW",
            "SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）",
            "DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）",
            "ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出）",
        ] + lp_regs[:2])),
        apis=["vTaskDelay()", "vTaskDelayUntil()", "xTaskGetTickCount()", "uxTaskGetStackHighWaterMark()",
              "vTaskGetRunTimeStats()", "vTaskList()", "eTaskGetState()", "vTaskPrioritySet()",
              "osDelay() / osThreadGetCount()", "HAL_GPIO_WritePin()（任务心跳引脚）",
              "DWT->CYCCNT（周期计数，按内核支持）", "HAL_SuspendTick() / HAL_ResumeTick()"],
        errs=noforb(errs_base[:3] + [
            "vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期",
            "高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）",
            "栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）",
            sched_fpu_err,
            "HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死",
        ]),
        note=(f"{label} 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，"
              f"用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；"
              f"M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；M3/M4/M7 可用 DWT/SWO；"
              f"实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级。"),
        cmds=dedup(cmds_all[:6] + ["arm-none-eabi-objdump -d build/firmware.elf | grep -A8 vTaskDelay"]),
    )
    return {"rtos": rtos, "interrupt": interrupt, "clock": clock, "watchdog": watchdog, "scheduling": scheduling}


# ===================================================================== RP2040 / RP2350
def _rp_profile(key, variant, meta):
    meta = meta_for(key, variant)
    label = "RP2350" if key == "rp2350" else "RP2040"
    sup = support_for(key, variant)
    board_txt = "RP2350 双核 Cortex-M33（Arm）或双核 Hazard3（RISC-V）" if key == "rp2350" else "RP2040 双核 Cortex-M0+"
    prio = sup["prio_desc"]
    cmds = dedup(meta.get("commands", []) + [
        "cmake -G Ninja -B build -DPICO_BOARD=%s -DPICO_SDK_PATH=$PICO_SDK_PATH" % ("pico2" if key == "rp2350" else "pico"),
        "ninja -C build", "picotool info -a build/blink.uf2",
        "openocd -f interface/cmsis-dap.cfg -f target/%s.cfg" % ("rp2350" if key == "rp2350" else "rp2040"),
        "arm-none-eabi-size build/blink.elf",
    ])
    pins = dedup(meta.get("pins", [])[:10] + [
        "GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚）",
        "SWDIO/SWCLK 调试（或 USB BOOTSEL 下载）",
        "3V3/VSYS/GND 电源（去耦，双核/无线瞬态余量）",
    ], 14)
    unicoded = ("" if key == "rp2040" else " Arm 构建使用 Cortex-M33 移植，RISC-V 构建需使用对应 RISC-V 移植并核对 SMP 支持")
    rtos = B(
        inst=(f"{label}（{board_txt}）运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 配置 configNUMBER_OF_CORES=2 与单核模式）；"
              f"任务由 xTaskCreate 创建，调度器由 vTaskStartScheduler 启动；双核同步可用 SDK 的 multicore FIFO（SIO FIFO）与硬件自旋锁（SIO spinlocks）；{unicoded}。"),
        pins=pins,
        regs=["FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE",
              "SIO->FIFO_ST / FIFO_WR / FIFO_RD（双核核间 FIFO）",
              "SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理）",
              "SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问）",
              "TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3",
              "WATCHDOG->CTRL / TICK / LOAD（看门狗）"] + meta.get("timer_regs", [])[:3],
        apis=["xTaskCreate()", "vTaskDelay()", "vTaskDelayUntil()", "xQueueCreate()", "xSemaphoreCreateMutex()",
              "xSemaphoreCreateBinary()", "xTaskGetTickCount()", "uxTaskGetStackHighWaterMark()",
              "multicore_fifo_push_blocking() / multicore_fifo_pop_blocking()",
              "spin_lock_claim() / spin_lock_blocking() / spin_unlock()",
              "multicore_launch_core1()（SDK 直接启动核 1，与 FreeRTOS SMP 二选一，按工程核对）"],
        errs=["xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足）",
              "configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级）",
              "panic: ...（assert/内存越界/硬 fault）",
              "硬件自旋锁未释放导致另一核死锁（claim 后必须 unlock）",
              "双核 FIFO 阻塞且另一核未启动/已停导致挂起",
              "hardware_alarm_claim: no free alarms（alarm 池耗尽）"] + meta.get("errors", [])[:2],
        note=(f"{label} 的 FreeRTOS 栈以字计，{board_txt} 的 SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 状态；"
              f"硬件自旋锁只有有限通道（SIO spinlock 表），需统一分配并禁止在中断/持有锁时长阻塞；"
              f"SMP 下两核都可运行任务，实时控制可用 xTaskCreatePinnedToCore 或任务亲和性绑定到指定核，"
              f"并注意 SDK alarm 池、PIO 与 DMA 通道在两核间的共享与互斥。"),
        cmds=cmds,
    )
    intc_txt = meta.get("intc", "")
    interrupt = B(
        inst=(f"{label} 中断体系：{intc_txt} {prio}；GPIO 中断经 IO_BANK0 INTR0–3 汇聚到 NVIC，"
              f"每个 GPIO 可在 PROC0/PROC1 各自的中断使能/强制寄存器中配置；ISR 内清 GPIO 中断状态（IO_BANK0 INTRx）并调用 portYIELD_FROM_ISR 触发任务切换。"),
        pins=dedup([p for p in meta.get("pins", []) if "GPIO" in p][:7] + [
            "GPIO 中断输入（普通 GPIO，边沿/电平触发）",
            "调试测试点：ISR 入口/出口翻转 GPIO 测延迟",
            "SWD/USB 调试与日志（保留）",
        ], 12),
        regs=["IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS",
              "IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动）",
              "NVIC->ISER / IPR（使能与优先级）",
              "TIMER->INTR / INTE / INTF（alarm 中断）",
              "PWM->INTR（PWM 计数回绕中断）",
              "PIO->IRQ（PIO 中断，按 PIO 实例）"] + meta.get("irq", [])[:2],
        apis=["gpio_set_irq_enabled_with_callback()", "gpio_set_irq_enabled()", "gpio_acknowledge_irq()",
              "irq_set_enabled() / irq_set_priority()", "irq_set_exclusive_handler()",
              "xQueueSendFromISR() / vTaskNotifyGiveFromISR()", "portYIELD_FROM_ISR()",
              "taskENTER_CRITICAL() / taskEXIT_CRITICAL()"],
        errs=["中断反复进入（未清 IO_BANK0 INTRx 状态）",
              "GPIO 中断注册重复/回调冲突（gpio_set_irq_enabled_with_callback 全局回调）",
              "ISR 中调用非 FromISR API 触发 configASSERT",
              "共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突",
              "GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效"] + meta.get("errors", [])[:2],
        note=((f"RP2040 的 Cortex-M0+ 仅 4 级中断优先级（2 bit）；" if key == "rp2040"
               else f"RP2350 的 Arm Cortex-M33 构建按 NVIC 实现配置优先级，RISC-V 构建使用 PLIC/CLINT 语义；") +
              f"GPIO 中断汇聚到 IO_IRQ_BANK0，TIMER/PWM/PIO 各自独立中断；"
              f"FreeRTOS 下 ISR 必须使用 FromISR API，GPIO 中断在回调内清状态；"
              f"SDK 的 alarm 池、PIO 与 DMA 中断也会占用 NVIC 通道，实时任务优先级规划时需统一列出所有中断源。"),
        cmds=dedup(cmds[:6] + ["arm-none-eabi-objdump -d build/blink.elf | grep -A10 IO_IRQ_BANK0"]),
    )
    clock = B(
        inst=(f"{label} 时钟树：{meta.get('clock','')}；片内振荡器 ROSC + 外部 12 MHz XOSC 经 PLL 产生系统时钟，"
              f"CLOCKS 控制器分发 clk_sys/clk_peri/clk_usb/clk_adc 等；TIMER 为 64-bit 微秒计数器，RC 振荡器供看门狗/低功耗。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"GPIO|XOSC|SWD|BOOTSEL", p)][:5] + [
            "XOSC 晶振引脚（板载 12 MHz，按板卡原理图）",
            "GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表）",
            "SWD/USB 调试（保留）",
            "3V3 电源去耦（PLL/时钟切换瞬态）",
        ], 8),
        regs=["CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能）",
              "CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频）",
              "CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读）",
              "XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时）",
              "PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM）",
              "RESETS->RESET / RESET_DONE（外设复位控制）"] + meta.get("lp_regs", [])[:2],
        apis=["set_sys_clock_khz() / set_sys_clock_pll()", "clock_get_hz()",
              "clock_gpio_init()", "sleep_run_from_xosc()", "sleep_goto_dormant_until_pin()"]
              + ([p for p in meta.get("apis", []) if "powman" in p.lower() or "sleep" in p.lower()][:2] if key == "rp2350" else []),
        errs=["XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题）",
              "时钟切换时未等待目标时钟稳定导致外设异常",
              "clk_peri 频率变化导致 UART 波特率/SPI 时钟错误",
              "PLL 配置超出手册范围/未锁定即切换导致跑飞",
              "clock_gpio_init 配置到非支持 GPIO 导致无输出"] + meta.get("errors", [])[:2],
        note=(f"{label} 默认运行在片内 ROSC/PLL 配置（{meta.get('clock','')}），可提升/降低 clk_sys 并使用 clk_gpout 输出到 GPIO 供示波器实测；"
              f"修改系统时钟后必须同步重算 clk_peri 下游的 UART/SPI/I2C 分频与 TIMER 假设；"
              f"XOSC 起振失败会阻塞时钟初始化，需检查晶振与负载电容；Dormant/低功耗切换前按 SDK 保存/恢复时钟与外设状态。"),
        cmds=dedup(cmds[:5] + ["picotool info -a build/blink.uf2"]),
    )
    wdt_extra = "；RP2350 另有 POWMAN AON Timer 可在低功耗域计时唤醒（按 TRM）" if key == "rp2350" else ""
    watchdog = B(
        inst=(f"{label} 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCHDOG_LOAD 重载值 24-bit 递减计数；"
              f"超时后复位芯片/核）+ pico-sdk 的 watchdog_enable()/watchdog_update() 封装 + 软件任务心跳监控；{wdt_extra}。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"SWD|BOOTSEL|3V3", p)][:3] + [
            "普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活）",
            "调试串口/USB（保留看门狗复位前的日志）",
            "3V3 电源去耦（与 Brownout/欠压复位区分）",
            "外部看门狗芯片（可选，接 RUN/复位脚）",
        ], 8),
        regs=["WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM）",
              "WATCHDOG->LOAD（重载值，24-bit 递减）",
              "WATCHDOG->REASON（上次复位原因位）",
              "WATCHDOG->TICK（tick 生成与分频）",
              "PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对）"] + meta.get("lp_regs", [])[:2],
        apis=["watchdog_enable()", "watchdog_update()", "watchdog_hw->ctrl / watchdog_hw->load（寄存器访问）",
              "watchdog_reboot()", "watchdog_get_reason()  # 按 pico-sdk 版本核对",
              "save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口）"],
        errs=["看门狗复位（喂狗任务被高优先级任务饿死或阻塞）",
              "调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停）",
              "看门狗重载值/时钟分频算错导致超时偏离预期",
              "看门狗复位后未读取/清除 REASON 导致误判启动原因",
              "低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置"] + meta.get("errors", [])[:2],
        note=(f"{label} 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时配置需留公差余量；"
              f"喂狗应由存活的关键任务完成并用心跳/事件确认其他任务状态，而不是无条件中断喂狗；"
              f"调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产必须验证不冻结场景；复位后读取 WATCHDOG->REASON 并记录。"),
        cmds=dedup(cmds[:5] + ["openocd -f interface/cmsis-dap.cfg -f target/%s.cfg" % ("rp2350" if key == "rp2350" else "rp2040")]),
    )
    scheduling = B(
        inst=(f"{label} 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToCore 或亲和性 API，按 FreeRTOS 版本核对），"
              f"同优先级时间片轮转；也可只用单核（configNUMBER_OF_CORES=1）并手动启动第二核执行独立任务；任务切换时间与抖动用 GPIO 翻转 + 逻辑分析仪或 TIMER 测量。"),
        pins=dedup([p for p in meta.get("pins", []) if "GPIO" in p][:6] + [
            "普通 GPIO 心跳/切换测试点（两核各一个测试点）",
            "SWD/USB 调试（断言/日志/panic 输出）",
            "3V3 电源去耦",
        ], 8),
        regs=["FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING",
              "configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW",
              "SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）",
              "TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量）",
              "SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3）",
              "WATCHDOG->CTRL（调度卡死时的最后防线）"],
        apis=["vTaskDelay()", "vTaskDelayUntil()", "xTaskGetTickCount()", "uxTaskGetStackHighWaterMark()",
              "vTaskGetRunTimeStats()", "vTaskList()", "xTaskCreatePinnedToCore()  # 按 FreeRTOS 版本/移植核对",
              "taskYIELD()", "get_core_num()（SDK 查询当前核）", "time_us_64()（TIMER 微秒时间戳）",
              "multicore_fifo_push_blocking()  # 非 SMP 跨核模式"],
        errs=["双核负载不均或共享资源竞争导致周期性抖动",
              "任务绑核后目标核被高优先级任务占满",
              "SMP 下未使用锁保护共享全局变量/外设导致竞态",
              "alarm_pool 资源耗尽导致 add_alarm_in_ms 失败",
              "栈水位不足在中断嵌套/打印时溢出"] + meta.get("errors", [])[:2],
        note=(f"{label} 的双核调度需要同时关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，"
              f"非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；"
              f"实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；"
              f"alarm_pool 的 4 个 alarm 资源有限，与 FreeRTOS 定时器/软件定时器需统一规划。"),
        cmds=dedup(cmds[:6] + ["arm-none-eabi-objdump -d build/blink.elf | grep -A8 vTaskDelay"]),
    )
    return {"rtos": rtos, "interrupt": interrupt, "clock": clock, "watchdog": watchdog, "scheduling": scheduling}


# ===================================================================== nRF52 / 53 / 54
def _nrf_profile(key, variant, meta):
    meta = meta_for(key, variant)
    label = {"nrf52": "nRF52", "nrf53": "nRF5340", "nrf54": "nRF54"}[key]
    sup = support_for(key, variant)
    v = (variant or "")
    vu = v.upper()
    if key == "nrf52":
        if "52832" in v:
            board_cmd = "nrf52832dk/nrf52832"
        elif "52833" in v:
            board_cmd = "nrf52833dk/nrf52833"
        else:
            board_cmd = "nrf52840dk/nrf52840"
    elif key == "nrf53":
        board_cmd = "nrf5340dk/nrf5340/cpuapp"
    else:
        board_cmd = "nrf54l15dk/nrf54l15/cpuapp" if "H20" not in vu else "nrf54h20dk/nrf54h20/cpuapp"
    cmds = dedup([
        "west --version", f"west build -b {board_cmd} -p", "west build -t menuconfig",
        "west flash --runner nrfjprog", "nrfjprog --ids", "nrfjprog --recover", "nrfutil device list",
        "west build -b nrf5340dk/nrf5340/cpunet -p" if key == "nrf53" else "west build -t run",
        "west debug", "west build -t ram_report", "west build -t rom_report",
    ])
    pins = dedup(meta.get("pins", [])[:9] + [
        "SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link）",
        "普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚）",
        "VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地）",
    ], 13)
    if key == "nrf52":
        rtos_inst = (f"{label}（Cortex-M4F 64 MHz，nRF52840/52833/52832 按 variant）在 nRF Connect SDK v3.0.x 下使用 Zephyr RTOS："
                     f"线程由 k_thread_create/K_THREAD_DEFINE 创建，k_sem/k_mutex/k_msgq/k_timer/k_work 提供同步与定时，"
                     f"调度器启动后 Zephyr 内核按优先级（CONFIG_NUM_COOP_PRIORITIES/CONFIG_NUM_PREEMPT_PRIORITIES）抢占；"
                     f"GPIO 事件经 GPIOTE + PPI 连接，NVIC 3 bit = 8 级优先级。")
    elif key == "nrf53":
        rtos_inst = (f"{label} 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cpuapp）与网络核（cpunet）分别构建镜像；"
                     f"应用核运行用户线程，网络核运行无线协议栈，双核通过 ipc_service / MBOX 与共享内存通信；"
                     f"外设事件经 DPPIC 在本地互连，NVIC 优先级按 Zephyr DTS 配置，支持 TrustZone 安全/非安全分区。")
    elif "H20" in vu:
        rtos_inst = (f"{label}（nRF54H20 多核架构，按 variant 与 PS）在 nRF Connect SDK v3.0.x 下使用 Zephyr RTOS；"
                     f"GRTC 作为低功耗全局实时计数器提供 tick 与超时，DPPIC 连接外设事件/任务，TrustZone 划分安全/非安全中断与外设，线程/IPC 可用 k_thread/k_sem/k_msgq/k_timer。")
    else:
        rtos_inst = (f"{label} 在 nRF Connect SDK v3.0.x 下使用 Zephyr RTOS，Cortex-M33 128 MHz + RISC-V 协处理器；"
                     f"GRTC 作为低功耗全局实时计数器提供 tick 与超时，DPPIC 连接外设事件/任务，TrustZone 划分安全/非安全中断与外设，线程/IPC 可用 k_thread/k_sem/k_msgq/k_timer。")
    if key == "nrf52":
        inter_txt = "GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS）"
        time_txt = "TIMER0–4 与 RTC0–2 时基/比较通道"
        int_extra = "nRF52 GPIOTE/PPI 事件未清导致反复中断"
        stack_txt = "nRF52840 256 KB / nRF52833 128 KB / nRF52832 64 KB"
        gpiote_txt = "GPIOTE 通道有限（按 PS 核对）"
        ipc_api = "nrfx_ppi_channel_alloc()  # nRF52 PPI"
        wdt_cfg_txt = ""
        rtc_irq_line = "RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52）"
        clock_api = "nrfx_timer_init() / nrfx_rtc_init()（nRF52）"
    elif key == "nrf53":
        inter_txt = "GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）"
        time_txt = "应用核/网络核 TIMER 与 RTC 时基/比较通道"
        int_extra = "nRF53 网络核事件未通过 IPC/DPPIC 正确配置导致应用核收不到"
        stack_txt = "应用核 512 KB / 网络核 64 KB"
        gpiote_txt = "GPIOTE0/GPIOTE1 实例（按 PS 核对）"
        ipc_api = "ipc_service_open_instance()  # 多核 IPC"
        wdt_cfg_txt = "应用核/网络核按实例配置看门狗；"
        rtc_irq_line = "RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53）"
        clock_api = "nrfx_timer_init() / nrfx_rtc_init()（nRF53）"
    else:
        inter_txt = "GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）"
        time_txt = "GRTC 全局实时计数与 TIMER 比较通道"
        int_extra = "nRF54 GRTC/DPPIC 中断未在 Devicetree 配置导致不进中断"
        stack_txt = "nRF54L15 256 KB / nRF54H20 512 KB（按核/域）"
        gpiote_txt = "GPIOTE20 等实例（按 PS 核对）"
        ipc_api = "ipc_service_open_instance()  # 多核 IPC"
        wdt_cfg_txt = "按核/实例配置看门狗（nRF54 多核按 PS）；"
        rtc_irq_line = "GRTC->CC[n] / INTEN（低功耗比较中断，按 nRF54 PS）"
        clock_api = "GRTC 相关 nrfx_grtc_* 接口（nRF54）"
    rtos = B(
        inst=rtos_inst,
        pins=pins,
        regs=["Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE",
              "devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点",
              inter_txt,
              time_txt,
              "POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）"] + meta.get("timer_regs", [])[:3],
        apis=["k_thread_create()", "K_THREAD_DEFINE()", "k_sem_give() / k_sem_take()", "k_mutex_lock() / k_mutex_unlock()",
              "k_msgq_put() / k_msgq_get()", "k_timer_start() / k_timer_status_sync()", "k_work_submit()",
              "k_sleep() / k_msleep()", "k_thread_stack_space_get()", "irq_connect_static() / IRQ_CONNECT()",
              "device_is_ready() / wdt_setup() / wdt_feed()", ipc_api],
        errs=[("NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽）" if key == "nrf52"
               else "NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽）"),
              "线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）",
              "中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）",
              "devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败",
              ("网络核镜像缺失导致协议栈/ipc_service 不可用" if key == "nrf53" else
               ("使用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常" if key == "nrf54" else "直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突"))] + meta.get("errors", [])[:2],
        note=(f"{label} 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；"
              f"中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；"
              f"GPIO 事件经 GPIOTE（{gpiote_txt}），"
              f"{'双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设；' if key in ('nrf53', 'nrf54') else 'PPI 可在 CPU 睡眠时连接事件与任务；'}"
              f"线程栈以字节计，{stack_txt}，需按线程数预算。"),
        cmds=cmds,
    )
    interrupt = B(
        inst=(f"{label} 中断体系：{meta.get('intc','')} {sup['prio_desc']}；"
              f"外设事件通过 {inter_txt} 联动，Zephyr 用 IRQ_CONNECT()/DT 中断属性配置优先级与处理函数；"
              f"NVIC 优先级数值越小越高，高优先级 ISR 可抢占低优先级。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"P0|P1|GPIO|NFC|SWD", p)][:7] + [
            "GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数）",
            "逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）",
            "SWD/RTT 调试（保留）",
        ], 12),
        regs=["NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装）",
              "GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS）",
              inter_txt,
              "TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）",
              rtc_irq_line] + meta.get("timer_regs", [])[:2],
        apis=["IRQ_CONNECT() / irq_connect_static()", "irq_enable() / irq_disable()", "irq_lock() / irq_unlock()",
              "k_work_submit()（ISR 延迟处理）", "k_sem_give()（From ISR 可用）",
              "gpio_pin_interrupt_configure_dt()", "gpio_add_callback()",
              "nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable()  # 裸 nrfx 路径"],
        errs=[("GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM）" if key == "nrf52"
               else "GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM）"),
              "中断优先级非法或高于 Zephyr 允许值触发断言",
              "ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言",
              "中断标志/事件未清导致反复进入", int_extra] + meta.get("errors", [])[:2],
        note=(f"{label} 的 NVIC 优先级数值必须满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；"
              f"GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；"
              f"ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；"
              f"{'nRF5340 应用核/网络核各自有中断与事件域，跨核通知经 IPC/MBOX，不可假设共享中断向量；' if key == 'nrf53' else ''}"
              f"修改中断配置后需同时检查 devicetree 的 interrupts 属性与驱动初始化顺序。"),
        cmds=dedup(cmds[:7] + ["west build -t menuconfig"]),
    )
    if key == "nrf54":
        clk_inst = (f"{label} 时钟：{meta.get('clock','')}；HFCLK 64/128 MHz 与 LFCLK 32.768 kHz（LFXO/LFRC），"
                    f"GRTC（Global Real-Time Counter）在低功耗域提供全局计时与比较通道，DPPIC 分发外设事件；"
                    f"POWER/CLOCK 管理 System ON/Idle 与 Global System OFF，唤醒源与 SENSE 配置按 PS。")
        clk_regs = ["CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名）",
                    "GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM）",
                    "POWER->GPREGRET / SYSTEMOFF（低功耗/唤醒）",
                    "DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连）",
                    "RESET/CLOCK 配置：高频晶振与低频源选择（按 devicetree/PS）"]
    else:
        clk_inst = (f"{label} 时钟：{meta.get('clock','')}；HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK 32.768 kHz 可选 LFXO/LFRC/合成时钟；"
                    f"系统时钟选择影响功耗与无线/外设精度，TIMER/RTC 由 HFCLK/LFCLK 派生，低功耗睡眠时 LFCLK 保持运行。")
        clk_regs = ["CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态）",
                    "CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态）",
                    "CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试）",
                    "POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持）",
                    f"RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，{label}）"]
    clock = B(
        inst=clk_inst,
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"XL1|P0.00|P0.01|SWD|GND", p)][:4] + [
            "XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡）",
            "HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）",
            "普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出）",
            "VDD/GND 去耦与 SWD 调试",
        ], 8),
        regs=dedup(clk_regs + meta.get("lp_regs", [])[:3] + meta.get("timer_regs", [])[:2]),
        apis=["clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动）",
              "nrfx_clock_init() / nrfx_clock_enable()  # 裸 nrfx 路径",
              "k_uptime_get() / k_cycle_get_32()", "k_timer_start() / k_sleep()",
              "wdt_setup() / wdt_feed()（看门狗时钟）", clock_api],
        errs=["LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差",
              "HFCLK 未就绪时使用无线/高精度外设出现异常",
              ("nRF54 使用旧 RTC 驱动/寄存器访问导致 HardFault 或配置无效" if key == "nrf54" else "RTC/TIMER 预分频或位宽配置错误导致定时周期偏差"),
              "低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）",
              "时钟校准/晶振频偏未计入导致长时间漂移"] + meta.get("errors", [])[:2],
        note=(("nRF54 的 GRTC 是低功耗全局计数时基，替代旧系列 RTC 作为系统低功耗计时（不要套用旧系列 RTC 驱动）；" if key == "nrf54" else
               f"{label} 的 RTC 使用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 使用 HFCLK 分频；") +
              "LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置）；"
              "无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定；"
              "晶振频偏与负载电容按硬件设计与 PS 核对，" + ("长周期唤醒用 GRTC 校准。" if key == "nrf54" else "长周期唤醒用 RTC 校准。")),
        cmds=dedup(cmds[:6] + ["west build -t menuconfig"]),
    )
    watchdog = B(
        inst=(f"{label} 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 配置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635 魔数），"
              f"时钟来自 32.768 kHz 低频源；Zephyr 通过 wdt 驱动（wdt_setup/wdt_feed/wdt_disable）封装；{wdt_cfg_txt}"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"SWD|P0|3V", p)][:4] + [
            "普通 GPIO 喂狗心跳测试点",
            "RTT/SWD 调试（保留复位前日志）",
            "可选外部看门狗芯片（接复位脚）",
            "VDD/GND 去耦",
        ], 8),
        regs=["WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）",
              "WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）",
              "WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）",
              "Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL"],
        apis=["wdt_setup()", "wdt_feed()", "wdt_disable()", "wdt_add_callback()（按 Zephyr wdt API 版本核对）",
              "nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed()  # 裸 nrfx 路径",
              "k_work_submit()（喂狗任务/延迟处理）", "nrf_power_resetreas_get() / clear()（复位原因）"],
        errs=["看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）",
              "WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）",
              "调试时看门狗复位（CONFIG 暂停调试位未配置）",
              ("多核/双核看门狗未分别处理导致其中一核复位" if key in ("nrf53", "nrf54") else "看门狗通道 RREN 未使能导致喂狗无效"),
              "复位原因未清导致启动误判"] + meta.get("errors", [])[:2],
        note=(f"{label} 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码核对 PS），"
              f"低频源精度有限需留余量；WDT 启动后通常不可软件停止（除非重新配置/复位），"
              f"喂狗应确认关键任务与线程池仍存活；调试可配置暂停位，量产需验证不暂停场景；"
              f"复位后读取 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源。"),
        cmds=dedup(cmds[:6] + ["west build -t menuconfig"]),
    )
    if key == "nrf52":
        sched_inst = ("nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICING 控制；"
                      "单核 Cortex-M4F，无 SMP；CPU 负载/线程栈用 Zephyr thread analyzer/stack info 或 GPIO 心跳测量。")
    elif key == "nrf53":
        sched_inst = ("nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度；"
                      "两核负载与实时性分别评估，跨核通信走 ipc_service/MBOX，调度延迟测量需按核区分（RTT/GPIO 心跳）。")
    else:
        sched_inst = ("nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作/抢占线程与 GRTC 超时；"
                      "CPU 负载、线程栈和延迟用 Zephyr 统计与 GPIO/RTT 测量，低功耗时结合 System ON Idle 与 GRTC 唤醒评估。")
    scheduling = B(
        inst=sched_inst,
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"P0|P1|GPIO|SWD", p)][:5] + [
            "普通 GPIO 线程心跳/切换测试点（DK 排针）",
            "RTT 日志（Zephyr console/RTT，thread analyzer 输出）",
            "SWD 调试（J-Link）",
        ], 8),
        regs=["Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES",
              "CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）",
              "k_thread 优先级与状态（k_thread_priority_set/k_thread_state）",
              ("GRTC 超时与 tick 源" if key == "nrf54" else "TIMER/RTC 超时与 tick 源"),
              "POWER/CLOCK（System ON Idle/System OFF 与唤醒）"],
        apis=["k_sleep() / k_msleep() / k_usleep()", "k_thread_priority_set()", "k_thread_abort()",
              "k_thread_stack_space_get()", "k_thread_runtime_stats_get()  # 按 Zephyr 版本核对",
              "k_timer_start() / k_timer_status_sync()", "k_work_submit()", "k_sched_lock() / k_sched_unlock()",
              "shell_command 注册（threads/kernel 命令，按 NCS 配置）"],
        errs=["协作线程忙等阻塞所有低优先级线程",
              "线程优先级设置非法触发断言",
              "抢占线程栈不足导致内核栈检查失败",
              "k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差",
              "低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短"] + meta.get("errors", [])[:2],
        note=(f"{label} 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，"
              f"用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；"
              f"实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；"
              f"{'nRF5340 需分别评估应用核与网络核负载；' if key == 'nrf53' else ('nRF54 的 GRTC 超时与低功耗状态需按 PS 配置。' if key == 'nrf54' else '单核场景重点关注高优先级线程与低功耗 idle。')}"),
        cmds=dedup(cmds[:6] + ["west build -t menuconfig"]),
    )
    return {"rtos": rtos, "interrupt": interrupt, "clock": clock, "watchdog": watchdog, "scheduling": scheduling}


# ===================================================================== AVR
def _avr_profile(key, variant, meta):
    meta = meta_for(key, variant)
    label = meta.get("label", "AVR")
    sup = support_for(key, variant)
    intc_txt = meta.get("intc", "")
    clock_txt = meta.get("clock", "")
    is_tool = key == "avr-toolchain"
    mcu = {"atmega328p": "atmega328p", "atmega2560": "atmega2560", "atmega32u4": "atmega32u4",
           "attiny": "attiny85", "avr-other": "atmega1284p", "avr-toolchain": "atmega328p"}[key]
    if key == "attiny" and any(x in (variant or "") for x in ("1616", "3216", "412")):
        mcu = "attiny1616"
    if key == "avr-other" and "4809" in (variant or ""):
        mcu = "atmega4809"
    part = {"atmega328p": "m328p", "atmega2560": "m2560", "atmega32u4": "m32u4", "attiny": "t85",
            "avr-other": "m1284p", "avr-toolchain": "m328p"}[key]
    if mcu == "attiny1616":
        part = "t1616"
    if mcu == "atmega4809":
        part = "m4809"
    cmds = dedup(meta.get("commands", []) + [
        f"avr-gcc -mmcu={mcu} -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c",
        f"avr-size --format=avr --mcu={mcu} firmware.elf",
        "avr-objdump -d firmware.elf | grep -A12 __vector_",
        f"avrdude -c usbasp -p {part} -U lfuse:r:-:h -U hfuse:r:-:h",
    ])
    pins = dedup(meta.get("pins", [])[:10] + [
        "外部中断 INT0/INT1 输入引脚（按本型号引脚映射）",
        "ICSP/ISP 或 UPDI 烧录引脚（烧录占用）",
        "UART RX/TX（下载与日志，避免同时接其他负载）",
        "LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换）",
    ], 14)
    ram_short = {"atmega328p": "ATmega328P 仅 2 KB SRAM", "atmega2560": "ATmega2560 8 KB SRAM",
                 "atmega32u4": "ATmega32U4 2.5 KB SRAM", "attiny": "ATtiny 512 B–1 KB SRAM（按型号）",
                 "avr-other": "所选 AVR 1–16 KB SRAM（按型号）", "avr-toolchain": "按目标 AVR 型号 0.5–16 KB SRAM"}[key]
    if is_tool:
        rtos_inst = (f"{label}：avr-gcc 14.2 + avr-libc 2.2.0 编译 FreeRTOS AVR 端口或前后台程序，"
                     f"构建前必须用 -mmcu 指定与目标芯片一致的器件并定义 F_CPU；中断向量名、定时器寄存器与 fuse 时钟配置必须与芯片头文件一致；"
                     f"资源评估：按目标型号 SRAM（如 ATmega328P 2 KB）逐项列出 FreeRTOS 最小任务+堆+ISR 栈占用，超限改用状态机。")
    else:
        if key == "atmega2560":
            ram_txt = "运行 FreeRTOS AVR 移植时 8 KB SRAM 可支撑少量任务，但仍需预算 ISR 栈与 printf 缓冲；"
        else:
            ram_txt = f"运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（{ram_short}），或使用前后台协作式状态机；"
        rtos_inst = (f"{label}（{meta.get('arch','')}）{ram_txt}"
                     f"任务由 xTaskCreate 创建（栈以字计），tick 由 AVR 定时器/看门狗移植提供，configTICK_RATE_HZ 与 CPU 频率需匹配；"
                     f"若使用 Arduino 兼容核心，注意 Timer0 被 millis()/delay() 占用、看门狗被用作 tick 的冲突。")
    rtos = B(
        inst=rtos_inst,
        pins=pins,
        regs=["FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW",
              "SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看）",
              "定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）",
              "WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）",
              "UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）"],
        apis=["xTaskCreate() / vTaskDelay()", "xQueueCreate() / xSemaphoreCreateBinary()",
              "sei() / cli()", "ISR(INT0_vect)", "ISR(TIMER1_COMPA_vect)", "ISR(WDT_vect)",
              "wdt_reset() / wdt_enable()", "sleep_enable() / sleep_cpu()",
              "avr-size --format=avr --mcu=<mcu> firmware.elf", "malloc 避免或改用静态分配"],
        errs=["链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）",
              "中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）",
              "Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准",
              "看门狗复位循环（未喂狗或错误超时档位）",
              "fuse 写错导致外部晶振不起振或 ISP 失效"] + meta.get("errors", [])[:3],
        note=(f"{label} 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；"
              f"FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，{ram_short} 下需避免动态分配、浮点 printf 与大缓冲；"
              f"{'工具链页面以 avr-gcc/avrdude 版本、-mmcu/F_CPU、fuse 与中断向量检查为主；' if is_tool else ''}"
              f"中断优先级由向量地址固定，不能通过软件提高某个中断的硬件优先级。"),
        cmds=cmds,
    )
    interrupt = B(
        inst=(f"{label} 中断体系：{intc_txt} 中断响应最小 4 个时钟周期 + 向量跳转（按 DS），16 MHz 下约数百纳秒级；"
              f"AVR 无硬件优先级嵌套，向量地址越低优先级越高；进入 ISR 自动清 I 位，长 ISR 会阻塞其他中断与定时精度。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"D2|D3|INT|PCINT|PB|PD", p)][:7] + [
            "INT0/INT1 外部中断引脚（PD2/PD3，按封装）",
            "PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）",
            "逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）",
            "ICSP/ISP 与 UART 下载口（保留）",
        ], 12),
        regs=["EICRA / EICRB（INT 触发沿配置，按型号）", "EIMSK / EIFR（外部中断使能与标志清除）",
              "PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）",
              "TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）",
              "SREG（I 位全局中断）/ sei() / cli()", "WDTCSR（看门狗中断/复位）"],
        apis=["ISR(INT0_vect) { ... }", "ISR(PCINT0_vect) { ... }", "ISR(TIMER1_COMPA_vect) { ... }",
              "EICRA |= (1 << ISC01)", "EIMSK |= (1 << INT0)", "PCICR |= (1 << PCIE0)",
              "sei() / cli()", "EIFR |= (1 << INTF0)（写 1 清标志）"],
        errs=["中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）",
              "中断反复进入（标志未清或触发沿为电平/抖动）",
              "ISR 太长导致 millis()/串口丢字节",
              "在 ISR 内调用非可重入函数/阻塞延时导致异常",
              "向量名与 -mmcu 不匹配导致编译失败或跑到错误入口"] + meta.get("errors", [])[:2],
        note=(f"{label} 没有 NVIC 优先级分组，所有中断共享固定向量优先级；进入 ISR 后 I 位清零，如需嵌套必须手动 sei() 并评估栈与重入；"
              f"外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件核对；"
              f"ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务。"),
        cmds=dedup(cmds[:6] + ["avr-objdump -d firmware.elf | grep -A10 __vector_1"]),
    )
    clock = B(
        inst=(f"{label} 时钟：{clock_txt}；可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，"
              f"经 CKDIV8 分频得到系统时钟；定时器时钟 = F_CPU / 预分频，UART 波特率由 UBRR 与 F_CPU 计算，时钟源配置错误会导致定时/串口全面偏差。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"XTAL|晶振|D0|D1|LED", p)][:4] + [
            "XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡）",
            "CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟）",
            "定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期）",
            "5V 电源与 100nF 去耦（晶振起振稳定）",
        ], 8),
        regs=["CLKPR（时钟预分频，需 CLKPCE 时序）", "时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）",
              "TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）",
              "TCNT/OCR/ICR（计数与比较/捕获值）", "TIMSK/TIFR（中断使能与标志）",
              "UBRR0（UART 波特率，由 F_CPU 与 U2X 决定）"],
        apis=["clock_prescale_set(clock_div_1)  # avr-libc（需正确 fuse）",
              "TCCR1B = (1 << WGM12) | (1 << CS11)", "OCR1A = 16000000UL / (2 * 8 * 1000) - 1",
              "TCCR1A = (1 << COM1A1) | (1 << WGM10)", "UBRR0 = F_CPU / 16 / BAUD - 1",
              "avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟）"],
        errs=["外部晶振 fuse 写错导致 ISP 时钟失效/无法下载",
              "定时器初值按错误 F_CPU/分频计算导致周期偏差",
              "UART 波特率误差过大（F_CPU 与晶振频率不匹配）",
              "CKDIV8 熔丝默认分频导致实际主频为标称 1/8",
              "定时器预分频位写错导致定时器不计数"] + meta.get("errors", [])[:2],
        note=(f"{label} 的时钟源由 fuse 决定（外部晶振 vs 内部 RC），修改 fuse 前先读回并记录，错误时钟 fuse 会导致芯片无法 ISP 下载；"
              f"定时器分频/比较值必须按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出；"
              f"UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测核对；"
              f"启用看门狗/睡眠时需同时检查 WDT 时钟源（独立 128 kHz RC）与 fuse。"),
        cmds=dedup(cmds[:6] + [f"avrdude -c usbasp -p {part} -U lfuse:r:-:h -U hfuse:r:-:h"]),
    )
    watchdog = B(
        inst=(f"{label} 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 核对），"
              f"写 WDCE/WDE 需在 4 个时钟周期内完成解锁时序；支持 WDT 中断（WDT_vect）与系统复位、睡眠模式下可作唤醒源；"
              f"注意部分核心/RTOS 移植启用看门狗作为 tick 时与看门狗复位用途冲突。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"RESET|RST|D2|PB|PD", p)][:4] + [
            "RESET 复位引脚（看门狗复位观测）",
            "普通 GPIO 喂狗心跳测试点",
            "ISP/UART 下载口（保留复位前日志）",
            "5V 电源去耦",
        ], 8),
        regs=["WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）", "MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）",
              "SREG（I 位，中断模式喂狗时）", "SMCR / MCUCR（睡眠模式与看门狗唤醒）",
              "fuse 高位（WDTON 常开看门狗选项，按型号）"],
        apis=["wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()  # avr-libc <avr/wdt.h>",
              "ISR(WDT_vect)", "MCUSR 读取并清零 WDRF", "sleep_enable() / sleep_cpu() / sleep_disable()",
              "cli() / sei()（配置 WDTCSR 解锁时序）"],
        errs=["看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF）",
              "写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效",
              "看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位",
              "睡眠模式唤醒后忘记重新配置定时器/看门狗",
              "avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）"] + meta.get("errors", [])[:2],
        note=(f"{label} 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），"
              f"配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；"
              f"启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF；"
              f"若核心/RTOS 移植使用看门狗作为 tick 源，则不能同时把它当独立的系统看门狗使用，需改用外部看门狗或调整方案。"),
        cmds=dedup(cmds[:6] + [f"avrdude -c usbasp -p {part} -U hfuse:r:-:h"]),
    )
    scheduling = B(
        inst=(f"{label} 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），"
              f"若使用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈与堆占用 SRAM 且上下文切换耗时随主频；"
              f"任务周期/抖动用 GPIO 翻转 + 逻辑分析仪或 16-bit Timer1 计数测量。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"LED|D13|PB|PD", p)][:5] + [
            "普通 GPIO 任务心跳测试点（D13/LED 或排针）",
            "UART TX 日志（任务状态/周期计数输出）",
            "逻辑分析仪（测量 ISR/任务抖动）",
            "5V 电源与按键输入",
        ], 8),
        regs=["FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING",
              "SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查）",
              "TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）",
              "TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突）",
              "PCICR/EIMSK（事件输入）"],
        apis=["vTaskDelay() / vTaskDelayUntil()", "xTaskGetTickCount()", "uxTaskGetStackHighWaterMark()",
              "millis() / micros()  # Arduino 核心；与 FreeRTOS tick 源冲突需核对",
              "TCNT1 读取（16-bit 周期测量）", "sleep_mode()（空闲时低功耗）",
              "ISR(INT0_vect) / 主循环事件标志（前后台调度）"],
        errs=["主循环阻塞导致事件响应超时/按键丢事件",
              "ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂）",
              "Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱",
              "RAM 不足导致 FreeRTOS 堆/任务栈溢出",
              "忙等延时阻塞其他任务/事件处理"] + meta.get("errors", [])[:2],
        note=(f"{label} 的单核 AVR 没有 SMP/硬件任务调度；FreeRTOS 移植在 8-bit 上上下文切换开销与 RAM 压力大，"
              f"控制周期 >1 ms 的应用优先用定时器中断节拍 + 主循环状态机；"
              f"任务/事件周期测量用 GPIO 翻转配逻辑分析仪，或用 Timer1 输入捕获/计数；"
              f"共享变量需关中断保护或用 volatile 标志 + 单生产者单消费者环形缓冲。"),
        cmds=dedup(cmds[:6] + ["avr-objdump -d firmware.elf | grep -A8 TIMER1_COMPA"]),
    )
    return {"rtos": rtos, "interrupt": interrupt, "clock": clock, "watchdog": watchdog, "scheduling": scheduling}


# ===================================================================== 8051
def _mcs_profile(key, variant, meta):
    meta = meta_for(key, variant)
    label = meta.get("label", "8051")
    sup = support_for(key, variant)
    cmds = dedup(meta.get("commands", []) + [
        "sdcc --version", "sdcc -mmcs51 --model-large -o firmware.ihx main.c",
        "packihx firmware.ihx > firmware.hex",
        "stcgal -P %s -p /dev/ttyUSB0 firmware.hex" % ("stc8" if key == "stc8" else ("stc15" if key == "stc15" else "stc89")),
        "s51 -t 8051 firmware.ihx",
        "sdobjcopy -O ihex firmware.ihx firmware.hex",
    ])
    pins = dedup(meta.get("pins", [])[:9] + [
        "P3.2/INT0 与 P3.3/INT1（外部中断输入，按键/编码器）",
        "P3.0/RXD 与 P3.1/TXD（串口下载/日志，TX/RX 交叉共地）",
        "P1/P2 普通 IO（LED/按键，P0 开漏需上拉排阻）",
        "XTAL1/XTAL2 晶振与 RST 复位（按板卡），VCC/GND 去耦",
    ], 13)
    rtos = B(
        inst=(f"{label}（{meta.get('arch','')}）通常采用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸受 RAM/ROM 限制）；"
              f"FreeRTOS 等大型 RTOS 在经典 8051 上资源不足，不直接推荐；"
              f"中断可抢占总线优先级，但任务切换无硬件支持，共享变量需关中断或原子操作保护。"),
        pins=pins,
        regs=["IE（0xA8，EA/ET1/EX1/ET0/EX0/ES）", "TMOD（0x89，定时器模式）/ TCON（0x88，TR/TF/IT 位）",
              "TH0/TL0（0x8C/0x8A）、TH1/TL1（0x8D/0x8B）", "SCON（0x98）/ SBUF（0x99）（串口日志）",
              "IP（0xB8）/ IPH（按型号）中断优先级", "SP（0x81）/ 内部 RAM 栈与 __using 寄存器组"] + meta.get("timer_regs", [])[:2],
        apis=["void timer0_isr(void) interrupt 1", "void int0_isr(void) interrupt 0",
              "EA = 1; ET0 = 1; TR0 = 1;", "TMOD = 0x01; TH0 = ...; TL0 = ...;",
              "IE |= 0x82;（串口中断）", "SDCC __sfr / __sbit 定义", "Keil C51 sfr/sbit/interrupt N",
              "data/idata/xdata 存储类型选择（资源预算）"],
        errs=["中断服务函数未正确声明 interrupt 号/寄存器组导致无法进入或现场破坏",
              "内部 RAM 不足/栈溢出（递归、大数组、多任务栈）",
              "主循环阻塞导致定时事件/串口接收丢失",
              "共享变量在 ISR 与主循环间竞争（字节撕裂）",
              "SDCC/Keil 语法差异（__interrupt vs interrupt）导致编译失败"] + meta.get("errors", [])[:2],
        note=(f"{label} 的单核 8-bit 开发以事件标志 + 状态机为主：ISR 只置标志/入环形缓冲，主循环按节拍轮询；"
              f"若使用 RTX51 Tiny 需按 Keil 文档配置任务数与栈，并确认芯片内部 RAM/XRAM 资源；"
              f"函数可重入与寄存器组切换（using）必须在中断与主循环共享调用链上核对；"
              f"中断号与向量地址按本型号芯片手册核对。"),
        cmds=cmds,
    )
    interrupt = B(
        inst=(f"{label} 中断体系：{meta.get('intc','')} {sup['prio_desc']}；"
              f"进入中断后硬件清对应标志位（部分需软件清），中断向量地址固定；同一优先级内按自然查询顺序处理，不能抢占。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"P3|INT|RXD|TXD", p)][:6] + [
            "INT0（P3.2）/ INT1（P3.3）外部中断输入",
            "定时器溢出/比较输出引脚（按型号 P1/P2 复用）",
            "串口 RXD/TXD（中断接收/发送）",
            "逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应）",
        ], 11),
        regs=["IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号）", "TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）",
              "IP / IPH / IP2H（中断优先级，按型号）", "SCON（RI/TI 串口中断标志，需软件清零）",
              "TMOD/THx/TLx/TFx（定时器中断）",
              ("扩展中断使能/优先级寄存器（按 STC 型号手册，如 IE2/XICON）" if key in ("stc15", "stc8")
               else "本型号中断使能/优先级寄存器（按数据手册核对）")],
        apis=["void int0_isr(void) interrupt 0", "void timer0_isr(void) interrupt 1",
              "void uart_isr(void) interrupt 4", "IT0 = 1; EX0 = 1; EA = 1;",
              "RI = 0; TI = 0;（串口标志软件清零）", "IP = ...; 优先级设置",
              "EA=0/EA=1 临界区保护（按厂商扩展）"],
        errs=["中断不进（EA=0、使能位未置、触发方式/引脚复用错）",
              "中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）",
              "高优先级中断内重入/共享变量被破坏",
              "中断函数 interrupt 号写错导致跳错向量",
              ("扩展优先级位配置错误导致抢占关系与预期相反" if key in ("stc15", "stc8", "stc89", "mcs51-toolchain")
               else "中断向量/使能位配置错误导致中断不进")] + meta.get("errors", [])[:2],
        note=(f"{label} 的中断优先级数量与寄存器按本型号区分：{('本型号支持 4 级（IP/IPH/IP2H 等按手册）' if key in ('stc15', 'stc8') else ('本型号为 IP 高/低 2 级（部分型号有 IPH 扩展）' if key == 'stc89' else ('工具链页面按目标芯片手册配置 2 级或 4 级优先级' if key == 'mcs51-toolchain' else '经典 8051 只有 IP 的高/低 2 级')))}，"
              f"同优先级按自然顺序轮询且不可抢占；ISR 中应手动清除需要软件清零的标志（如串口 RI/TI）；"
              f"共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；扩展型号的中断向量与使能位请以对应数据手册为准。"),
        cmds=dedup(cmds[:6] + ["sdcc -mmcs51 --model-large -o firmware.ihx main.c"]),
    )
    if key == "classic51":
        clk_mode_txt = "经典 8051 为 12T（1 机器周期 = 12/Fosc）"
        clk_reg_line = "时钟模式固定 12T（无时钟分频寄存器，按晶振/Fosc 计算机器周期）"
        clk_extra_apis = []
        clk_err = "定时器模式写错（TMOD M1/M0）导致初值/重装方式不符"
        clk_note = "经典 8051 无时钟分频/IRC 配置，机器周期固定由外部晶振决定；"
        timer2_reg = "T2 相关寄存器（仅 8052 兼容型号，按数据手册）"
    elif key == "stc89":
        clk_mode_txt = "STC89 为 12T/6T 模式（按型号与下载选项）"
        clk_reg_line = "时钟模式/分频（STC89 按型号 AUXR 或下载选项配置）"
        clk_extra_apis = ["AUXR |= 0x80;（按型号 1T/6T 模式，按手册）"]
        clk_err = "定时器初值未按 12T/6T 模式换算导致周期偏差"
        clk_note = "STC89 的时钟模式（12T/6T）需按型号与下载选项确认并在代码中标注；"
        timer2_reg = "T2CON/RCAP2H/RCAP2L（STC89 Timer2 波特率发生器，按型号）"
    elif key in ("stc15", "stc8"):
        clk_mode_txt = f"{label} 可选 1T/6T/12T 模式（按手册与 AUXR 配置）"
        clk_reg_line = "时钟模式/分频（AUXR/AUXR2 或下载选项，按手册）"
        clk_extra_apis = ["AUXR |= 0x80;（Timer0 1T 模式，按型号）"]
        clk_err = "1T 定时器初值按 12T 计算导致定时快 12 倍或慢 12 倍"
        clk_note = f"{label} 的内部 IRC 频率由下载选项或时钟寄存器决定，需实测/校准；"
        timer2_reg = f"T2CON/T2H/T2L（{label} Timer2 定时/波特率，按型号）"
    else:
        clk_mode_txt = "经典 8051 为 12T，STC 系列可选 1T/6T/12T（按手册与下载选项）"
        clk_reg_line = "时钟模式/分频（经典 12T；STC 按 AUXR/AUXR2 或下载选项）"
        clk_extra_apis = ["AUXR |= 0x80;（仅 STC 型号 1T 模式，按手册）"]
        clk_err = "1T/12T 时钟模式与定时初值不匹配导致定时偏差"
        clk_note = "不同 8051/STC 型号的机器周期与 IRC 频率不同，需按目标芯片手册与下载选项核对；"
        timer2_reg = "T2CON/RCAP2H/RCAP2L（8052/STC Timer2 波特率发生器，按型号）"
    clock = B(
        inst=(f"{label} 时钟：{meta.get('clock','')}；{clk_mode_txt}；"
              f"定时器计数频率由时钟模式与分频决定，串口波特率由 Timer1/Timer2 溢出率与 SMOD 位决定，时钟配置错误会导致定时/波特率整体偏差。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"XTAL|晶振|P3.0|P3.1", p)][:3] + [
            "XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡）",
            "P3.0/RXD 与 P3.1/TXD（串口下载/日志，波特率验证）",
            "P1/P2 定时器输出/PWM 引脚（测周期，按型号复用）",
            "VCC/GND 去耦与 RST 复位",
        ], 8),
        regs=[clk_reg_line,
              "TMOD（定时器模式 GATE/C/T/M1/M0）", "TCON（TR0/TR1 启动与 TF 标志）",
              "TH0/TL0/TH1/TL1（初值重装）", "SCON（SM0/SM1/SMOD）/ PCON（SMOD 位）", timer2_reg],
        apis=["TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD; TR1 = 1;（11.0592 MHz/9600 示例，按 Fosc 重算）"]
              + clk_extra_apis + [
              "TH0 = (65536 - TICKS) / 256; TL0 = (65536 - TICKS) % 256;",
              "TR0 = 1; ET0 = 1; EA = 1;", "PCON |= 0x80;（SMOD=1 波特率加倍）",
              ("STC-ISP 设置 IRC 频率/时钟分频（下载选项按实测核对）" if key in ("stc89", "stc15", "stc8", "mcs51-toolchain")
               else "用编程器/外部晶振频率核对机器周期")],
        errs=[clk_err,
              "串口乱码（晶振与波特率初值/SMOD 不匹配）",
              "内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差",
              "定时器模式写错（TMOD M1/M0）导致初值/重装方式不符",
              "看门狗/低功耗切换时钟后未重算波特率"] + meta.get("errors", [])[:2],
        note=(f"{label} 的机器周期与时钟模式必须写在代码与文档中；串口波特率用 11.0592 MHz 晶振可整除得到整数初值，12 MHz 在 115200 等高速率误差较大；"
              f"{clk_note}定时器/串口复用引脚（P_SW/P_SW1/P_SW2）切换后要核对实际引脚。"),
        cmds=dedup(cmds[:6] + ["sdcc -mmcs51 --model-large -o firmware.ihx main.c"]),
    )
    if key == "classic51":
        wdt_inst = ("经典 8051（AT89S51/AT89C51/AT89S52 等）通常无内置看门狗（部分派生型号如 AT89S8253 带 WDT，按手册）；"
                    "系统可靠性需外部看门狗芯片（接 RST 或 INT 引脚）或软件定时器+外部复位电路实现。")
    elif key == "mcs51-toolchain":
        wdt_inst = ("8051 工具链页面：看门狗配置与芯片/下载选项相关——经典 8051 无内置 WDT，STC89/STC15/STC8 使用 WDT_CONTR（STC-ISP 可设下载选项），"
                    "SDCC/Keil 代码中需按型号头文件定义 WDT_CONTR 地址并写喂狗序列；外部看门狗芯片接 RST 引脚。")
    else:
        wdt_inst = (f"{label} 看门狗：WDT_CONTR（STC 寄存器，EN_WDT 使能、CLR_WDT 写 1 清零喂狗、IDLE_WDT 空闲是否计数、预分频位，按 STC 手册）；"
                    f"看门狗超时后复位芯片；STC-ISP 下载时可设置看门狗选项；无内置 WDT 的派生型号需外部看门狗。")
    watchdog = B(
        inst=wdt_inst,
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"RST|P3.2|P3.3|P1", p)][:4] + [
            "RST 复位引脚（看门狗复位观测）",
            "P1/P2 喂狗心跳测试点（LED 或示波器）",
            "P3.0/P3.1 串口（保留复位前日志）",
            "外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选）",
        ], 8),
        regs=(["WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址）"] if key in ("stc89", "stc15", "stc8")
              else (["WDT_CONTR（按目标 STC 型号手册地址）"] if key == "mcs51-toolchain"
                    else ["外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT）"])) + [
              "PCON（0x87，IDL/PD 低功耗）", "RST 相关 SFR/选项（按型号下载选项或外部复位）",
              "定时器/串口标志（判断程序卡死位置）"],
        apis=(["WDT_CONTR |= 0x20;（EN_WDT 使能，位定义按本型号手册）",
               "WDT_CONTR |= 0x10;（CLR_WDT 喂狗）", "PCON |= 0x02;（Power-down）",
               "STC-ISP 选项设置看门狗使能（按型号）"] if key in ("stc89", "stc15", "stc8", "mcs51-toolchain")
              else ["外部看门狗：普通 IO 翻转 WDI 喂狗", "PCON |= 0x02;（Power-down）",
                    "void r06_ext_wdt_feed(void) { P1 ^= 0x01; }"]),
        errs=["看门狗反复复位（主循环阻塞/未喂狗/超时过短）",
              ("WDT_CONTR 地址或位定义与型号不符导致写无效" if key in ("stc89", "stc15", "stc8", "mcs51-toolchain")
               else "外部看门狗 WDI 未按时翻转导致复位"),
              "进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对）",
              ("下载选项已启看门狗但代码未喂狗" if key in ("stc89", "stc15", "stc8", "mcs51-toolchain")
               else "误以为有内置看门狗而未加外部监控"),
              "看门狗复位后未记录复位原因/程序卡死位置"] + meta.get("errors", [])[:2],
        note=((f"{label} 的看门狗配置需按本型号手册确认 WDT_CONTR 地址与预分频位；" if key in ("stc89", "stc15", "stc8")
               else ("8051 工具链页面：按目标型号使用 WDT_CONTR/STC-ISP 选项或外部看门狗芯片；" if key == "mcs51-toolchain"
                     else "经典 8051 无内置看门狗时必须设计外部看门狗或电源监控芯片；")) +
              f"喂狗应放在主循环关键路径并用状态机确认任务未卡死；"
              f"低功耗模式下核对 IDLE_WDT 位/外部看门狗供电，避免 Idle 中误复位。"),
        cmds=dedup(cmds[:6] + ["sdcc -mmcs51 --model-large -o firmware.ihx main.c"]),
    )
    scheduling = B(
        inst=(f"{label} 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行；"
              f"若使用 RTX51 Tiny 则为协作/时间片任务调度（按 Keil 配置），任务切换由定时器中断驱动；"
              f"无 SMP，CPU 时间片与中断响应需按机器周期（12T/1T）估算。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"P1|P2|LED|P3", p)][:5] + [
            "P1/P2 任务心跳测试点（LED 或示波器）",
            "P3.0/P3.1 串口（任务状态/周期日志）",
            "定时器输出引脚（测节拍抖动）",
            "5V/3.3V 电源与按键输入",
        ], 8),
        regs=["TMOD/TCON/THx/TLx（节拍定时器）", "IE/IP（中断使能与优先级）",
              ("时钟模式固定 12T（无时钟分频寄存器）" if key == "classic51"
               else ("AUXR（若本型号支持，按手册）" if key == "stc89" else "AUXR/AUXR2（STC 定时器时钟模式，按型号）")),
              "任务状态/标志变量（data/idata 存储类型与原子性）",
              "PCON（低功耗调度）"],
        apis=["节拍标志：volatile bit tick = 0; if (tick) { tick = 0; ... }",
              "void timer0_isr(void) interrupt 1 { tick = 1; }",
              "状态机/协作式任务轮询", "RTX51 Tiny：os_create_task()/os_send_signal()（按 Keil 文档）",
              "P1 ^= 0x01;（任务心跳翻转）", "sdcc --model-large（XRAM 访问与栈规划）"],
        errs=["主循环任务耗时超节拍导致周期抖动/丢拍",
              "ISR 中执行耗时任务导致其他中断/串口丢数据",
              "任务间共享变量无原子保护导致数据错乱",
              "定时器初值/时钟模式错误导致节拍周期偏差 12 倍",
              "资源不足时强行上 RTOS 导致 RAM/栈溢出"] + meta.get("errors", [])[:2],
        note=(f"{label} 的调度延迟预算要按 12T/1T 机器周期与晶振计算：12 MHz 12T 下 1 机器周期 = 1 µs，1T 下约 83 ns；"
              f"前后台系统把耗时操作拆成非阻塞状态机，中断只置标志/入队；"
              f"RTX51 Tiny 任务数与栈受内部 RAM 限制，使用前按 Keil 文档评估；"
              f"节拍抖动用 P1 翻转 + 逻辑分析仪实测，避免只看软件计数器。"),
        cmds=dedup(cmds[:6] + ["sdcc -mmcs51 --model-large -o firmware.ihx main.c"]),
    )
    return {"rtos": rtos, "interrupt": interrupt, "clock": clock, "watchdog": watchdog, "scheduling": scheduling}


# ===================================================================== MSP430
def _msp_profile(key, variant, meta):
    meta = meta_for(key, variant)
    label = meta.get("label", "MSP430")
    sup = support_for(key, variant)
    is_fr = key == "msp430fr59"
    cmds = dedup(meta.get("commands", []) + [
        "msp430-gcc --version", "msp430-objcopy -O ihex firmware.elf firmware.hex",
        "msp430-size firmware.elf", "mspdebug --version",
        "msp430-objdump -d firmware.elf | grep -A10 PORT1",
        "mspdebug tilib 'prog firmware.elf'",
    ])
    mcu = {"msp430g2": "msp430g2553", "msp430f5529": "msp430f5529", "msp430f5525": "msp430f5525",
           "msp430f6xx": "msp430f6736", "msp430fr59": "msp430fr5969", "msp430-tools": "msp430g2553"}[key]
    cmds = dedup([c.replace("msp430g2553", mcu) if "msp430-gcc" in c else c for c in cmds])
    pins = dedup(meta.get("pins", [])[:9] + [
        "P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断）",
        "TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录）",
        "XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装）",
        "VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器）",
    ], 13)
    rtos = B(
        inst=(f"{label}（{meta.get('arch','')}，{meta.get('clock','')}）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后台低功耗调度）；"
              f"任务由 xTaskCreate 创建、栈以字计；资源：{meta.get('memory','')}；"
              f"MSP430 固定向量优先级（向量地址越高优先级越高），进入 ISR 自动清 GIE，FreeRTOS 临界区通过关 GIE 实现；"
              f"{'FRAM 系列需按 FRCTL 配置等待周期。' if is_fr else ''}"),
        pins=pins,
        regs=["FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE",
              "SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）", "P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）",
              "TA0CTL/TA0CCR0/TA0CCTL0（时基）", "WDTCTL（看门狗/间隔定时）",
              "FRCTL0（FRAM 访问等待周期，仅 FR 系列）" if is_fr else "Flash 时序/看门狗与时钟寄存器按系列用户指南"],
        apis=["xTaskCreate() / vTaskDelay()", "vTaskDelayUntil()", "xQueueCreate() / xSemaphoreCreateBinary()",
              "__bis_SR_register(GIE)", "__bis_SR_register(LPM3_bits | GIE)", "__bic_SR_register_on_exit(LPM3_bits)",
              "TA0CTL = TASSEL_1 | MC_1 | TACLR;（ACLK 定时）", "P1IE |= BIT1; P1IES |= BIT1; P1IFG &= ~BIT1;",
              "wdt_hold / WDTCTL 安全写（WDTPW）", "uxTaskGetStackHighWaterMark()"],
        errs=[f"{'RAM/FRAM' if is_fr else 'RAM'} 不足导致堆/任务栈溢出（{meta.get('memory','按型号')}）",
              "WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位",
              "P1IFG/P2IFG 未清零导致中断反复进入",
              "LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走",
              ("FRCTL 等待周期/写保护配置错误导致 FRAM 写入失败" if is_fr else "LPM 唤醒后时钟未恢复导致串口/定时器异常")
              ] + meta.get("errors", [])[:2],
        note=(f"{label} 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 {('FRAM/SRAM' if is_fr else 'SRAM')}（{meta.get('memory','')}），"
              f"建议 2–4 个以内短栈任务或改用事件驱动前后台；"
              f"MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；"
              f"低功耗设计用 ACLK 32.768 kHz + Timer_A/B 或 RTC 在 LPM3 驱动 tick/唤醒，避免 LPM3 下 SMCLK 停止导致节拍失效。"),
        cmds=cmds,
    )
    interrupt = B(
        inst=(f"{label} 中断体系：{meta.get('intc','')} {sup['prio_desc']}；端口 P1/P2 共享各自向量，ISR 需读 P1IV/P2IV 或在 P1IFG 中按位判断并手动清零；"
              f"Timer_A/B 的 CCR0 与 TAIFG 向量分离；全局中断由 SR.GIE 控制（__bis_SR_register(GIE)）。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"P1|P2|RST|TEST", p)][:7] + [
            "P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断）",
            "TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留）",
            "逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟）",
            "3.3V 电源与去耦",
        ], 12),
        regs=["P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）",
              "SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1）", "TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV",
              "TA0CTL（TAIE/TAIFG）", "WDTCTL（WDTIE/WDTIFG，间隔模式中断）",
              "USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）"],
        apis=["__bis_SR_register(GIE)", "__disable_interrupt() / __enable_interrupt()",
              "P1IE |= BIT1; P1IES |= BIT1; P1IFG &= ~BIT1;", "#pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void)",
              "__interrupt void TIMER0_A0_ISR(void)", "P1IFG &= ~BIT1;（手动清标志）",
              "TA0CCTL0 |= CCIE; TA0CTL |= TAIE;"],
        errs=["P1IFG 未清零导致中断反复进入",
              "中断向量声明/函数名与链接脚本不一致导致不进中断",
              "ISR 内写 SR 未保存 GIE 导致嵌套/返回异常",
              "在 LPM3 下使用 SMCLK 驱动定时器导致中断不来",
              "端口中断触发沿/上下拉未配置导致抖动误触发"] + meta.get("errors", [])[:2],
        note=(f"{label} 的中断优先级固定由向量地址决定（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；"
              f"P1/P2 端口共享向量，必须在 ISR 中按 P1IFG/P2IFG 判断并清除对应位（P1IV/P2IV 可自动优先级编码）；"
              f"低功耗 LPM3 下时钟源需为 ACLK（LFX1 32.768 kHz）；Timer_A 的 CCR0 与其他 CCR/TAIFG 中断向量分开，需分别处理；"
              f"ISR 内避免长耗时与阻塞，耗时任务交给主循环/任务。"),
        cmds=dedup(cmds[:6] + ["msp430-objdump -d firmware.elf | grep -A10 PORT1"]),
    )
    if key == "msp430g2":
        clk_ctrl = "BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL（G2）"
        clk_apis = ["BCSCTL1 = CALBC1_1MHZ; DCOCTL = CALDCO_1MHZ;（G2 校准常量，按 DS）",
                    "BCSCTL2 |= SELM_2 | SELS;（DCO 作为 MCLK/SMCLK 源，按 DS）"]
        clk_err = "BCSCTL/DCOCTL 校准常量与型号/频点不匹配导致波特率/定时偏差"
        clk_note = "MSP430G2 用 BCSCTL1/BCSCTL2/BCSCTL3 与 DCOCTL 及校准常量配置时钟（按 SLAU144 与时序）"
    elif key == "msp430fr59":
        clk_ctrl = "CSCTL0–CSCTL3（FR59xx Clock System）与 DCO 配置"
        clk_apis = ["CSCTL0 = CSKEY;（解锁 Clock System 写保护，按 SLAU367）",
                    "CSCTL1 = DCORSEL | DCOFSEL_0; CSCTL2 = SELA_0 | SELS_3 | SELM_3;"]
        clk_err = "CSCTL 写保护未解锁导致时钟寄存器写无效（FR59xx）"
        clk_note = "MSP430FR59xx 使用 Clock System（CSCTL0–CSCTL3，写操作需先写 CSKEY 解锁）配置 MCLK/SMCLK/ACLK（按 SLAU367）"
    else:
        clk_ctrl = "UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL）"
        clk_apis = ["UCSCTL0_H = UCSCTL1_H 写保护（按系列）",
                    "UCSCTL4 = SELA__LFXTCLK | SELS__DCOCLK | SELM__DCOCLK;"]
        clk_err = "UCS 写保护未解锁导致时钟寄存器写无效（5xx/6xx）"
        clk_note = f"{label} 用 UCSCTL0–UCSCTL12 与 FLL 配置 MCLK/SMCLK（写操作需按用户指南解锁）"
    clock = B(
        inst=(f"{label} 时钟：{meta.get('clock','')}；ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），MCLK 为 CPU 时钟、SMCLK 给高速外设；"
              f"{clk_note}；低功耗模式关闭不同时钟（LPM3 仅 ACLK 活动，LPM4 全停），时钟源选择直接决定唤醒与功耗。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"P1|P2|XT|RST", p)][:4] + [
            "XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装）",
            "XT2IN/XT2OUT 高频晶振（部分型号）",
            "P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）",
            "VCC/GND 去耦与 SBW 调试",
        ], 8),
        regs=["SR（CPUOFF/OSCOFF/SCG0/SCG1）", clk_ctrl, "TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK）",
              "WDTCTL 时钟源（SMCLK/ACLK）",
              ("RTCCTL01/RTCCTL23（RTC 时钟与日历）" if key != "msp430g2" else "Timer_A/端口中断唤醒（无 RTC 模块）")]
              + [r for r in meta.get("lp_regs", []) if not re.search(r"G2|5xx/6xx|FRAM|UCSCTL", r)][:2],
        apis=["__bis_SR_register(LPM3_bits | GIE)", "TA0CTL = TASSEL_1 | MC_1 | TACLR;（ACLK 定时）",
              "TA0CCR0 = 32768 - 1;（1 s 节拍示例）"] + clk_apis + [
              "msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器）"],
        errs=["XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1）",
              "LPM3 下定时器用 SMCLK 导致节拍停止", clk_err,
              "DCO 校准常量与型号/频点不匹配导致波特率/定时偏差",
              "时钟切换/低功耗唤醒后未恢复时钟导致串口乱码"] + meta.get("errors", [])[:2],
        note=(f"{label} 的时钟树以 ACLK（32.768 kHz）、MCLK、SMCLK 为核心，低功耗场景让 ACLK 常开、MCLK/SMCLK 按需关闭；"
              f"{clk_note}；LPM3 仅 ACLK 活动，定时器时钟源必须 TASSEL_1（ACLK）；LPM4 所有时钟停仅中断/唤醒引脚可唤醒；"
              f"晶振频偏与 DCO 温漂会影响长周期定时，需按实际应用校准。"),
        cmds=dedup(cmds[:6] + ["msp430-objdump -d firmware.elf | grep -A8 TA0CTL"]),
    )
    watchdog = B(
        inst=(f"{label} 看门狗：WDT_A（WDTCTL 控制，写入必须带 WDTPW=0x5A00；WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，"
              f"WDTCNTCL 清零计数），由 SMCLK 或 ACLK 驱动；支持看门狗复位与间隔定时中断（WDT_VECTOR）；"
              f"调试时默认冻结，低功耗下 ACLK 驱动可保持计数。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"RST|P1|P2", p)][:4] + [
            "RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）",
            "P1.0 喂狗心跳/LED 测试点",
            "SBW/LaunchPad 调试（低功耗测复位时断开）",
            "VCC/GND 去耦",
        ], 8),
        regs=["WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）",
              ("IE1（WDTIE 使能，G2）" if key == "msp430g2" else "SFRIE1（WDTIE 使能）"),
              ("IFG1/WDTIFG（间隔定时标志，G2）" if key == "msp430g2" else "WDTIFG（间隔定时标志，按系列）"),
              "SR（GIE/LPMx）", "PMM/复位状态（按系列）"],
        apis=["wdt_hold / WDTCTL = WDTPW | WDTHOLD;", "WDTCTL = WDTPW | WDTCNTCL;（喂狗）",
              "WDTCTL = WDTPW | WDTTMSEL | WDTIS_1 | WDTCNTCL;（间隔定时示例，按档位）",
              "__bis_SR_register(LPM3_bits | GIE)", "#pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void)",
              "WDTIFG = 0;（清标志）"],
        errs=["写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位",
              "看门狗超时复位循环（主循环/任务卡死或未喂狗）",
              "WDT 间隔模式中断标志未清导致反复进入",
              "低功耗 LPM3 下 WDT 时钟源选择与预期不符",
              "复位后未区分 WDT 复位与上电/BOR 复位"] + meta.get("errors", [])[:2],
        note=(f"{label} 的 WDT_A 控制寄存器 WDTCTL 高 8 位必须写 WDTPW=0x5A00，否则触发 PUC 复位；"
              f"超时分频档（WDTIS）与时钟源（SMCLK/ACLK）按具体系列用户指南计算，ACLK 32.768 kHz 下可得到较长低功耗超时；"
              f"WDT 可配置为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择；"
              f"低功耗调试时注意调试器是否冻结看门狗与复位引脚复用。"),
        cmds=dedup(cmds[:6] + ["msp430-objdump -d firmware.elf | grep -A8 WDTCTL"]),
    )
    scheduling = B(
        inst=(f"{label} 的单核 MSP430 调度：FreeRTOS 移植采用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动；"
              f"CPU 活动时间越短功耗越低，任务周期用 ACLK/Timer_A 节拍或 RTC 驱动；任务切换/中断延迟用 P1 翻转 + 逻辑分析仪测量。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"P1|P2|LED", p)][:5] + [
            "P1.0 任务心跳/LED 测试点",
            "Backchannel UART（LaunchPad 串口日志）",
            "逻辑分析仪（中断/任务周期抖动）",
            "3.3V 电源与电流表（LPM3 功耗）",
        ], 8),
        regs=["FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE",
              "SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits",
              "TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍）",
              ("Timer_A 比较/端口中断唤醒（无 RTC 模块）" if key == "msp430g2" else "RTCCTL01/RTCCTL0（RTC 唤醒，按系列）"),
              "P1IFG/P2IFG（事件输入）", "WDTCTL（调度卡死保护）"],
        apis=["vTaskDelay() / vTaskDelayUntil()", "xTaskGetTickCount()", "uxTaskGetStackHighWaterMark()",
              "__bis_SR_register(LPM3_bits | GIE)", "__bic_SR_register_on_exit(LPM3_bits)",
              "TA0CTL = TASSEL_1 | MC_1 | TACLR;", "P1OUT ^= BIT0;（心跳）",
              "msp430-size firmware.elf（RAM 预算）"],
        errs=["任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标",
              "调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行",
              "RAM 不足导致任务栈/堆溢出",
              "事件驱动中未清 P1IFG 导致反复唤醒耗电",
              "tickless/低功耗模式下唤醒延迟与定时误差未实测"] + meta.get("errors", [])[:2],
        note=(f"{label} 的实时调度与低功耗紧密耦合：任务/主循环在没有事件时应进入 LPM3（保留 ACLK/RTC/Timer_A），"
              f"唤醒源仅保留必要中断并清标志；FreeRTOS tick 若用 ACLK 可在 LPM3 保持节拍但精度为 32.768 kHz；"
              f"周期测量用 P1.0 翻转 + 逻辑分析仪或 Timer_A 捕获；"
              f"栈与堆预算按 {meta.get('memory','')} 严格评估，避免 printf/浮点大缓冲。"),
        cmds=dedup(cmds[:6] + ["msp430-objdump -d firmware.elf | grep -A8 TA0CTL"]),
    )
    return {"rtos": rtos, "interrupt": interrupt, "clock": clock, "watchdog": watchdog, "scheduling": scheduling}


# ===================================================================== Linux SBC
def _linux_board_notes(key, variant):
    v = (variant or "").upper()
    if key == "rpi":
        if "PI 5" in v:
            return ("Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器）",
                    "Pi 5 使用 RP1 外设芯片，GPIO/PWM 引脚来源与旧 Pi 不同；RPi.GPIO 支持有限，建议 libgpiod/lgpio；")
        if "PI 4" in v or "CM4" in v:
            return ("Raspberry Pi 4B/CM4（BCM2711 四核 A72）",
                    "Pi 4/CM4 使用 BCM2711，GPIO 经 pinctrl-bcm2835，硬件 PWM 需 dtoverlay=pwm/pwm-2chan；")
        if "ZERO" in v:
            return ("Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM）",
                    "Zero 2 W 仅 512 MB RAM，PREEMPT_RT/cyclictest 压测需控制并发与交换；板载 Wi-Fi/蓝牙可按需 disable-bt 降低抖动与功耗；")
        if "PI 3" in v:
            return ("Raspberry Pi 3B+（BCM2837 四核 A53）",
                    "Pi 3B+ 为 BCM2837 四核 A53，资源较四核高主频板卡紧张；PREEMPT_RT 内核与 cyclictest 结果需按实际内核/负载记录；")
        return ("Raspberry Pi 3/4/5/Zero 系列（BCM2835/2711/2712）",
                "不同板型 SoC/内核/GPIO 控制器不同，命令与结果按实际板型核对；")
    if key == "rockchip":
        if "RK3588" in v:
            return ("RK3588/RK3588S（四核 A76 + 四核 A55）",
                    "RK3588 大小核调度可用 taskset/chrt 绑定大核；PMIC（RK806 等）与 dw_wdt 看门狗、pwm-rockchip 按板级 DT 配置；")
        if "RK3566" in v:
            return ("RK3566（四核 Cortex-A55）",
                    "RK3566 为四核 A55；GPIO bank 编号与 pinmux 按板级 DT 核对；dw_wdt 与 rk808 等 PMIC 按板型。")
        return ("RK3568（四核 Cortex-A55）",
                "RK3568 为四核 A55；GPIO 编号 bank×32+port×8+pin，pinctrl/pwm-rockchip/dw_wdt 按板级 DT 核对。")
    if key == "allwinner":
        if "D1" in v or "LICHEE" in v:
            return ("Allwinner D1（RISC-V 单核 C906）",
                    "D1 为 RISC-V，使用 PLIC/CLINT 与 RISC-V timer，pinctrl/pwm-sunxi 与 AXP 电源按 Lichee RV/MangoPi 板级 DT 核对；xfel 可用于 FEL 恢复。")
        if "H616" in v:
            return ("Allwinner H616（四核 Cortex-A53）",
                    "H616 使用 GIC、ARM arch_timer、sunxi-wdt 与 AXP PMIC；pinctrl-sunxi 引脚表按板级 DT 核对。")
        if "H6" in v:
            return ("Allwinner H6（四核 Cortex-A53）",
                    "H6 使用 GIC、ARM arch_timer、sunxi-wdt 与 AXP805 PMIC；pinctrl-sunxi 引脚表按板级 DT 核对。")
        if "A64" in v:
            return ("Allwinner A64（四核 Cortex-A53）",
                    "A64 使用 GIC、ARM arch_timer、sunxi-wdt 与 AXP803 PMIC；Pine64/Orange Pi Win 等板级引脚按 DT 核对。")
        return ("Allwinner H3（四核 Cortex-A7）",
                "H3 使用 GIC、ARM arch_timer、sunxi-wdt 与 AXP209 PMIC；pwm-sunxi 通道与 pinmux 按板级 DT 核对。")
    if key == "other-sbc":
        if "BEAGLE" in v or "AM335" in v:
            return ("BeagleBone Black（TI AM335x Cortex-A8）",
                    "BeagleBone 有 PRU 实时协处理器与 EHRPWM；GPIO 需 config-pin/DT overlay，ADC 为 1.8V 域不可接 3.3V/5V。")
        if "JETSON" in v or "ORIN" in v:
            return ("NVIDIA Jetson Nano/Orin Nano（Tegra ARM64）",
                    "Jetson 可用 nvpmodel/jetson_clocks 调整功耗模式与频率；40-pin GPIO 编号 BOARD/BCM/CVM 不可混用，建议 libgpiod。")
        if "LICHEE" in v or "D1" in v or "MANGO" in v:
            return ("Lichee RV / MangoPi（Allwinner D1 RISC-V）",
                    "D1 为 RISC-V 平台，使用 PLIC/CLINT 与 RISC-V timer，外设按板级 DT 与 Tina/mainline 差异核对。")
        return ("Orange Pi / NanoPi 等 ARM64 开发板（按板型）",
                "按具体 SoC（Rockchip/Allwinner 等）与板级 DT 核对 GPIO/IRQ/时钟/看门狗，命令输出以实机为准。")
    if key == "linux-tools":
        return ("Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12）",
                "通用命令与接口在支持对应内核特性的开发板上验证；PREEMPT_RT 自 Linux 6.12 主线合入，旧内核需 RT 补丁或厂商 RT 内核。")
    return ("Linux 开发板", "按实机板卡/内核核对。")


def _linux_profile(key, variant, meta):
    meta = meta_for(key, variant)
    board_label, board_note = _linux_board_notes(key, variant)
    cmds = dedup(meta.get("commands", []) + [
        "uname -a", "cat /proc/cmdline", "cat /proc/interrupts",
        "cat /sys/devices/system/clocksource/clocksource0/current_clocksource",
        "cat /sys/devices/system/clocksource/clocksource0/available_clocksource",
        "lscpu", "nproc", "cat /sys/power/state",
        "chrt --version", "taskset --version",
    ])
    if key == "rpi":
        cmds = dedup(cmds + ["vcgencmd measure_temp", "vcgencmd measure_clock arm",
                             "cat /boot/firmware/config.txt | tail -30", "dtoverlay -l"])
    if key == "rockchip":
        cmds = dedup(cmds + ["cat /proc/device-tree/model",
                             "cat /sys/kernel/debug/pinctrl/*/pinmux-pins 2>/dev/null | head -40",
                             "dmesg | grep -iE 'dw_wdt|rockchip|pwm'"])
    if key == "allwinner":
        cmds = dedup(cmds + ["cat /proc/device-tree/model",
                             "cat /sys/kernel/debug/pinctrl/*/pinmux-pins 2>/dev/null | head -40",
                             "dmesg | grep -iE 'sunxi|axp|pwm|watchdog'"])
        if any(x in (variant or "").upper() for x in ("D1", "LICHEE", "MANGO")):
            cmds = dedup(cmds + ["xfel version"])
    if key == "other-sbc":
        v = (variant or "").upper()
        if "BEAGLE" in v:
            cmds = dedup(cmds + ["config-pin -q P9.12", "config-pin P9.12 gpio", "cat /proc/device-tree/model"])
        if "JETSON" in v or "ORIN" in v:
            cmds = dedup(cmds + ["nvpmodel -q 2>/dev/null || true", "cat /etc/nv_tegra_release 2>/dev/null || true"])
        cmds = dedup(cmds + ["cat /proc/device-tree/model",
                             "dtc -I fs -O dts /proc/device-tree 2>/dev/null | head -40"])
    if key == "linux-tools":
        cmds = dedup(cmds + ["dtc --version", "fdtdump --version 2>/dev/null || true",
                             "perf --version", "trace-cmd --version 2>/dev/null || true"])
    pins = dedup(meta.get("pins", [])[:9] + [
        "GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图）",
        "USB-TTL 调试串口（3.3V TX/RX 交叉共地）",
        "RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）",
        "电源（5V/12V 按板卡，独立供电与散热）",
    ], 14)
    rtos = B(
        inst=(f"{board_label} 运行 {meta.get('sdk','Linux')}：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），"
              f"PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 核对）；"
              f"实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；"
              f"{board_note}"),
        pins=pins,
        regs=["内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED",
              "启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）",
              "调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）",
              "资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l",
              "cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）",
              "实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包）"],
        apis=["pthread_create() + pthread_setschedparam()", "sched_setscheduler()",
              "mlockall(MCL_CURRENT | MCL_FUTURE)", "clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...)",
              "timerfd_create() / timerfd_settime()", "taskset / sched_setaffinity()",
              "cyclictest -m -S -p 80 -i 200 -D 60s -h 400  # 示例，按 CPU 数与负载调整",
              "chrt -f 80 ./realtime_app", "cat /proc/sys/kernel/sched_rt_runtime_us"],
        errs=["cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）",
              "chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）",
              "mlockall 失败（RLIMIT_MEMLOCK 太小）",
              "isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）",
              "RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）"] + meta.get("errors", [])[:3],
        note=(f"{board_label} 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；"
              f"不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；"
              f"普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；"
              f"MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对）。"),
        cmds=cmds,
    )
    interrupt = B(
        inst=(f"{board_label} 中断体系：{meta.get('intc','')} 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），"
              f"内核驱动用设备树 interrupts 属性与 request_threaded_irq；中断亲和通过 /proc/irq/<n>/smp_affinity_list 设置，"
              f"/proc/interrupts 查看各 CPU 中断计数。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"GPIO|pin|排针|物理", p)][:6] + [
            "GPIO 中断输入（3.3V 电平，按键需上拉与去抖）",
            "调试串口/USB（保留，不与目标 GPIO 冲突）",
            "示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）",
        ], 11),
        regs=["/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）",
              "/proc/irq/<irq>/smp_affinity_list（IRQ 亲和性）",
              "设备树：interrupt-parent / interrupts 属性与触发类型",
              "/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）",
              "libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll",
              "内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV"],
        apis=["libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait()",
              "libgpiod 命令行：gpiomon -c gpiochip0 <line> / gpionotify",
              "gpio_keys（设备树输入子系统，wakeup-source）",
              "request_threaded_irq()（内核驱动，线程化中断）",
              "irq_set_affinity_hint() / echo <cpu> > /proc/irq/N/smp_affinity_list",
              "epoll_wait() 监听 GPIO event fd"],
        errs=["中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用）",
              "IRQ 亲和未生效或中断集中在 CPU0 导致抖动",
              "用户态 gpiomon 权限不足（无 gpio 组/udev 规则）",
              "中断风暴（按键抖动/电平触发未清或硬件毛刺）",
              "设备树中断号/触发类型写错导致 probe 失败"] + meta.get("errors", [])[:3],
        note=(f"{board_label} 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；"
              f"实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟；"
              f"按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；"
              f"MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划。"),
        cmds=dedup(cmds[:8] + ["cat /proc/interrupts | head -30", "gpiomon -c gpiochip0 17 2>/dev/null || true"]),
    )
    clock = B(
        inst=(f"{board_label} 时钟：{meta.get('clock','')}；内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），"
              f"当前与可用时钟源见 /sys/devices/system/clocksource/clocksource0/；用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；"
              f"CPU 频率由 cpufreq 调频，定时器/PWM 由 pwm 子系统与设备树提供。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"PWM|GPIO|pin", p)][:5] + [
            "PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）",
            "GPIO 时钟输出测试点（示波器测 PWM/节拍抖动）",
            "RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）",
            "3.3V 逻辑与共地",
        ], 8),
        regs=["/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource",
              "/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq",
              "/sys/devices/system/cpu/cpuidle/（idle 状态）",
              "/sys/class/thermal/thermal_zone*/temp",
              "/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}",
              "/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state"],
        apis=["clock_gettime(CLOCK_MONOTONIC, &ts)", "timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)",
              "timerfd_settime() + epoll_wait()", "cat /sys/devices/system/clocksource/clocksource0/current_clocksource",
              "cpupower frequency-info / cpufreq-set（按发行版安装）",
              "rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持）",
              "echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable"],
        errs=["时钟源切换失败或使用低精度 jiffies 导致定时抖动",
              "cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）",
              "PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）",
              "PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）",
              "RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持）"] + meta.get("errors", [])[:3],
        note=(f"{board_label} 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，"
              f"CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；"
              f"PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；"
              f"不同板型 PWM 通道与引脚不同，需按板级设备树与引脚图核对。"),
        cmds=dedup(cmds[:8] + ["cat /sys/devices/system/clocksource/clocksource0/current_clocksource",
                                "cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true"]),
    )
    if key == "rpi":
        wdt_drv = "bcm2835_wdt 或板型 watchdog 驱动"
    elif key == "rockchip":
        wdt_drv = "dw_wdt"
    elif key == "allwinner":
        wdt_drv = "sunxi_wdt 或 SoC watchdog"
    elif key == "other-sbc":
        vv = (variant or "").upper()
        if "BEAGLE" in vv:
            wdt_drv = "omap_wdt"
        elif "JETSON" in vv or "ORIN" in vv:
            wdt_drv = "Tegra watchdog"
        elif "LICHEE" in vv or "D1" in vv or "MANGO" in vv:
            wdt_drv = "sunxi_wdt 或 D1 watchdog"
        else:
            wdt_drv = "板载 SoC watchdog 驱动（按板型）"
    else:
        wdt_drv = "板级 watchdog 驱动（按板卡）"
    watchdog = B(
        inst=(f"{board_label} 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：{wdt_drv}）；"
              f"应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；"
              f"systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"RST|GPIO|电源|pin", p)][:4] + [
            "RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）",
            "调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）",
            "普通 GPIO 喂狗心跳测试点（可选，外部看门狗）",
            "电源去耦与散热",
        ], 8),
        regs=["/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）",
              "/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}",
              "内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）",
              "systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=",
              "启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）"],
        apis=["wdctl（查看 watchdog 设备/超时/剩余时间）",
              "echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)",
              "systemctl show -p RuntimeWatchdogUSec",
              "systemd-analyze cat-config systemd/system.conf | grep Watchdog",
              "watchdog 守护进程配置 /etc/watchdog.conf（按发行版）",
              "echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用）"],
        errs=["看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）",
              "打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）",
              "nowayout=1 时无法通过 magic close 关闭看门狗",
              "systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突",
              "看门狗设备不存在（内核未启用对应驱动或设备树节点未启）"] + meta.get("errors", [])[:3],
        note=(f"{board_label} 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖问题）；"
              f"systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康检查/服务重启策略；"
              f"不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前确认 nowayout 与复位原因；"
              f"不要同时启用多个喂狗者造成互相掩护。"),
        cmds=dedup(cmds[:7] + ["ls -l /dev/watchdog* 2>/dev/null || true", "wdctl 2>/dev/null || true"]),
    )
    scheduling = B(
        inst=(f"{board_label} 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，"
              f"SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；"
              f"用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，"
              f"cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；PREEMPT_RT 内核可降低不可抢占区延迟。"),
        pins=dedup([p for p in meta.get("pins", []) if re.search(r"GPIO|pin|LED", p)][:5] + [
            "GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）",
            "调试串口/SSH（监控 CPU/温度/频率）",
            "电流表/USB 功率计（调频与功耗权衡）",
            "散热片/风扇（持续 RT 压测避免降频）",
        ], 8),
        regs=["/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat",
              "/sys/kernel/debug/sched/features（按内核版本）",
              "/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor",
              "/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）",
              "/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）",
              "/sys/kernel/tracing/（ftrace 事件开关，按内核配置）"],
        apis=["chrt -f 80 ./app（SCHED_FIFO）", "chrt -r 50 ./app（SCHED_RR）",
              "taskset -c 2 ./app（绑定 CPU2）", "cyclictest -m -S -p 80 -i 200 -D 60s -h 400",
              "sched_setscheduler(pid, SCHED_FIFO, &param)", "pthread_setschedparam()",
              "perf sched record / perf sched latency", "trace-cmd record -e sched_switch"],
        errs=["实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）",
              "实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）",
              "CPU 隔离/中断亲和未配置导致抖动大",
              "CPU 降频/热节流导致延迟飙升（需记录温度/频率）",
              "cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比"] + meta.get("errors", [])[:3],
        note=(f"{board_label} 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、"
              f"将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；"
              f"注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；"
              f"PREEMPT_RT 自 Linux 6.12 合入主线，旧版内核需按板卡/发行版确认是否带 RT 补丁。"),
        cmds=dedup(cmds[:8] + ["cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null || echo '需安装 rt-tests'"]),
    )
    return {"rtos": rtos, "interrupt": interrupt, "clock": clock, "watchdog": watchdog, "scheduling": scheduling}


def _generic_cross_profile(key, variant):
    meta = SUB[key]
    label = meta.get("label", key)
    variants = variant or (meta.get("variants") or [label])[0]
    out = {}
    for dom in DOMAINS:
        out[dom] = B(
            inst=(f"{label}（{variants}）的 {DOMAIN_CN[dom]} 跨平台对照：按两侧真实平台的中断/时钟/看门狗/调度 API 与寄存器逐项比较。"),
            pins=meta.get("pins", ["GPIO 引脚（按两侧平台分别核对）"])[:8],
            regs=meta.get("timer_regs", ["TIMx_CR1/PSC/ARR", "NVIC/GIC/PxIFG 中断配置", "WDT/IWDG 看门狗配置"])[:8],
            apis=meta.get("apis", ["xTaskCreate()", "k_thread_create()", "vPortYield()"])[:10],
            errs=meta.get("errors", ["HardFault/panic/中断不进/看门狗复位"])[:6],
            note=(f"{label} 跨平台页需同时给出两侧真实差异：RTOS API（任务/队列/信号量/定时器）、中断优先级位数与分组、"
                  f"时钟源/时钟树、看门狗类型与超时、调度策略与测量方法；不能只写单平台内容或泛泛描述。"),
            cmds=meta.get("commands", [])[:8],
        )
    return out


# ===================================================================== 外部接口
_BUILDERS = {
    "esp32": _esp_profile,
    "stm32": _stm_profile,
    "rp2040-rp2350": _rp_profile,
    "nrf": _nrf_profile,
    "avr": _avr_profile,
    "mcs51": _mcs_profile,
    "msp430": _msp_profile,
    "linux-sbc": _linux_profile,
}


@functools.lru_cache(maxsize=None)
def profile(key, variant=None):
    meta = SUB[key]
    if meta.get("kind", "single") != "single":
        return _generic_cross_profile(key, variant)
    return _BUILDERS[meta["group"]](key, variant, meta)


ESP_META = {
    "C2": {
        "arch": "RISC-V 单核 120 MHz", "memory": "272 KB SRAM（按型号 DS）",
        "clock": "120 MHz（CPU，APB/外设时钟按型号 TRM）",
        "pins": ["GPIO0–GPIO5 等普通 IO（以封装/模组规格书为准）", "UART0 默认下载/日志引脚（按封装）",
                 "strapping/BOOT 引脚（按型号 DS 表）", "SPI Flash 占用引脚（按模组规格书）",
                 "EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）", "3V3/GND 电源去耦（10uF+100nF）"],
        "target": "esp32c2", "gdb": "riscv32-esp-elf-gdb",
    },
    "C5": {
        "arch": "RISC-V 单核 160 MHz + LP 域", "memory": "约 384–512 KB SRAM（按型号 DS）",
        "clock": "160 MHz（CPU）+ LP 域（按型号 DS/TRM）",
        "pins": ["GPIO 普通 IO（按封装 DS 表）", "UART0 默认下载/日志引脚（按封装）",
                 "USB Serial/JTAG D-/D+（按型号引脚表）", "SPI Flash 占用引脚（按模组规格书）",
                 "LP GPIO（低功耗唤醒域，按 TRM）", "strapping 引脚（按型号 DS 表）",
                 "EN/CHIP_PU 复位与 3V3/GND 去耦"],
        "target": "esp32c5", "gdb": "riscv32-esp-elf-gdb",
    },
    "C61": {
        "arch": "RISC-V 单核 160 MHz", "memory": "约 384–512 KB SRAM（按型号 DS）",
        "clock": "160 MHz（CPU，外设时钟按型号 TRM）",
        "pins": ["GPIO 普通 IO（按封装 DS 表）", "UART0 默认下载/日志引脚（按封装）",
                 "strapping/BOOT 引脚（按型号 DS 表）", "SPI Flash 占用引脚（按模组规格书）",
                 "EN/CHIP_PU 复位与 3V3/GND 去耦", "LP GPIO（若型号提供，按 TRM 核对）"],
        "target": "esp32c61", "gdb": "riscv32-esp-elf-gdb",
    },
    "H2": {
        "arch": "RISC-V 单核 96 MHz", "memory": "320 KB SRAM（按型号 DS）",
        "clock": "96 MHz（CPU）+ LP 域",
        "pins": ["GPIO 普通 IO（按封装 DS 表）", "UART0 默认下载/日志引脚（按封装）",
                 "strapping/BOOT 引脚（按型号 DS 表）", "SPI Flash 占用引脚（按模组规格书）",
                 "射频 ANT 引脚（按型号 DS 与参考设计）", "LP GPIO（低功耗唤醒域，按 TRM）",
                 "EN/CHIP_PU 复位与 3V3/GND 去耦"],
        "target": "esp32h2", "gdb": "riscv32-esp-elf-gdb",
    },
    "P4": {
        "arch": "RISC-V 双核 HP 360 MHz + LP 核", "memory": "768 KB SRAM + PSRAM（按型号 DS）",
        "clock": "双核 HP 360 MHz + LP 核（按型号 DS/TRM）",
        "pins": ["GPIO 普通 IO（按封装 DS 表）", "UART0 默认下载/日志引脚（按封装）",
                 "USB/高速外设差分引脚（按型号 DS）", "strapping/BOOT 引脚（按型号 DS 表）",
                 "SPI Flash/PSRAM 占用引脚（按模组规格书）", "大电流核心供电与去耦（按参考设计）",
                 "EN/CHIP_PU 复位与 GND"],
        "target": "esp32p4", "gdb": "riscv32-esp-elf-gdb",
    },
}


def meta_for(key, variant):
    """返回按变体裁剪后的平台元数据视图，避免把同组其他型号/变体能力写进本页。"""
    src = SUB[key]
    m = dict(src)
    for f in ("pins", "commands", "errors", "sources", "variants"):
        if isinstance(m.get(f), list):
            m[f] = list(m[f])
    uv = (variant or "").upper()
    if key == "esp32-others":
        mk = _esp_model(key, variant)
        em = ESP_META[mk.upper()]
        label = ESP_MODEL[mk]["label"]
        m.update({
            "label": label, "arch": em["arch"], "memory": em["memory"], "clock": em["clock"],
            "sdk": "ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）",
            "docver": f"Espressif {label} Technical Reference Manual 与 Datasheet（2026-12 核验）",
            "pins": em["pins"],
            "sources": [f"Espressif {label} Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）",
                        f"Espressif {label} Series Datasheet Pin Definitions（2026-12 核验）",
                        "ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes",
                        f"Espressif {label} Errata List（2026-12 核验）"],
            "commands": ["idf.py --version", f"idf.py set-target {em['target']}", "idf.py build",
                         "idf.py -p /dev/ttyACM0 flash monitor", "idf.py size-components",
                         f"esptool.py --chip {em['target']} chip_id",
                         f"{em['gdb']} build/{mk}.elf"],
            "errors": [f"ESP_ERR_INVALID_ARG（GPIO 编号超出 {label} 范围）",
                       "E (log) gpio: Output is not enabled",
                       "E (log) task_wdt: Task watchdog got triggered",
                       "E (log) esp_int_wdt: Interrupt watchdog timeout",
                       "Brownout detector was triggered（供电跌落导致复位）",
                       "ESP_ERR_NO_MEM / 堆不足（按型号内存裁剪任务栈与缓冲）"],
            "intc": "GPIO 中断矩阵 + RISC-V 中断控制器（CLIC/PLIC 风格，按型号 TRM）；Interrupt Matrix 把 GPIO/外设中断分发到 HP/LP 核；LP GPIO 支持低功耗唤醒。",
            "timers": "TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ LP/RTC 定时器（按型号裁剪）；esp_timer 软件时基。",
            "timer_regs": [r.replace("C5/P4 等按 TRM", "按具体型号 TRM") for r in src.get("timer_regs", [])],
            "lowpower": ("Light-sleep / Deep-sleep；含 LP 域与 LP GPIO 唤醒，支持 RTC 定时器唤醒（按型号 TRM/DS）；" if mk in ("C5", "H2", "P4")
                         else "Light-sleep / Deep-sleep；支持 RTC 定时器与 GPIO 唤醒（按型号 TRM/DS）。"),
        })
        if mk == "C61":
            m["commands"][1] = "idf.py set-target esp32c61  # 若当前 IDF v5.5.x 尚未提供该目标，按官方支持列表选择对应 preview/升级版本"
        if mk == "P4":
            m["commands"][1] = "idf.py set-target esp32p4  # 特性以 IDF v5.5.x 对应版本支持为准"
    elif key == "stm32-u0-u5":
        is_u0 = "U0" in uv
        fc = _stm_fields(key, variant, src)
        m.update({k: fc[k] for k in ("clock", "intc", "timers", "lowpower") if k in fc})
        if is_u0:
            m.update({
                "clock": "HSI 16 MHz（U0，最高 56 MHz）",
                "label": "STM32U0", "arch": "Cortex-M0+ 56 MHz",
                "memory": "16–256 KB Flash / 20–64 KB SRAM（按型号）",
                "sdk": "STM32CubeU0 v1.2.x（HAL/LL）",
                "docver": "ST STM32U083 Reference Manual RM0505 / STM32U0 系列数据手册",
                "sources": ["ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）",
                            "ST STM32U0 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）",
                            "ST STM32CubeU0 v1.2.x HAL/LL Drivers Documentation",
                            "ST STM32U0 系列 Errata 与应用笔记（2026-12 核验）"],
                "commands": ["arm-none-eabi-gcc --version",
                             "cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake",
                             "cmake --build build --target firmware",
                             "STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst",
                             "openocd -f interface/stlink.cfg -f target/stm32u0x.cfg  # 按 OpenOCD 版本支持核对",
                             "arm-none-eabi-size build/firmware.elf", "STM32CubeMX -q project.ioc"],
                "errors": ["HardFault_Handler（栈溢出/非法访问）",
                           "EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位）",
                           "TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错）",
                           "LPTIM 不计数（LSE/LSI/MSI 未就绪）",
                           "Stop 唤醒后时钟仍为 MSI 导致 UART 波特率错误",
                           "RCC 外设时钟未使能，寄存器写入无效", "IWDG 复位（喂狗超时）"],
                "pins": [p for p in src.get("pins", []) if "U5" not in p],
            })
        else:
            m.update({
                "clock": "HSI 16 MHz + MSIS + PLL（U5）；U5 最高 160 MHz",
                "label": "STM32U5", "arch": "Cortex-M33 160 MHz（TrustZone + FPU）",
                "memory": "256 KB–4 MB Flash / 数百 KB SRAM（按型号）",
                "sdk": "STM32CubeU5 v1.7.x（HAL/LL）",
                "docver": "ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册",
                "sources": ["ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）",
                            "ST STM32U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）",
                            "ST STM32CubeU5 v1.7.x HAL/LL Drivers Documentation",
                            "ST STM32U5 系列 Errata 与应用笔记（2026-12 核验）"],
                "commands": ["arm-none-eabi-gcc --version",
                             "cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake",
                             "cmake --build build --target firmware",
                             "STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst",
                             "openocd -f interface/stlink.cfg -f target/stm32u5x.cfg",
                             "arm-none-eabi-size build/firmware.elf", "STM32CubeMX -q project.ioc"],
                "errors": ["HardFault_Handler / SecureFault（TrustZone 违规）",
                           "EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位）",
                           "TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错）",
                           "LPTIM 不计数（LSE/LSI/MSI 未就绪）",
                           "Stop 唤醒后时钟仍为 MSI 导致 UART 波特率错误",
                           "GPDMA 通道/请求映射错误导致传输不启动",
                           "RCC 外设时钟未使能，寄存器写入无效", "IWDG 复位（喂狗超时）"],
            })
    elif key == "stm32-wb-wl":
        is_wl = "WL" in uv
        fc = _stm_fields(key, variant, src)
        m.update({k: fc[k] for k in ("clock", "intc", "timers", "lowpower") if k in fc})
        base_cmds = [c for c in src.get("commands", []) if not c.startswith("openocd")]
        if is_wl:
            m.update({
                "label": "STM32WL", "arch": "Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）",
                "memory": "256 KB Flash / 64 KB SRAM（按型号）",
                "sdk": "STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）",
                "docver": "ST STM32WL55xx Reference Manual / STM32WL 系列数据手册",
                "sources": ["ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）",
                            "ST STM32WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）",
                            "ST STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档",
                            "ST STM32WL 系列 Errata 与应用笔记（2026-12 核验）"],
                "commands": base_cmds[:4] + ["openocd -f interface/stlink.cfg -f target/stm32wlx.cfg"] + base_cmds[4:],
                "errors": ["HardFault_Handler（栈溢出/非法访问）",
                           "EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）",
                           "TIM1 PWM 无输出（BDTR.MOE=0）",
                           "SUBGHZ 射频未初始化/射频开关配置错误导致收发失败",
                           "Stop 模式被射频任务阻止或无法唤醒",
                           "RCC 外设时钟未使能，寄存器写入无效", "IWDG 复位（喂狗超时）"],
                "pins": [("SUBGHZ 射频引脚（Sub-GHz 天线匹配，按 WL 参考设计）" if "RF1/RF2" in p else p)
                         for p in src.get("pins", []) if "SMPS" not in p],
            })
        else:
            m.update({
                "label": "STM32WB", "arch": "Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）",
                "memory": "256 KB–1 MB Flash / 96–256 KB SRAM（按型号）",
                "sdk": "STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）",
                "docver": "ST STM32WB55xx Reference Manual / STM32WB 系列数据手册",
                "sources": ["ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）",
                            "ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）",
                            "ST STM32CubeWB v1.17.x HAL/LL 与无线协议栈文档",
                            "ST STM32WB55 勘误与应用笔记（2026-12 核验）"],
                "commands": base_cmds[:4] + ["openocd -f interface/stlink.cfg -f target/stm32wbx.cfg"] + base_cmds[4:],
                "errors": ["HardFault_Handler（双核 IPCC 死锁/栈溢出）",
                           "EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）",
                           "TIM1 PWM 无输出（BDTR.MOE=0）",
                           "射频核未启动/协议栈未初始化导致 BLE 不可用",
                           "HSEM 未释放导致双核死锁",
                           "Stop 模式被射频协议栈阻止或无法唤醒",
                           "RCC 外设时钟未使能，寄存器写入无效", "IWDG 复位（喂狗超时）"],
                "pins": [("RF1/RF2 射频引脚（2.4 GHz 天线匹配，按 WB 参考设计）" if "RF1/RF2" in p else p)
                         for p in src.get("pins", [])],
            })
    elif key == "nrf52":
        m["intc"] = m.get("intc", "").replace("PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务", "PPI 可在不唤醒 CPU 的情况下连接事件与任务")
    elif key == "nrf54":
        if "H20" in uv:
            m.update({
                "label": "nRF54H20", "arch": "多核 Cortex-M33 + RISC-V 射频/外设核（按型号）",
                "memory": "2 MB NVM + 512 KB RAM + 独立核存储（按型号）",
                "docver": "Nordic nRF54H20 Product Specification（2026-12 核验）",
                "sources": ["Nordic nRF54H20 Product Specification（多核/外设域/GRTC/DPPIC，2026-12 核验）",
                            "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54H20 驱动与 Devicetree 绑定",
                            "Nordic nRF54H20 DK Hardware Guide（多域排针映射）",
                            "Nordic nRF54H20 Errata 与 migration guide（2026-12 核验）"],
                "commands": ["west --version", "west build -b nrf54h20dk/nrf54h20/cpuapp -p", "west flash --runner nrfjprog",
                             "nrfutil device list", "nrfjprog --ids", "west build -t menuconfig"],
                "pins": ["多域 GPIO 端口（按 nRF54H20 PS 与 DK 原理图）", "GPIOTE 输入/输出通道引脚（按 PS）",
                         "GRTC 相关外部事件引脚（按 PS）", "TWIM SDA/SCL / SPIM SCK/MOSI/MISO/CS（按 DK）",
                         "UARTE TX/RX（按 DK）", "SAADC AIN 引脚（按封装）", "SWDIO/SWCLK 调试（按 DK）",
                         "RESET 引脚与 VDD/VDDH 去耦（按参考设计）", "nRF54H20 DK 多域排针（查 DK 硬件指南）"],
                "intc": "多核（Cortex-M33 + RISC-V 射频/外设核）各自中断控制器（按 PS）；外设事件经 DPPIC 分发；TrustZone 划分安全/非安全中断与外设。",
                "timers": "GRTC（Global Real-Time Counter）作为低功耗全局时基 + 各核独立 TIMER 实例（按 PS）。",
                "clock": "HFCLK 64/128 MHz（按型号）+ LFCLK 32.768 kHz（按 PS/DK 板）",
                "errors": [e.replace("nRF5 SDK", "旧版 SDK").replace("nrfx 版本不支持", "nrfx/驱动版本不支持") for e in m.get("errors", [])],
            })
        else:
            m.update({
                "label": "nRF54L15", "arch": "Cortex-M33 128 MHz + RISC-V 协处理器",
                "memory": "1.5 MB NVM + 256 KB RAM",
                "docver": "Nordic nRF54L15 Product Specification（2026-12 核验）",
                "sources": ["Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）",
                            "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定",
                            "Nordic nRF54L15 DK Hardware Guide（排针映射）",
                            "Nordic nRF54L15 Errata 与 migration guide（2026-12 核验）"],
                "commands": ["west --version", "west build -b nrf54l15dk/nrf54l15/cpuapp -p", "west flash --runner nrfjprog",
                             "nrfutil device list", "nrfjprog --ids", "west build -t menuconfig"],
                "pins": ["P0/P1/P2 端口（nRF54L15 按封装可用）", "GPIO 复位后默认输入高阻（按 PS）",
                         "GPIOTE 输入/输出通道引脚", "GRTC 相关外部事件引脚（按 PS）",
                         "TWIM SDA/SCL / SPIM SCK/MOSI/MISO/CS（按 DK）", "UARTE TX/RX 与 SAADC AIN（按 DK/封装）",
                         "SWDIO/SWCLK 调试与 RESET 引脚（按 DK）", "VDD/VDDH 电源与 DEC 去耦",
                         "nRF54L15 DK 排针映射（查 DK 硬件指南）"],
                "intc": "Cortex-M33 NVIC + TrustZone（nRF54L15）；外设事件经 DPPIC 分发；GRTC/DPPIC 中断需在 Devicetree 中正确配置。",
                "timers": "GRTC（Global Real-Time Counter，低功耗全局计数器）+ TIMER 实例（16/24/32-bit，按 PS）。",
                "clock": "HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）",
                "errors": [e.replace("nRF5 SDK", "旧版 SDK").replace("旧版 SDK 驱动访问 nRF54 寄存器", "旧版 SDK 驱动访问寄存器") for e in m.get("errors", [])],
            })
    elif key == "rp2040":
        m["memory"] = "264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash"
    elif key == "msp430f5525":
        m["errors"] = [e.replace("按 F5529 引脚表接线导致功能错（F5525 64-pin 引脚不同）",
                                 "按其他封装引脚表接线导致功能错（F5525 64-pin 引脚不同）")
                       for e in m.get("errors", [])]
    elif key == "stm32-h7":
        if not any(x in uv for x in ("H745", "H747")):
            m["arch"] = re.sub(r"（H745/747 另含 Cortex-M4 240 MHz）|H745/747 另含 Cortex-M4 240 MHz", "", m.get("arch", "")).strip()
            m["docver"] = "ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册"
            srcs = [x for x in m.get("sources", []) if not re.search(r"H745|H747|RM0399|HSEM|双核", x)]
            m["sources"] = srcs if len(srcs) >= 2 else [
                "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）",
                "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表",
                "ST STM32CubeH7 v1.11.x HAL/LL Drivers Documentation",
                "ST STM32H743/H750 Errata（2026-12 核验）"]
            m["intc"] = filter_clauses(m.get("intc", ""), ["H745", "H747", "HSEM", "双核"])
            m["errors"] = [e for e in m.get("errors", []) if not re.search(r"H745|H747|HSEM|双核", e)]
    elif key == "rpi":
        if "PI 5" in uv:
            m.update({"label": "树莓派 5", "arch": "ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器",
                      "memory": "4/8/16 GB LPDDR4X", "clock": "2.4 GHz（四核 A76）",
                      "docver": "Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）",
                      "sources": ["Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）",
                                  "Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档",
                                  "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档",
                                  "Linux 6.6/6.12 内核 RP1 pinctrl/定时器文档（2026-12 核验）"],
                      "commands": ["gpiodetect --version", "gpiodetect", "gpioinfo", "gpioget -c gpiochip0 17",
                                   "gpiomon -c gpiochip0 17", "pinctrl get 12", "vcgencmd measure_temp",
                                   "cat /boot/firmware/config.txt | tail -30", "dtoverlay -l"],
                      "intc": "Linux GPIO 中断经 RP1 pinctrl/GPIO 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或设备树 gpio-keys；内核驱动用 threaded IRQ；设备树 interrupts 属性配置触发类型。"})
        elif "PI 4" in uv or "CM4" in uv:
            m.update({"label": "树莓派 4B/CM4", "arch": "ARM64 BCM2711 四核 Cortex-A72 1.5 GHz", "memory": "2/4/8 GB LPDDR4",
                      "clock": "1.5 GHz（四核 A72）",
                      "docver": "Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）",
                      "sources": ["Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）",
                                  "Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）",
                                  "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档",
                                  "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）"],
                      "commands": ["gpiodetect --version", "gpiodetect", "gpioinfo", "gpioget -c gpiochip0 17",
                                   "gpioinfo", "pinctrl get 12  # Bookworm 安装 raspi-utils 后可用",
                                   "raspi-gpio get 18  # 旧版系统可用", "vcgencmd measure_temp", "dtoverlay -l"],
                      "intc": "Linux GPIO 中断经 pinctrl-bcm2835 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或设备树 gpio-keys；内核驱动用 threaded IRQ；设备树 interrupts 属性配置触发类型。"})
        elif "ZERO" in uv:
            m.update({"label": "树莓派 Zero 2 W", "arch": "ARM64 BCM2710A1 四核 Cortex-A53", "memory": "512 MB LPDDR2",
                      "clock": "1.0 GHz（四核 A53）",
                      "docver": "Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）",
                      "sources": ["Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）",
                                  "Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）",
                                  "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档",
                                  "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）"],
                      "commands": ["gpiodetect --version", "gpiodetect", "gpioinfo", "gpioget -c gpiochip0 17",
                                   "gpiomon -c gpiochip0 17", "pinctrl get 12  # Bookworm 安装 raspi-utils 后可用",
                                   "raspi-gpio get 18  # 旧版系统可用", "vcgencmd measure_temp", "dtoverlay -l"],
                      "intc": "Linux GPIO 中断经 pinctrl-bcm2835 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或设备树 gpio-keys；内核驱动用 threaded IRQ；设备树 interrupts 属性配置触发类型。"})
        elif "PI 3" in uv:
            m.update({"label": "树莓派 3B+", "arch": "ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz", "memory": "1 GB LPDDR2",
                      "clock": "1.2 GHz（四核 A53）",
                      "docver": "Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）",
                      "sources": ["Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）",
                                  "Broadcom BCM2837 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）",
                                  "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档",
                                  "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）"],
                      "commands": ["gpiodetect --version", "gpiodetect", "gpioinfo", "gpioget -c gpiochip0 17",
                                   "gpiomon -c gpiochip0 17", "pinctrl get 12  # Bookworm 安装 raspi-utils 后可用",
                                   "raspi-gpio get 18  # 旧版系统可用", "vcgencmd measure_temp", "dtoverlay -l"],
                      "intc": "Linux GPIO 中断经 pinctrl-bcm2835 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或设备树 gpio-keys；内核驱动用 threaded IRQ；设备树 interrupts 属性配置触发类型。"})
        if "PI 5" not in uv:
            m["errors"] = [("gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号" if "Pi 5" in e
                            else e.replace("Pi 5 或 RP1 编号变化", "板级 gpiochip 编号变化")) for e in m.get("errors", [])]
            m["errors"] = [e.replace("config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）",
                                     "config.txt 修改不生效（Bookworm 路径为 /boot/firmware/config.txt，旧版为 /boot/config.txt）") for e in m["errors"]]
    elif key == "rockchip":
        if "RK3588" in uv:
            m.update({"label": "RK3588/RK3588S", "arch": "ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55",
                      "memory": "4–32 GB LPDDR4X/5", "clock": "2.4 GHz（A76）+ 1.8 GHz（A55）",
                      "docver": "Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）",
                      "sources": ["Rockchip RK3588/RK3588S TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）",
                                  "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档",
                                  "Radxa Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图",
                                  "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"]})
        elif "RK3566" in uv:
            m.update({"label": "RK3566", "arch": "ARM64 RK3566 四核 Cortex-A55", "memory": "1–8 GB LPDDR4/4X",
                      "clock": "2.0 GHz（四核 A55）",
                      "docver": "Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）",
                      "sources": ["Rockchip RK3566 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）",
                                  "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档",
                                  "Orange Pi 3B / Zero 3 板级 Device Tree 与引脚图",
                                  "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"]})
        elif "RK3568" in uv:
            m.update({"label": "RK3568", "arch": "ARM64 RK3568 四核 Cortex-A55 2.0 GHz", "memory": "1–8 GB LPDDR4/4X",
                      "clock": "2.0 GHz（四核 A55）",
                      "docver": "Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）",
                      "sources": ["Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）",
                                  "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档",
                                  "Radxa Rock 3A 等板级 Device Tree 与引脚图",
                                  "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"]})
        m["commands"] = [c.replace("rk3568-rock-3a.dtb", "board.dtb") for c in m.get("commands", [])]
        if not any(x in uv for x in ("RK3588",)):
            m["pins"] = [p.replace("（bank4，RK3588 部分封装有）", "（bank4，按封装可用）") for p in m.get("pins", [])]
        m["pins"] = [p.replace("板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）", "板级 40-pin 排针（按各板引脚图）")
                     for p in m.get("pins", [])]
    elif key == "allwinner":
        base_pins = ["板级 40-pin 排针（按板卡引脚图）", "I2C/SPI/UART/TWI 复用引脚",
                     "PWM 复用引脚（pwm0/pwmX，按板级 DT）", "3.3V/5V/GND 排针引脚",
                     "板载 LED/按键（gpio-leds/gpio-keys）", "调试串口 UART0（ttyS0，115200 8N1）"]
        if "H616" in uv:
            m.update({"label": "全志 H616", "arch": "ARM64 Allwinner H616 四核 Cortex-A53", "memory": "1–4 GB DDR3/LPDDR3",
                      "clock": "1.5 GHz（四核 A53）",
                      "docver": "Allwinner H616 Datasheet / 板级 Device Tree（2026-12 核验）",
                      "sdk": "Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x",
                      "sources": ["Allwinner H616 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）",
                                  "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定",
                                  "Orange Pi Zero 2/3 板级原理图与 Device Tree",
                                  "Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）"],
                      "pins": ["PA/PC/PD/PE/PF/PG 端口（按 H616 手册与板级 DT）"] + base_pins,
                      "intc": "Linux GPIO 中断：设备树 interrupt-parent = <&pio> 与 interrupts 属性；pinctrl-sunxi 配置触发与去抖；GIC（ARM）接收 PIO 中断；用户态用 gpiomon/gpionotify 或 gpio-keys。"})
        elif "D1" in uv or "LICHEE" in uv or "MANGO" in uv:
            m.update({"label": "全志 D1", "arch": "RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz", "memory": "512 MB–1 GB DDR3",
                      "clock": "1.0 GHz（D1）",
                      "docver": "Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）",
                      "sdk": "Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x",
                      "sources": ["Allwinner D1 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）",
                                  "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定",
                                  "Lichee RV Dock / MangoPi MQ-Pro 板级原理图与 Device Tree",
                                  "Linux 6.6/6.12 内核 gpio/pwm/watchdog 与 xfel 文档（2026-12 核验）"],
                      "pins": ["PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual）"] + base_pins,
                      "intc": "Linux GPIO 中断：设备树 interrupt-parent = <&pio> 与 interrupts 属性；pinctrl-sunxi 配置触发与去抖；PLIC（RISC-V）接收 PIO 中断；用户态用 gpiomon/gpionotify 或 gpio-keys。"})
        elif "H6" in uv:
            m.update({"label": "全志 H6", "arch": "ARM64 Allwinner H6 四核 Cortex-A53", "memory": "1–4 GB LPDDR3/4",
                      "clock": "1.8 GHz（四核 A53）",
                      "docver": "Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）",
                      "sdk": "Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x",
                      "sources": ["Allwinner H6 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）",
                                  "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定",
                                  "Orange Pi 3/One Plus 板级原理图与 Device Tree",
                                  "Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）"],
                      "pins": ["PA0–PA31 / PC0–PC31 / PD0–PD31 / PE0–PE31 / PF0–PF31 / PG0–PG31 / PL0–PL15（H6 复用按手册）"] + base_pins,
                      "intc": "Linux GPIO 中断：设备树 interrupt-parent = <&pio> 与 interrupts 属性；pinctrl-sunxi 配置触发与去抖；GIC（ARM）接收 PIO 中断；用户态用 gpiomon/gpionotify 或 gpio-keys。"})
        elif "A64" in uv:
            m.update({"label": "全志 A64", "arch": "ARM64 Allwinner A64 四核 Cortex-A53", "memory": "1–2 GB DDR3L",
                      "clock": "1.15 GHz（四核 A53）",
                      "docver": "Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）",
                      "sdk": "Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x",
                      "sources": ["Allwinner A64 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）",
                                  "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定",
                                  "Pine64 / Orange Pi Win 板级原理图与 Device Tree",
                                  "Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）"],
                      "pins": ["PA0–PA31 / PC0–PC31 / PD0–PD31 / PE0–PE31 / PF0–PF31 / PG0–PG31 / PL0–PL15（A64 复用按手册）"] + base_pins,
                      "intc": "Linux GPIO 中断：设备树 interrupt-parent = <&pio> 与 interrupts 属性；pinctrl-sunxi 配置触发与去抖；GIC（ARM）接收 PIO 中断；用户态用 gpiomon/gpionotify 或 gpio-keys。"})
        elif "H3" in uv:
            m.update({"label": "全志 H3", "arch": "ARM Allwinner H3 四核 Cortex-A7", "memory": "512 MB–1 GB DDR3",
                      "clock": "1.2 GHz（四核 A7）",
                      "docver": "Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）",
                      "sdk": "Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x",
                      "sources": ["Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）",
                                  "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定",
                                  "Orange Pi PC/Zero 板级原理图与 Device Tree",
                                  "Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）"],
                      "pins": ["PA0–PA31 / PC0–PC31 / PD0–PD31 / PE0–PE31 / PF0–PF31 / PG0–PG31 / PL0–PL15（H3 复用按手册）"] + base_pins,
                      "intc": "Linux GPIO 中断：设备树 interrupt-parent = <&pio> 与 interrupts 属性；pinctrl-sunxi 配置触发与去抖；GIC（ARM）接收 PIO 中断；用户态用 gpiomon/gpionotify 或 gpio-keys。"})
        if not any(x in uv for x in ("D1", "LICHEE", "MANGO")):
            m["commands"] = [c.replace("sun8i-h3-orangepi-pc.dtb", "board.dtb") for c in m.get("commands", []) if "xfel" not in c]
        else:
            m["commands"] = [c.replace("sun8i-h3-orangepi-pc.dtb", "board.dtb") for c in m.get("commands", []) if "orangepi-pc.dtb" not in c]
        m["errors"] = [e.replace("D1 使用 H3/H6 的设备树/引脚功能错误（SoC 差异）", "所选 SoC 与板级设备树不匹配导致引脚功能错误")
                       for e in m.get("errors", [])]
    elif key == "other-sbc":
        generic_pins = ["板载 LED/按键 GPIO", "调试串口 UART TX/RX/GND（3.3V 电平）",
                        "I2C/SPI 排针复用引脚", "PWM 排针复用引脚", "电源 5V/3.3V/GND 排针",
                        "USB/以太网/HDMI 外设接口"]
        generic_err = ["gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）",
                       "gpioset EBUSY（被 gpio-keys/LED/驱动占用）",
                       "PWM 无输出（DT overlay 未加载或 PWM 引脚未配置）",
                       "pwm duty_cycle 写 EINVAL（order/period 未设或超范围）",
                       "3.3V GPIO 接入 5V 信号损坏 SoC"]
        if "BEAGLE" in uv or "AM335" in uv:
            m.update({"label": "BeagleBone Black", "arch": "ARM TI AM335x Cortex-A8 1 GHz", "memory": "512 MB DDR3",
                      "clock": "1 GHz（Cortex-A8）",
                      "sdk": "BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）",
                      "docver": "BeagleBone Black System Reference Manual（2026-12 核验）",
                      "sources": ["BeagleBone Black System Reference Manual",
                                  "TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）",
                                  "Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）",
                                  "BeagleBoard Debian 镜像文档（2026-12 核验）"],
                      "pins": ["BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）",
                               "BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）",
                               "BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7）"] + generic_pins,
                      "errors": generic_err[:2] + ["config-pin 报错（未安装/overlay 未加载/pinmux 冲突）",
                                                   "ADC 输入超过 1.8V 损坏（ADC 域为 1.8V）"] + generic_err[2:],
                      "voltage": "3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V",
                      "intc": "Linux GPIO 中断经 AM335x GPIO 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件或设备树 gpio-keys；BeagleBone 可用 config-pin/DT overlay 配置中断与 pinmux；内核驱动用 threaded IRQ。"})
        elif "JETSON" in uv or "ORIN" in uv:
            m.update({"label": "NVIDIA Jetson", "arch": "ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）",
                      "memory": "Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）",
                      "clock": "1.4–2.0 GHz（按模组/功耗模式）",
                      "sdk": "NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x",
                      "docver": "NVIDIA Jetson Developer Guide（2026-12 核验）",
                      "sources": ["NVIDIA Jetson Developer Guide 与 Jetson Linux 文档",
                                  "NVIDIA Jetson Orin Nano / Nano 模组数据手册",
                                  "Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）",
                                  "JetPack 发行说明（2026-12 核验）"],
                      "pins": ["Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）",
                               "Jetson 12-pin/按键排针（按模组载板）"] + generic_pins,
                      "errors": generic_err[:2] + ["Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚",
                                                   "jetson-io.py 不可用（JetPack 版本/硬件不支持）"] + generic_err[2:],
                      "voltage": "3.3V 逻辑；5V 仅供电；GPIO 不耐 5V",
                      "intc": "Linux GPIO 中断经 Tegra GPIO 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件或设备树 gpio-keys；Jetson 可用 Jetson.GPIO add_event_detect 或 libgpiod；内核驱动用 threaded IRQ。"})
        elif "LICHEE" in uv or "D1" in uv or "MANGO" in uv:
            m.update({"label": "Lichee RV（D1）", "arch": "RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz",
                      "memory": "512 MB–1 GB DDR3", "clock": "1.0 GHz（D1）",
                      "sdk": "Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）",
                      "docver": "Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）",
                      "sources": ["Allwinner D1 Datasheet 与 User Manual",
                                  "Lichee RV Dock / MangoPi MQ-Pro 硬件文档",
                                  "Linux 6.6 内核文档（riscv/plic/pwm/watchdog/PREEMPT_RT）",
                                  "Tina Linux 与 mainline D1 文档（2026-12 核验）"],
                      "pins": ["Lichee RV Dock 40-pin（D1，3.3V）"] + generic_pins,
                      "errors": generic_err,
                      "voltage": "3.3V 逻辑；5V 仅供电；GPIO 不耐 5V",
                      "intc": "Linux GPIO 中断经 D1 PIO 控制器汇聚到 PLIC（RISC-V）；用户态用 libgpiod 边沿事件或设备树 gpio-keys；内核驱动用 threaded IRQ。"})
        else:
            m.update({"label": "Orange Pi/NanoPi", "arch": "ARM64 四核（按板型 SoC）", "memory": "1–4 GB（按板型）",
                      "clock": "1.5–2.0 GHz（按板型）",
                      "sdk": "Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）",
                      "docver": "板卡官方用户手册与设备树（2026-12 核验）",
                      "sources": ["Orange Pi / NanoPi 官方用户手册与设备树",
                                  "板载 SoC（Allwinner/Rockchip）数据手册与 TRM",
                                  "Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）",
                                  "Armbian 发行说明（2026-12 核验）"],
                      "pins": ["Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型）"] + generic_pins,
                      "errors": generic_err,
                      "voltage": "3.3V 逻辑；5V 仅供电；GPIO 不耐 5V",
                      "intc": "Linux GPIO 中断经板载 SoC GPIO 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件或设备树 gpio-keys；内核驱动用 threaded IRQ。"})
        m["commands"] = []
    elif key == "linux-tools":
        m["sources"] = ["Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree",
                        "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）",
                        "各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings",
                        "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"]
        m["variants"] = ["libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）",
                         "Linux 6.6 LTS（sysfs GPIO 弃用）", "Linux pinctrl/设备树工具（pinctrl/dtc）",
                         "Device Tree Compiler（dtc 1.7.x）", "Linux pwm/pinctrl/watchdog 子系统"]

    return m

def display_label(key, variant=None):
    meta = SUB[key]
    if key in ("stm32-u0-u5", "stm32-wb-wl"):
        return stm_display_label(key, variant)
    if meta.get("kind", "single") == "single" and meta["group"] == "esp32":
        return ESP_MODEL[_esp_model(key, variant)]["label"]
    if meta.get("kind", "single") == "single" and (meta["group"] == "linux-sbc" or key == "nrf54"):
        return meta_for(key, variant).get("label", meta["label"])
    return meta["label"]


def rtos_tags(dom):
    tags = ["rtos"]
    t = DOMAIN_TAG[dom]
    if t not in tags:
        tags.append(t)
    for x in THEME_TAGS:
        if x not in tags:
            tags.append(x)
    return tags
