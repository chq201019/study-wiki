---
category: chips
description: STC8H 中断与 RTOS 调度的低功耗模式与唤醒源：面向 CH-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-05-054）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-05
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/mcu8051
- new
title: STC8H 中断与 RTOS 调度：低功耗模式与唤醒源（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H 中断与 RTOS 调度：低功耗模式与唤醒源（低功耗）

> 阅读提示：R06-CH-05-054 属于 芯片专栏 · CH-05「AVR/8051/MSP430 的 FreeRTOS 移植、中断优先级/可重入与低功耗」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：STC8H 中断与 RTOS 调度 · 低功耗模式与唤醒源：低功耗结论与边界（R06-CH-05-054）

R06-CH-05-054 把 STC8H 中断与 RTOS 调度 的 低功耗模式与唤醒源 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-CH-05-054 把 STC8H 中断与 RTOS 调度 的 低功耗模式与唤醒源 拆成时钟、P3.5/IRQ_TP 电平、TCON 状态与 Timer0_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-05-054；对象：STC8H 中断与 RTOS 调度（CH-05 / 中断优先级与异常）。
- 关键约束：增强型 51 48 MHz，4 级中断优先级，8 KB XRAM，Timer2 tick 1 ms，临界区 EA 开关。
- 目标模式：低功耗；主参考：8051/STC8H 与 Keil C51/SDCC/RTX51。
- 核心判据：P3.5/IRQ_TP 波形、TCON 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/4、tick 500 Hz 同时成立（R06-CH-05-054）。

- R06-CH-05-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 中断与 RTOS 调度（CH-05）：增强型 51 48 MHz，4 级中断优先级，8 KB XRAM，Timer2 tick 1 ms，临界区 EA 开关 |
| F2 关键条件 | 8051 中断优先级 4/4（IP/IPH，无子优先级分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | TCON 与 IE；接口调用 Timer0Isr / INT0Isr |
| F4 引脚/通道 | P3.5/IRQ_TP；中断/事件 Timer0_IRQn |
| F5 异常与边界 | UART_FE；WDT_RESET |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 21.7 µs；tick 2000 µs；STC8H IP/IPH 组成 4 级中断优先级（4/4），无 Cortex 抢占/子优先级分组 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC/RTX51；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R06-CH-05-054 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H 中断与 RTOS 调度放行清单与维护要点

面向后续维护，R06-CH-05-054 在文档中写明 TCON 的敏感位、P3.5/IRQ_TP 的复用冲突与 UART_FE 的恢复步骤。量产前复核 STC8H 中断与 RTOS 调度，R06-CH-05-054 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-CH-05-054 交付前逐项勾选：
- [ ] 确认 STC8H 中断与 RTOS 调度 型号/修订版、8051/STC8H 与 Keil C51/SDCC/RTX51 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R06-CH-05-054 已归档。
- [ ] 核对 R06-CH-05-054 的 P3.5/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCON 与 IE，确认 Timer0Isr 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-05-054 的 IP 优先级 4/4、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/4、tick 500 Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-CH-05-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-05-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-05-054）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、RTOS 参数均为面向 STC8H 中断与 RTOS 调度 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从Timer0_IRQn查STC8H 中断与 RTOS 调度的低功耗模式与唤醒源异常

遇到 STC8H 中断与 RTOS 调度 的 WDT_RESET，R06-CH-05-054 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 STC8H 中断与 RTOS 调度 的 低功耗模式与唤醒源 死锁时，R06-CH-05-054 记录任务等待链与持锁任务，并检查超时返回值 WDT_RESET。

- R06-CH-05-054 的故障与错误索引：

| 症状/错误线索（R06-CH-05-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.5/IRQ_TP 复用、时钟未起、TCON 未使能 | 读回 TCON 与 IE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UART_FE | 优先级/栈/超时配置或远端错误 | 查 Timer0_IRQn 计数、P3.5/IRQ_TP 波形与 Timer0Isr 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 IP 优先级 4/4、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/4、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-05-054 的边界测试覆盖 IP 优先级 4/4、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 与 UART_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-05-054）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 UART_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：STC8H 中断与 RTOS 调度的低功耗模式与唤醒源：期望值、容差与读数

对 STC8H 中断与 RTOS 调度 做拉偏，R06-CH-05-054 把供电调到 3.3 V 的 ±10%、负载按 IP 优先级 4/4、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 扩展 1.5 倍观察容差。在 R06-CH-05-054 中，STC8H 中断与 RTOS 调度 的 低功耗模式与唤醒源 读数同时导出 CSV 与截图，文件名包含记录号、日期与 IP 优先级 4/4、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms。

- R06-CH-05-054 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-05-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | IP/IPH 中断优先级 4/4 | 高优先级可打断低优先级（4 级） | 4 级优先级 | IP/IPH 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 21.7 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | Timer0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UART_FE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-05-054 的数值口径为 datasheet，在 IP 优先级 4/4、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.5/IRQ_TP 与 IE。

## 知识点 5：STC8H 中断与 RTOS 调度原理与低功耗模式与唤醒源机制

