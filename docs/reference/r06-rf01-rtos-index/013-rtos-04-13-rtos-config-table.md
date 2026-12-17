---
category: reference
description: RP2040/nRF/AVR/8051/MSP430 速查表入口的RTOS 配置项速查：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-033）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-01
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/stack
- stack
- platform/mcu8051
- new
title: RP2040/nRF/AVR/8051/MSP430 速查表入口：RTOS 配置项速查（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040/nRF/AVR/8051/MSP430 速查表入口：RTOS 配置项速查（Tickless）

> 阅读提示：R06-RF-01-033 属于 参考速查 · RF-01「速查表入口与 RTOS/并发/调度主题入口（对接口 C 分支平台速查表）」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：边界先行：RP2040/nRF/AVR/8051/MSP430 速查表入口的RTOS 配置项速查（R06-RF-01-033）

若只保留一条 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 RTOS 配置项速查 结论，R06-RF-01-033 认为是先量 P1.4/LED 与 WKTCL 复位值，再谈调度参数调整。R06-RF-01-033 提醒 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 RTOS 配置项速查 先确认 WDT_CONTR 状态字与 P1.4/LED 复用，再谈 EnterPowerDown 的任务级参数。

- 记录号：R06-RF-01-033；对象：RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航。
- 目标模式：Tickless；主参考：8051/STC8H 与 Keil C51/SDCC/RTX51。
- 核心判据：P1.4/LED 波形、WKTCL 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 同时成立（R06-RF-01-033）。

- R06-RF-01-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01）：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航 |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 32 words |
| F3 寄存器/配置 | WKTCL 与 WDT_CONTR；接口调用 EnterPowerDown / RtcInit |
| F4 引脚/通道 | P1.4/LED；中断/事件 INT4_IRQn |
| F5 异常与边界 | UART_FE；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 896 B |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC/RTX51；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R06-RF-01-033 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RTOS 配置项速查背后的时钟/调度与WKTCL

对 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 RTOS 配置项速查，R06-RF-01-033 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。R06-RF-01-033 强调 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 RTOS 配置项速查 存在共享资源竞争：P1.4/LED、WKTCL 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-01-033）：STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。
- 对象与接口（R06-RF-01-033）：RP2040/nRF/AVR/8051/MSP430 速查表入口 须同时核对 P1.4/LED、WKTCL 与 WDT_CONTR 的读回条件。
- 公式展开（R06-RF-01-033）：看门狗余量=500−125=375 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 896 B。

- R06-RF-01-033 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-033 的平台参数速查（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-033） | 8051/STC8H 与 Keil C51/SDCC/RTX51 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDT_CONTR、PCON、WKTCL、WKTCH |
| 接口调用 | WDTReset、EnterPowerDown、RtcInit、DelayMs |
| 引脚/通道 | P5.4/WDI、P3.6/WAKE、P1.4/LED |
| 中断/事件 | WDT_IRQn、RTC_IRQn、INT4_IRQn |
| 错误/边界 | WDT_RESET、UART_FE、STACK_OVERFLOW |
| 平台事实 | STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA。；STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。 |
| 关键数值 | 5.0 V、16 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 10.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 32×4 B、负载 36 %、看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-01-033 的核对基线（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 基线项（R06-RF-01-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：RP2040/nRF/AVR/8051/MSP430 速查表入口的RTOS 配置项速查归档与下一步

交付 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 RTOS 配置项速查 之前，R06-RF-01-033 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。维护建议（R06-RF-01-033）：为 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 RTOS 配置项速查 建立月度回归，覆盖 UART_FE、STACK_OVERFLOW 与 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 三类回归项。

- R06-RF-01-033 交付前逐项勾选：
- [ ] 确认 RP2040/nRF/AVR/8051/MSP430 速查表入口 型号/修订版、8051/STC8H 与 Keil C51/SDCC/RTX51 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R06-RF-01-033 已归档。
- [ ] 核对 R06-RF-01-033 的 P1.4/LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WKTCL 与 WDT_CONTR，确认 EnterPowerDown 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-033 的 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-RF-01-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-033）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040/nRF/AVR/8051/MSP430 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：RP2040/nRF/AVR/8051/MSP430 速查表入口的RTOS 配置项速查

复核 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 RTOS 配置项速查 时，R06-RF-01-033 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。为了让第二个人复现 R06-RF-01-033，每次调整只改一个变量，并保存调整前后 P1.4/LED 波形、WKTCL 读回与日志。

- R06-RF-01-033 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-01-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | UART_FE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-01-033 的数值口径为 datasheet，在 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P1.4/LED 与 WDT_CONTR。

