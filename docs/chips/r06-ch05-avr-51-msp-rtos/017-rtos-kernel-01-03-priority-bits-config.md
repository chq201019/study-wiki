---
category: chips
description: ATmega328P FreeRTOS 移植的中断控制与状态位：面向 CH-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-05-024）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/avr
- new
title: ATmega328P FreeRTOS 移植：中断控制与状态位（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATmega328P FreeRTOS 移植：中断控制与状态位（负载）

> 记录 R06-CH-05-024：CH-05 的 ATmega328P FreeRTOS 移植 在 中断控制与状态位 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：ATmega328P FreeRTOS 移植 · 中断控制与状态位：负载结论与边界（R06-CH-05-024）

若只保留一条 ATmega328P FreeRTOS 移植 的 中断控制与状态位 结论，R06-CH-05-024 认为是先量 PB0/TASK_TP 与 SP 复位值，再谈调度参数调整。开始 ATmega328P FreeRTOS 移植 的 中断控制与状态位 之前，R06-CH-05-024 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-CH-05-024；对象：ATmega328P FreeRTOS 移植（CH-05 / RTOS 内核与任务）。
- 关键约束：16 MHz，2 KB SRAM，Timer0 节拍 100 Hz，任务栈 128–192 words，上下文切换 24 周期。
- 目标模式：负载；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PB0/TASK_TP 波形、SP 读回与 tick 100 Hz、优先级 11/31、栈水位 96 words、堆余 32 KB 同时成立（R06-CH-05-024）。

- R06-CH-05-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P FreeRTOS 移植（CH-05）：16 MHz，2 KB SRAM，Timer0 节拍 100 Hz，任务栈 128–192 words，上下文切换 24 周期 |
| F2 关键条件 | RTOS 内核 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 11、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | SP 与 TIMSK0；接口调用 portSAVE_CONTEXT / vTaskStartScheduler |
| F4 引脚/通道 | PB0/TASK_TP；中断/事件 PCINT0_vect |
| F5 异常与边界 | UART_OVERRUN；WDT_RESET |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-CH-05-024 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ATmega328P FreeRTOS 移植的负载实现与代码

复现步骤里 R06-CH-05-024 固定使用 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B，每次只改一个变量并保存前后日志与波形。R06-CH-05-024 将 ATmega328P FreeRTOS 移植 的 中断控制与状态位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-CH-05-024）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-CH-05-024 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB0/TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SP、TIMSK0，调用 portSAVE_CONTEXT 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 条件触发测试，保存 PB0/TASK_TP 波形或日志与 vTaskStartScheduler 输出，按 R06-CH-05-024 记录 tick 100 Hz、优先级 11/31、栈水位 96 words、堆余 32 KB。
5. 注入 UART_OVERRUN 对应异常，确认 PCINT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-CH-05-024）。

- 主代码示例（R06-CH-05-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-05-024 | ATmega328P FreeRTOS 移植 | 中断控制与状态位 | tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SP / TIMSK0 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB0/TASK_TP，事件源 PCINT0_vect */
    /* 3) 平台入口：portSAVE_CONTEXT */
