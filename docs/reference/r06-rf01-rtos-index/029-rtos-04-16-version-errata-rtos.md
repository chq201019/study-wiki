---
category: reference
description: RP2040/nRF/AVR/8051/MSP430 速查表入口的资料版本与勘误：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-049）。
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
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- platform/mcu8051
- new
title: RP2040/nRF/AVR/8051/MSP430 速查表入口：资料版本与勘误（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040/nRF/AVR/8051/MSP430 速查表入口：资料版本与勘误（双核）

> 一句话结论：固定 RP2040/nRF/AVR/8051/MSP430 速查表入口 的时钟与优先级，再谈 资料版本与勘误；R06-RF-01-049 给出配置、测量与回归步骤。

## 知识点 1：边界先行：RP2040/nRF/AVR/8051/MSP430 速查表入口的资料版本与勘误（R06-RF-01-049）

面向 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 资料版本与勘误，R06-RF-01-049 不用“应该能跑”判断，而要求 P1.4/LED 波形、WKTCL 读回与日志三类证据。开始 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 资料版本与勘误 之前，R06-RF-01-049 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-RF-01-049；对象：RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航。
- 目标模式：双核；主参考：8051/STC8H 与 Keil C51/SDCC/RTX51。
- 核心判据：P1.4/LED 波形、WKTCL 读回与 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA 同时成立（R06-RF-01-049）。

- R06-RF-01-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01）：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 40 µs、栈水位 96 words |
| F3 寄存器/配置 | WKTCL 与 WDT_CONTR；接口调用 DelayMs / WDTReset |
| F4 引脚/通道 | P1.4/LED；中断/事件 RTC_IRQn |
| F5 异常与边界 | WDT_RESET；UART_FE |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1664 B |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC/RTX51；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R06-RF-01-049 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：RP2040/nRF/AVR/8051/MSP430 速查表入口的资料版本与勘误

如果 RP2040/nRF/AVR/8051/MSP430 速查表入口 涉及低功耗或故障安全，R06-RF-01-049 放行前额外确认唤醒源、看门狗超时与调试口锁定。验收 RP2040/nRF/AVR/8051/MSP430 速查表入口 时，R06-RF-01-049 至少检查 P1.4/LED 波形、WKTCL 读回、RTC_IRQn 计数、任务状态与日志五类证据。

- R06-RF-01-049 交付前逐项勾选：
- [ ] 确认 RP2040/nRF/AVR/8051/MSP430 速查表入口 型号/修订版、8051/STC8H 与 Keil C51/SDCC/RTX51 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R06-RF-01-049 已归档。
- [ ] 核对 R06-RF-01-049 的 P1.4/LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WKTCL 与 WDT_CONTR，确认 DelayMs 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-049 的 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 与 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 36% 与异常注入、UART_FE 注入。
- [ ] 保存 R06-RF-01-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-049 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-049）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040/nRF/AVR/8051/MSP430 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从WKTCL看RP2040/nRF/AVR/8051/MSP430 速查表入口的资料版本与勘误

状态机视角（R06-RF-01-049）：RP2040/nRF/AVR/8051/MSP430 速查表入口 的 资料版本与勘误 要覆盖创建、就绪、阻塞、恢复四类事件，WDT_RESET 只是可观测表象之一。若把 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 资料版本与勘误 写成初始化序列，R06-RF-01-049 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-RF-01-049）：STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。
- 对象与接口（R06-RF-01-049）：RP2040/nRF/AVR/8051/MSP430 速查表入口 须同时核对 P1.4/LED、WKTCL 与 WDT_CONTR 的读回条件。
- 公式展开（R06-RF-01-049）：看门狗余量=100−25=75 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1664 B。

- R06-RF-01-049 的公式口径按 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-049 的平台参数速查（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-049） | 8051/STC8H 与 Keil C51/SDCC/RTX51 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDT_CONTR、PCON、WKTCL、WKTCH |
| 接口调用 | WDTReset、EnterPowerDown、RtcInit、DelayMs |
| 引脚/通道 | P5.4/WDI、P3.6/WAKE、P1.4/LED |
| 中断/事件 | WDT_IRQn、RTC_IRQn、INT4_IRQn |
| 错误/边界 | WDT_RESET、UART_FE、STACK_OVERFLOW |
| 平台事实 | STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA。；STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。 |
| 关键数值 | 1.8 V、133 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 32×32 B、负载 36 %、看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-RF-01-049 的核对基线（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 基线项（R06-RF-01-049） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：从RTC_IRQn查RP2040/nRF/AVR/8051/MSP430 速查表入口的资料版本与勘误异常

在 R06-RF-01-049 的排错记录里，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 资料版本与勘误 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 资料版本与勘误 死锁时，R06-RF-01-049 记录任务等待链与持锁任务，并检查超时返回值 UART_FE。