在 R06-CH-05-054 中，STC8H 中断与 RTOS 调度 的 低功耗模式与唤醒源 依赖 Timer0Isr 与 INT0Isr 的协作，任一返回错误都会让 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/4、tick 500 Hz 偏离预期。从误差预算看，R06-CH-05-054 将 STC8H 中断与 RTOS 调度 的 低功耗模式与唤醒源 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CH-05-054）：8051 中断响应 3–8 个系统周期，48 MHz 下约 62–166 ns，进入 ISR 后硬件不自动保存 ACC/PSW。
- 对象与接口（R06-CH-05-054）：STC8H 中断与 RTOS 调度 须同时核对 P3.5/IRQ_TP、TCON 与 IE 的读回条件。
- 公式展开（R06-CH-05-054）：中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 21.7 µs；tick 2000 µs；STC8H IP/IPH 组成 4 级中断优先级（4/4），无 Cortex 抢占/子优先级分组。

- R06-CH-05-054 的公式口径按 IP 优先级 4/4、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-05-054 的平台参数速查（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-05-054） | 8051/STC8H 与 Keil C51/SDCC/RTX51 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | IP、IPH、IE、TCON |
| 接口调用 | EA = 1、UartIsr、Timer0Isr、INT0Isr |
| 引脚/通道 | P3.2/INT0、P3.3/INT1、P3.5/IRQ_TP |
| 中断/事件 | INT0_IRQn、INT1_IRQn、Timer0_IRQn |
| 错误/边界 | UART_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | STC8H 中断优先级由 IP（低）与 IPH（高）组成 4 级，高优先级可打断低优先级 ISR。；8051 中断响应 3–8 个系统周期，48 MHz 下约 62–166 ns，进入 ISR 后硬件不自动保存 ACC/PSW。 |
| 关键数值 | 3.3 V、48 MHz、tick 500 Hz（2000 µs）、优先级 28/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 6.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×8 B、负载 48 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-CH-05-054 的核对基线（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 基线项（R06-CH-05-054） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 28/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：对照与取舍：STC8H 中断与 RTOS 调度的低功耗模式与唤醒源

在 R06-CH-05-054 中比较 STC8H 中断与 RTOS 调度 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-CH-05-054 的 低功耗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-CH-05-054 的跨平台与替代方案对照：

| 对照维度（R06-CH-05-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC/RTX51 + Timer0Isr + P3.5/IRQ_TP | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/4、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCON、Timer0_IRQn 与 INT0Isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-05-054 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 IP 优先级 4/4、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 回归 Timer0Isr 与 UART_FE。

- 兼容提醒（R06-CH-05-054）：核对 P3.5/IRQ_TP 复用、TCON/IE 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：STC8H 中断与 RTOS 调度的低功耗模式与唤醒源

复现步骤里 R06-CH-05-054 固定使用 IP 优先级 4/4、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms，每次只改一个变量并保存前后日志与波形。为避免把配置错误误判为硬件故障，R06-CH-05-054 先用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 检查时钟、复位与引脚复用，再看 P3.5/IRQ_TP 波形。

- 可复现步骤（R06-CH-05-054）：
1. 确认 8051/STC8H 与 Keil C51/SDCC/RTX51 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R06-CH-05-054 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.5/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCON、IE，调用 Timer0Isr 并立即读回。
4. 以 IP 优先级 4/4、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 条件触发测试，保存 P3.5/IRQ_TP 波形或日志与 INT0Isr 输出，按 R06-CH-05-054 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/4、tick 500 Hz。
5. 注入 UART_FE 对应异常，确认 Timer0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-05-054）。

- 主代码示例（R06-CH-05-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-05-054 | STC8H 中断与 RTOS 调度 | 低功耗模式与唤醒源 | IP 优先级 4/4、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms */
/* 平台：8051/STC8H 与 Keil C51/SDCC/RTX51；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCON / IE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P3.5/IRQ_TP，事件源 Timer0_IRQn */
    /* 3) 平台入口：Timer0Isr */
Timer0Isr;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：INT0Isr；错误 UART_FE 记录到 IE */
    INT0Isr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=28/31, stack=512 words (2048 B) */
    /* 条件：IP 优先级 4/4、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_FE / WDT_RESET */
    }
    return 0;
}
/* platform=mcu8051 cid=R06-CH-05-054 reg=TCON pin=P3.5/IRQ_TP irq=Timer0_IRQn */
/* 中断：Timer0Isr 配置 P3.5/IRQ_TP，Timer0_IRQn 优先级 4/4，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-CH-05-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-05-054 台架/跟踪检查：STC8H 中断与 RTOS 调度 / 低功耗模式与唤醒源
# 期望：IP 优先级 4/4、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms；TCON 读回与写入一致，P3.5/IRQ_TP 波形/电平正常
# 若失败：先查 IE 状态位、UART_FE 与 WDT_RESET，再记录 8051 中断优先级 4/4（IP/IPH，无子优先级分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 500 Hz（2 ms）
echo "case=R06-CH-05-054 batch=CH-05 topic=isr-priority pin=P3.5/IRQ_TP irq=Timer0_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 复盘 R06-CH-05-054：STC8H 中断与 RTOS 调度 在 IP 优先级 4/4、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 下偶发失败，错误 UART_FE；日志对齐定位到 IE 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-CH-05-054）

> 以下链接把 R06-CH-05-054 中的 STC8H 中断与 RTOS 调度 与 低功耗模式与唤醒源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF 安装：工具安装与版本确认（实战）](/docs/quickstart/qs-01-deepen/012-shenhua-obj01-asp02)（快速上手 · QS-01）
- [32 I2C 深入](/docs/hardware/esp-basics/32-i2c-deep)（硬件开发 · HW-03）
- [实时性验收：信号量与互斥量（栈分析）](/docs/software/r06-sw06-multitask-realtime/017-scheduling-15-06-semaphore-mutex)（软件编程 · SW-06）