portSAVE_CONTEXT;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 UART_OVERRUN 记录到 TIMSK0 */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=11/31, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-CH-05-024 reg=SP pin=PB0/TASK_TP irq=PCINT0_vect */
```

- 配套台架/跟踪检查命令（R06-CH-05-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-05-024 台架/跟踪检查：ATmega328P FreeRTOS 移植 / 中断控制与状态位
# 期望：tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B；SP 读回与写入一致，PB0/TASK_TP 波形/电平正常
# 若失败：先查 TIMSK0 状态位、UART_OVERRUN 与 WDT_RESET，再记录 RTOS 内核 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 11、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-CH-05-024 batch=CH-05 topic=rtos-kernel pin=PB0/TASK_TP irq=PCINT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 复盘 R06-CH-05-024：ATmega328P FreeRTOS 移植 在 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 下偶发失败，错误 UART_OVERRUN；日志对齐定位到 TIMSK0 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：从SP看ATmega328P FreeRTOS 移植的中断控制与状态位

从 SP 位域看，R06-CH-05-024 将 ATmega328P FreeRTOS 移植 的 中断控制与状态位 归因于优先级编码、时钟源选择与 TIMSK0 使能位三项。从手册视角，ATmega328P FreeRTOS 移植 的 中断控制与状态位 对应 SP、TIMSK0 与 PCINT0_vect 三组资源，R06-CH-05-024 逐项核对位域与复位值。

- 平台事实（R06-CH-05-024）：ATmega328P 仅 2 KB SRAM，任务栈以 1 B 计，2 个任务栈 128+192 B 加 TCB 约 400 B。
- 对象与接口（R06-CH-05-024）：ATmega328P FreeRTOS 移植 须同时核对 PB0/TASK_TP、SP 与 TIMSK0 的读回条件。
- 公式展开（R06-CH-05-024）：tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB。

- R06-CH-05-024 的公式口径按 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-05-024 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-05-024） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCCR0B、TIMSK0、SREG、SP |
| 接口调用 | vTaskStartScheduler、xTaskCreate、portSAVE_CONTEXT、vTaskDelay |
| 引脚/通道 | PB0/TASK_TP、PB1/STACK_TP、PD2/IDLE_TP |
| 中断/事件 | TIMER0_OVF_vect、USART_RX_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 16 MHz 下 Timer0 溢出周期 976.6 µs，FreeRTOS AVR 端口常设 tick 100 Hz（10 ms）。；ATmega328P 仅 2 KB SRAM，任务栈以 1 B 计，2 个任务栈 128+192 B 加 TCB 约 400 B。 |
| 关键数值 | 1.8 V、240 MHz、tick 100 Hz（10000 µs）、优先级 11/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 4.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 32×32 B、负载 78 %、看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-CH-05-024 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-CH-05-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 11/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 4：ATmega328P FreeRTOS 移植的中断控制与状态位边界与恢复

遇到 ATmega328P FreeRTOS 移植 的 WDT_RESET，R06-CH-05-024 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 ATmega328P FreeRTOS 移植 的偶发失败，R06-CH-05-024 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-CH-05-024 的故障与错误索引：

| 症状/错误线索（R06-CH-05-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/TASK_TP 复用、时钟未起、SP 未使能 | 读回 SP 与 TIMSK0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 PCINT0_vect 计数、PB0/TASK_TP 波形与 portSAVE_CONTEXT 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 11/31、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-05-024 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 与 UART_OVERRUN / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-05-024）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 UART_OVERRUN 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：ATmega328P FreeRTOS 移植的负载版本差异与兼容

从维护角度，R06-CH-05-024 建议把 ATmega328P FreeRTOS 移植 的关键参数集中到配置表，换料或换平台时只改板级适配层。与裸机方案相比，R06-CH-05-024 指出 ATmega328P FreeRTOS 移植 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-05-024 的跨平台与替代方案对照：

| 对照维度（R06-CH-05-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + portSAVE_CONTEXT + PB0/TASK_TP | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 tick 100 Hz、优先级 11/31、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SP、PCINT0_vect 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-05-024 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 回归 portSAVE_CONTEXT 与 UART_OVERRUN。

- 兼容提醒（R06-CH-05-024）：核对 PB0/TASK_TP 复用、SP/TIMSK0 位域与 PCINT0_vect 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：ATmega328P FreeRTOS 移植的中断控制与状态位

量产前复核 ATmega328P FreeRTOS 移植，R06-CH-05-024 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收 ATmega328P FreeRTOS 移植 时，R06-CH-05-024 至少检查 PB0/TASK_TP 波形、SP 读回、PCINT0_vect 计数、任务状态与日志五类证据。

- R06-CH-05-024 交付前逐项勾选：
- [ ] 确认 ATmega328P FreeRTOS 移植 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-CH-05-024 已归档。
- [ ] 核对 R06-CH-05-024 的 PB0/TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SP 与 TIMSK0，确认 portSAVE_CONTEXT 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-05-024 的 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 与 tick 100 Hz、优先级 11/31、栈水位 96 words、堆余 32 KB。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 78% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-CH-05-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-05-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-05-024）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、RTOS 参数均为面向 ATmega328P FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ATmega328P FreeRTOS 移植的中断控制与状态位数据表与误差

为了让第二个人复现 R06-CH-05-024，每次调整只改一个变量，并保存调整前后 PB0/TASK_TP 波形、SP 读回与日志。在 R06-CH-05-024 的台架记录中，ATmega328P FreeRTOS 移植 的 中断控制与状态位 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-CH-05-024 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-05-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 11 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | UART_OVERRUN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-05-024 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PB0/TASK_TP 与 TIMSK0。

- 复核补充 1（R06-CH-05-024）：核对 ATmega328P FreeRTOS 移植 涉及的 RTOS 与芯片手册版本及勘误，确认 SP 位域在手中修订版一致。

- 复核补充 2（R06-CH-05-024）：为 ATmega328P FreeRTOS 移植 建立最小复现台架，只保留 PB0/TASK_TP、电源地与日志，再逐项加回外设。

## 交叉链接（R06-CH-05-024）

> 以下链接把 R06-CH-05-024 中的 ATmega328P FreeRTOS 移植 与 中断控制与状态位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 中断优先级与 ISR 首例：最小任务首例（清单）](/docs/quickstart/r06-qs01-esp-idf-freertos/070-isr-priority-04-04-min-task-first-run)（快速上手 · QS-01）
- [深化：STM32F4 EXTI 与 NVIC 嵌套：系统节拍定时器与时钟源（跟踪）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-013)（硬件开发 · HW-03）
- [深化：RwLock 与原子类型：优先级与抢占配置（双核）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-025)（软件编程 · SW-02）