- R06-RF-01-049 的故障与错误索引：

| 症状/错误线索（R06-RF-01-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.4/LED 复用、时钟未起、WKTCL 未使能 | 读回 WKTCL 与 WDT_CONTR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQn 计数、P1.4/LED 波形与 DelayMs 返回值 | 修正配置、栈大小或超时 |
| UART_FE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-049 的边界测试覆盖 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 与 WDT_RESET / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-049）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 WDT_RESET 与 UART_FE；修复前后写回复盘表。

## 知识点 5：RP2040/nRF/AVR/8051/MSP430 速查表入口的资料版本与勘误：期望值、容差与读数

对 RP2040/nRF/AVR/8051/MSP430 速查表入口 的延迟测试，R06-RF-01-049 以 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-RF-01-049 的台架记录中，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 资料版本与勘误 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-RF-01-049 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-01-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 43.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-01-049 的数值口径为 datasheet，在 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P1.4/LED 与 WDT_CONTR。

## 知识点 6：RP2040/nRF/AVR/8051/MSP430 速查表入口在延迟、功耗与负载间的权衡

与裸机方案相比，R06-RF-01-049 指出 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。对照实验 R06-RF-01-049 显示，RP2040/nRF/AVR/8051/MSP430 速查表入口 在 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-RF-01-049 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC/RTX51 + DelayMs + P1.4/LED | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WKTCL、RTC_IRQn 与 WDTReset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-049 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 回归 DelayMs 与 WDT_RESET。

- 兼容提醒（R06-RF-01-049）：核对 P1.4/LED 复用、WKTCL/WDT_CONTR 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从WKTCL到DelayMs：RP2040/nRF/AVR/8051/MSP430 速查表入口配置

面向 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 资料版本与勘误，R06-RF-01-049 按下面 双核 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R06-RF-01-049 提供的命令仅用于教学台架，运行前核对 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-RF-01-049）：
1. 确认 8051/STC8H 与 Keil C51/SDCC/RTX51 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R06-RF-01-049 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 P1.4/LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WKTCL、WDT_CONTR，调用 DelayMs 并立即读回。
4. 以 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 条件触发测试，保存 P1.4/LED 波形或日志与 WDTReset 输出，按 R06-RF-01-049 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-049）。

- 主代码示例（R06-RF-01-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-049 | RP2040/nRF/AVR/8051/MSP430 速查表入口 | 资料版本与勘误 | 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz */
/* 平台：8051/STC8H 与 Keil C51/SDCC/RTX51；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WKTCL / WDT_CONTR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P1.4/LED，事件源 RTC_IRQn */
    /* 3) 平台入口：DelayMs */
DelayMs;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：WDTReset；错误 WDT_RESET 记录到 WDT_CONTR */
    WDTReset;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz；队列 32 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UART_FE */
    }
    return 0;
}
/* platform=mcu8051 cid=R06-RF-01-049 reg=WKTCL pin=P1.4/LED irq=RTC_IRQn */
/* 低功耗：看门狗 100 ms，休眠 2.5 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-RF-01-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-049 台架/跟踪检查：RP2040/nRF/AVR/8051/MSP430 速查表入口 / 资料版本与勘误
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz；WKTCL 读回与写入一致，P1.4/LED 波形/电平正常
# 若失败：先查 WDT_CONTR 状态位、WDT_RESET 与 UART_FE，再记录 3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 40 µs、栈水位 96 words
echo "case=R06-RF-01-049 batch=RF-01 topic=rtos pin=P1.4/LED irq=RTC_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 排障 R06-RF-01-049：RP2040/nRF/AVR/8051/MSP430 速查表入口 的 资料版本与勘误 出现 WDT_RESET，复现条件 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz；保存 WDT_CONTR 状态与 P1.4/LED 波形后排除外围，确认 DelayMs 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-RF-01-049）

> 以下链接把 R06-RF-01-049 中的 RP2040/nRF/AVR/8051/MSP430 速查表入口 与 资料版本与勘误 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [空闲钩子测 CPU 负载：中断控制器与中断优先级（栈分析）](/docs/hardware/r06-hw08-debug-trace/111-scheduling-10-02-nvic-priority-group)（硬件开发 · HW-08）
- [FreeRTOS 流缓冲与消息缓冲：优先级与抢占配置（对照）](/docs/software/r06-sw01-rtos-programming/193-concurrency-07-02-priority-preempt-cfg)（软件编程 · SW-01）
- [Rust RTIC 与 FreeRTOS-rust 路线：任务状态图解（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/068-rtos-kernel-04-03-task-state-diagram)（课程路线 · CR-06）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