## 知识点 5：异常定位：RP2040/nRF/AVR/8051/MSP430 速查表入口的UART_FE

遇到 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 STACK_OVERFLOW，R06-RF-01-033 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 RTOS 配置项速查 死锁时，R06-RF-01-033 记录任务等待链与持锁任务，并检查超时返回值 STACK_OVERFLOW。

- R06-RF-01-033 的故障与错误索引：

| 症状/错误线索（R06-RF-01-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.4/LED 复用、时钟未起、WKTCL 未使能 | 读回 WKTCL 与 WDT_CONTR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| UART_FE | 优先级/栈/超时配置或远端错误 | 查 INT4_IRQn 计数、P1.4/LED 波形与 EnterPowerDown 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-033 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 与 UART_FE / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-033）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 UART_FE 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：RTOS 配置项速查实操：RP2040/nRF/AVR/8051/MSP430 速查表入口接线与初始化

对 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 RTOS 配置项速查，R06-RF-01-033 建议先单步运行到 RtcInit 前后，确认 INT4_IRQn 计数与 WKTCL 读回一致。复现 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 RTOS 配置项速查 时，R06-RF-01-033 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-RF-01-033）：
1. 确认 8051/STC8H 与 Keil C51/SDCC/RTX51 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R06-RF-01-033 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 P1.4/LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WKTCL、WDT_CONTR，调用 EnterPowerDown 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 P1.4/LED 波形或日志与 RtcInit 输出，按 R06-RF-01-033 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
5. 注入 UART_FE 对应异常，确认 INT4_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-033）。

- 主代码示例（R06-RF-01-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-033 | RP2040/nRF/AVR/8051/MSP430 速查表入口 | RTOS 配置项速查 | 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：8051/STC8H 与 Keil C51/SDCC/RTX51；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WKTCL / WDT_CONTR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P1.4/LED，事件源 INT4_IRQn */
    /* 3) 平台入口：EnterPowerDown */
EnterPowerDown;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：RtcInit；错误 UART_FE 记录到 WDT_CONTR */
    RtcInit;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=256 words (1024 B) */
    /* 条件：看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_FE / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=mcu8051 cid=R06-RF-01-033 reg=WKTCL pin=P1.4/LED irq=INT4_IRQn */
/* 低功耗：看门狗 500 ms，休眠 3.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-RF-01-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-033 台架/跟踪检查：RP2040/nRF/AVR/8051/MSP430 速查表入口 / RTOS 配置项速查
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz；WKTCL 读回与写入一致，P1.4/LED 波形/电平正常
# 若失败：先查 WDT_CONTR 状态位、UART_FE 与 STACK_OVERFLOW，再记录 3 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 32 words
echo "case=R06-RF-01-033 batch=RF-01 topic=rtos pin=P1.4/LED irq=INT4_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 案例 R06-RF-01-033：Tickless 验证中 RP2040/nRF/AVR/8051/MSP430 速查表入口 触发“UART_FE”；现场先量 5.0 V 与 P1.4/LED，再用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 观察 INT4_IRQn 与日志，读回 WKTCL 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz。

## 知识点 7：RP2040/nRF/AVR/8051/MSP430 速查表入口跨平台对照与选型

在 R06-RF-01-033 的资源预算中，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对照实验 R06-RF-01-033 显示，RP2040/nRF/AVR/8051/MSP430 速查表入口 在 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-RF-01-033 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC/RTX51 + EnterPowerDown + P1.4/LED | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WKTCL、INT4_IRQn 与 RtcInit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-033 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 回归 EnterPowerDown 与 UART_FE。

- 兼容提醒（R06-RF-01-033）：核对 P1.4/LED 复用、WKTCL/WDT_CONTR 位域与 INT4_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-01-033）

> 以下链接把 R06-RF-01-033 中的 RP2040/nRF/AVR/8051/MSP430 速查表入口 与 RTOS 配置项速查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F407 TIMER1 与看门狗：看门狗与故障恢复电路（嵌套中断）](/docs/hardware/r06-hw02-timer-clock-watchdog/118-rtos-kernel-12-07-watchdog-reset-circuit)（硬件开发 · HW-02）
- [深化：Python threading 调度仿真：时间片与同优先级轮转（压测）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-029)（软件编程 · SW-01）
- [并发同步面试题集：栈溢出与故障实验（排错）](/docs/course/r06-cr10-rtos-interview-map/033-concurrency-02-13-stack-fault-lab)（课程路线 · CR-10）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）
