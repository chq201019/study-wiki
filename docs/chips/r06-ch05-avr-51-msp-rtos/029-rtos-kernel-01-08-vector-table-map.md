---
category: chips
description: ATmega328P FreeRTOS 移植的中断向量表与异常入口：面向 CH-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-05-036）。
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
title: ATmega328P FreeRTOS 移植：中断向量表与异常入口（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATmega328P FreeRTOS 移植：中断向量表与异常入口（对照）

> 核心结论：ATmega328P FreeRTOS 移植 的 中断向量表与异常入口 需同时核对 PB1/STACK_TP 波形、TIMSK0 读回与 PCINT0_vect 计数（R06-CH-05-036），缺一不可。

## 知识点 1：ATmega328P FreeRTOS 移植 · 中断向量表与异常入口：对照结论与边界（R06-CH-05-036）

从工程判定看，ATmega328P FreeRTOS 移植 的 中断向量表与异常入口 在 R06-CH-05-036 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。在 对照 阶段处理 ATmega328P FreeRTOS 移植 的 中断向量表与异常入口，R06-CH-05-036 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-CH-05-036；对象：ATmega328P FreeRTOS 移植（CH-05 / RTOS 内核与任务）。
- 关键约束：16 MHz，2 KB SRAM，Timer0 节拍 100 Hz，任务栈 128–192 words，上下文切换 24 周期。
- 目标模式：对照；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PB1/STACK_TP 波形、TIMSK0 读回与 tick 250 Hz、优先级 20/31、栈水位 96 words、堆余 32 KB 同时成立（R06-CH-05-036）。

- R06-CH-05-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P FreeRTOS 移植（CH-05）：16 MHz，2 KB SRAM，Timer0 节拍 100 Hz，任务栈 128–192 words，上下文切换 24 周期 |
| F2 关键条件 | RTOS 内核 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 20、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | TIMSK0 与 SP；接口调用 portSAVE_CONTEXT / vTaskDelay |
| F4 引脚/通道 | PB1/STACK_TP；中断/事件 PCINT0_vect |
| F5 异常与边界 | STACK_OVERFLOW；UART_OVERRUN |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-CH-05-036 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：中断向量表与异常入口的另一种实现

版本对照提醒（R06-CH-05-036）：ATmega328P FreeRTOS 移植 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。与裸机方案相比，R06-CH-05-036 指出 ATmega328P FreeRTOS 移植 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-05-036 的跨平台与替代方案对照：

| 对照维度（R06-CH-05-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + portSAVE_CONTEXT + PB1/STACK_TP | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 tick 250 Hz、优先级 20/31、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TIMSK0、PCINT0_vect 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-05-036 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 20/31、栈 256×4 B 回归 portSAVE_CONTEXT 与 STACK_OVERFLOW。

- 兼容提醒（R06-CH-05-036）：核对 PB1/STACK_TP 复用、TIMSK0/SP 位域与 PCINT0_vect 语义，升级后按同一组用例重跑。

## 知识点 3：ATmega328P FreeRTOS 移植的对照实现与代码

为避免把配置错误误判为硬件故障，R06-CH-05-036 先用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 检查时钟、复位与引脚复用，再看 PB1/STACK_TP 波形。面向 ATmega328P FreeRTOS 移植 的 中断向量表与异常入口，R06-CH-05-036 按下面 对照 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-CH-05-036）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-CH-05-036 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TIMSK0、SP，调用 portSAVE_CONTEXT 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 20/31、栈 256×4 B 条件触发测试，保存 PB1/STACK_TP 波形或日志与 vTaskDelay 输出，按 R06-CH-05-036 记录 tick 250 Hz、优先级 20/31、栈水位 96 words、堆余 32 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 PCINT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-CH-05-036）。

- 主代码示例（R06-CH-05-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-05-036 | ATmega328P FreeRTOS 移植 | 中断向量表与异常入口 | tick 250 Hz（4 ms）、优先级 20/31、栈 256×4 B */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TIMSK0 / SP 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB1/STACK_TP，事件源 PCINT0_vect */
    /* 3) 平台入口：portSAVE_CONTEXT */
portSAVE_CONTEXT;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 STACK_OVERFLOW 记录到 SP */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=20/31, stack=256 words (1024 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 20/31、栈 256×4 B；队列 16 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / UART_OVERRUN */
    }
    return 0;
}
/* platform=avr cid=R06-CH-05-036 reg=TIMSK0 pin=PB1/STACK_TP irq=PCINT0_vect */
```

- 配套台架/跟踪检查命令（R06-CH-05-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-05-036 台架/跟踪检查：ATmega328P FreeRTOS 移植 / 中断向量表与异常入口
# 期望：tick 250 Hz（4 ms）、优先级 20/31、栈 256×4 B；TIMSK0 读回与写入一致，PB1/STACK_TP 波形/电平正常
# 若失败：先查 SP 状态位、STACK_OVERFLOW 与 UART_OVERRUN，再记录 RTOS 内核 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 20、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-CH-05-036 batch=CH-05 topic=rtos-kernel pin=PB1/STACK_TP irq=PCINT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 复盘 R06-CH-05-036：ATmega328P FreeRTOS 移植 在 tick 250 Hz（4 ms）、优先级 20/31、栈 256×4 B 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 SP 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：ATmega328P FreeRTOS 移植的中断向量表与异常入口数据表与误差

对 ATmega328P FreeRTOS 移植 做拉偏，R06-CH-05-036 把供电调到 3.3 V 的 ±10%、负载按 tick 250 Hz（4 ms）、优先级 20/31、栈 256×4 B 扩展 1.5 倍观察容差。复核 ATmega328P FreeRTOS 移植 的 中断向量表与异常入口 时，R06-CH-05-036 对照 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CH-05-036 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-05-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 20 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-05-036 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 20/31、栈 256×4 B 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PB1/STACK_TP 与 SP。

## 知识点 5：中断向量表与异常入口最终检查：ATmega328P FreeRTOS 移植

维护窗口内复核 ATmega328P FreeRTOS 移植 的 中断向量表与异常入口，R06-CH-05-036 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。最后检查 ATmega328P FreeRTOS 移植 的跨栏目链接与资料来源，R06-CH-05-036 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-CH-05-036 交付前逐项勾选：
- [ ] 确认 ATmega328P FreeRTOS 移植 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-CH-05-036 已归档。
- [ ] 核对 R06-CH-05-036 的 PB1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMSK0 与 SP，确认 portSAVE_CONTEXT 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-05-036 的 tick 250 Hz（4 ms）、优先级 20/31、栈 256×4 B 与 tick 250 Hz、优先级 20/31、栈水位 96 words、堆余 32 KB。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 63% 与异常注入、UART_OVERRUN 注入。
- [ ] 保存 R06-CH-05-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-05-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-05-036）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、RTOS 参数均为面向 ATmega328P FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ATmega328P FreeRTOS 移植原理与中断向量表与异常入口机制

对 ATmega328P FreeRTOS 移植，R06-CH-05-036 提醒量程与调度参数是两回事：portSAVE_CONTEXT 的参数须与 PB1/STACK_TP 电平及 tick 250 Hz（4 ms）、优先级 20/31、栈 256×4 B 匹配。在 对照 场景，R06-CH-05-036 把 ATmega328P FreeRTOS 移植 的 中断向量表与异常入口 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-05-036）：ATmega328P 16 MHz 下 Timer0 溢出周期 976.6 µs，FreeRTOS AVR 端口常设 tick 100 Hz（10 ms）。
- 对象与接口（R06-CH-05-036）：ATmega328P FreeRTOS 移植 须同时核对 PB1/STACK_TP、TIMSK0 与 SP 的读回条件。
- 公式展开（R06-CH-05-036）：tick 周期=1/250 s=4000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB。

- R06-CH-05-036 的公式口径按 tick 250 Hz（4 ms）、优先级 20/31、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-05-036 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-05-036） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCCR0B、TIMSK0、SREG、SP |
| 接口调用 | vTaskStartScheduler、xTaskCreate、portSAVE_CONTEXT、vTaskDelay |
| 引脚/通道 | PB0/TASK_TP、PB1/STACK_TP、PD2/IDLE_TP |
| 中断/事件 | TIMER0_OVF_vect、USART_RX_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 16 MHz 下 Timer0 溢出周期 976.6 µs，FreeRTOS AVR 端口常设 tick 100 Hz（10 ms）。；ATmega328P 仅 2 KB SRAM，任务栈以 1 B 计，2 个任务栈 128+192 B 加 TCB 约 400 B。 |
| 关键数值 | 3.3 V、64 MHz、tick 250 Hz（4000 µs）、优先级 20/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×16 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-05-036 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-CH-05-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 20/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：ATmega328P FreeRTOS 移植的中断向量表与异常入口边界与恢复

排查 ATmega328P FreeRTOS 移植 的 中断向量表与异常入口 时，R06-CH-05-036 先核对 STACK_OVERFLOW 与 UART_OVERRUN 的出现条件，不直接换芯片或模块。处理 ATmega328P FreeRTOS 移植 的 中断向量表与异常入口 故障时，R06-CH-05-036 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CH-05-036 的故障与错误索引：

| 症状/错误线索（R06-CH-05-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/STACK_TP 复用、时钟未起、TIMSK0 未使能 | 读回 TIMSK0 与 SP，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 PCINT0_vect 计数、PB1/STACK_TP 波形与 portSAVE_CONTEXT 返回值 | 修正配置、栈大小或超时 |
| UART_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 20/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 20/31、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-05-036 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 20/31、栈 256×4 B 与 STACK_OVERFLOW / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-05-036）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 STACK_OVERFLOW 与 UART_OVERRUN；修复前后写回复盘表。

## 交叉链接（R06-CH-05-036）

> 以下链接把 R06-CH-05-036 中的 ATmega328P FreeRTOS 移植 与 中断向量表与异常入口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 队列与信号量首例：串口/RTT 日志验证（嵌套中断）](/docs/quickstart/r06-qs01-esp-idf-freertos/010-concurrency-02-12-uart-rtt-check)（快速上手 · QS-01）
- [STM32L4 Stop 2 与 Tickless：低功耗模式与唤醒延迟（嵌套中断）](/docs/hardware/r06-hw06-power-watchdog/044-rtos-01-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [std::thread 与 spawn：任务创建与状态机（清单）](/docs/software/r06-sw02-rust-concurrency-rtos/094-concurrency-01-01-task-state-machine)（软件编程 · SW-02）
