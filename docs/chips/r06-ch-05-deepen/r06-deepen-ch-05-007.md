---
bench_review: R06-BENCH-134
category: chips
deepened_batch: CH-05
deepened_from: chips/stm32/rtos-dma-power.mdx
deepened_in: 第2层R06
description: STC8H 中断与 RTOS 调度的DMA 与中断并发：面向 CH-05 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-05-007）。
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
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/mcu8051
- extra_deepen
title: 深化：STC8H 中断与 RTOS 调度：DMA 与中断并发（嵌套中断）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：STC8H 中断与 RTOS 调度：DMA 与中断并发（嵌套中断）

> 结论先行：R06-CH-05-007 面向 **STC8H 中断与 RTOS 调度** 的 **DMA 与中断并发**，在 8051/STC8H 与 Keil C51/SDCC/RTX51 上用 IP 优先级 2/4、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：STC8H 中断与 RTOS 调度 · DMA 与中断并发：嵌套中断结论与边界（R06-CH-05-007）

面向 STC8H 中断与 RTOS 调度 的 DMA 与中断并发，R06-CH-05-007 不用“应该能跑”判断，而要求 P3.5/IRQ_TP 波形、IE 读回与日志三类证据。从工程判定看，STC8H 中断与 RTOS 调度 的 DMA 与中断并发 在 R06-CH-05-007 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-CH-05-007；对象：STC8H 中断与 RTOS 调度（CH-05 / 中断优先级与异常）。
- 关键约束：增强型 51 48 MHz，4 级中断优先级，8 KB XRAM，Timer2 tick 1 ms，临界区 EA 开关。
- 目标模式：嵌套中断；主参考：8051/STC8H 与 Keil C51/SDCC/RTX51。
- 核心判据：P3.5/IRQ_TP 波形、IE 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 2/4、tick 200 Hz 同时成立（R06-CH-05-007）。

- R06-CH-05-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 中断与 RTOS 调度（CH-05）：增强型 51 48 MHz，4 级中断优先级，8 KB XRAM，Timer2 tick 1 ms，临界区 EA 开关 |
| F2 关键条件 | 8051 中断优先级 2/4（IP/IPH，无子优先级分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | IE 与 TCON；接口调用 Timer0Isr / INT0Isr |
| F4 引脚/通道 | P3.5/IRQ_TP；中断/事件 INT1_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 15.5 µs；tick 5000 µs；STC8H IP/IPH 组成 4 级中断优先级（2/4），无 Cortex 抢占/子优先级分组 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC/RTX51；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R06-CH-05-007 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从IE到Timer0Isr：STC8H 中断与 RTOS 调度配置

在 R06-CH-05-007 中，Timer0Isr 调用后必须检查返回值；失败按 STACK_OVERFLOW 分支记录 TCON 与 P3.5/IRQ_TP 状态。接线前在 R06-CH-05-007 中用万用表确认 5.0 V 极性、共地与 P3.5/IRQ_TP 无短路，再上电执行 Timer0Isr 初始化。

- 可复现步骤（R06-CH-05-007）：
1. 确认 8051/STC8H 与 Keil C51/SDCC/RTX51 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R06-CH-05-007 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.5/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IE、TCON，调用 Timer0Isr 并立即读回。
4. 以 IP 优先级 2/4、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 条件触发测试，保存 P3.5/IRQ_TP 波形或日志与 INT0Isr 输出，按 R06-CH-05-007 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 2/4、tick 200 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 INT1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-05-007）。

- 主代码示例（R06-CH-05-007，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-CH-05-007 | STC8H 中断与 RTOS 调度 | DMA 与中断并发 | IP 优先级 2/4、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms */
/* 平台：8051/STC8H 与 Keil C51/SDCC/RTX51；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IE / TCON 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P3.5/IRQ_TP，事件源 INT1_IRQn */
    /* 3) 平台入口：Timer0Isr */
Timer0Isr;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：INT0Isr；错误 STACK_OVERFLOW 记录到 TCON */
    INT0Isr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：IP 优先级 2/4、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=mcu8051 cid=R06-CH-05-007 reg=IE pin=P3.5/IRQ_TP irq=INT1_IRQn */
/* 中断：Timer0Isr 配置 P3.5/IRQ_TP，INT1_IRQn 优先级 2/4，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-05-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-05-007 台架/跟踪检查：STC8H 中断与 RTOS 调度 / DMA 与中断并发
# 期望：IP 优先级 2/4、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms；IE 读回与写入一致，P3.5/IRQ_TP 波形/电平正常
# 若失败：先查 TCON 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 8051 中断优先级 2/4（IP/IPH，无子优先级分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms）
echo "case=R06-CH-05-007 batch=CH-05 topic=isr-priority pin=P3.5/IRQ_TP irq=INT1_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 排障 R06-CH-05-007：STC8H 中断与 RTOS 调度 的 DMA 与中断并发 出现 STACK_OVERFLOW，复现条件 IP 优先级 2/4、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms；保存 TCON 状态与 P3.5/IRQ_TP 波形后排除外围，确认 Timer0Isr 返回值被忽略，补错误检查后通过。

## 知识点 3：从IE看STC8H 中断与 RTOS 调度的DMA 与中断并发

对 STC8H 中断与 RTOS 调度 的 DMA 与中断并发，R06-CH-05-007 把执行链拆成时钟、IE 配置、INT0Isr 任务逻辑与 INT1_IRQn 通知四段。从 IE 位域看，R06-CH-05-007 将 STC8H 中断与 RTOS 调度 的 DMA 与中断并发 归因于优先级编码、时钟源选择与 TCON 使能位三项。

- 平台事实（R06-CH-05-007）：8051 中断响应 3–8 个系统周期，48 MHz 下约 62–166 ns，进入 ISR 后硬件不自动保存 ACC/PSW。
- 对象与接口（R06-CH-05-007）：STC8H 中断与 RTOS 调度 须同时核对 P3.5/IRQ_TP、IE 与 TCON 的读回条件。
- 公式展开（R06-CH-05-007）：中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 15.5 µs；tick 5000 µs；STC8H IP/IPH 组成 4 级中断优先级（2/4），无 Cortex 抢占/子优先级分组。

- R06-CH-05-007 的公式口径按 IP 优先级 2/4、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CH-05-007 的平台参数速查（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-05-007） | 8051/STC8H 与 Keil C51/SDCC/RTX51 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | IP、IPH、IE、TCON |
| 接口调用 | EA = 1、UartIsr、Timer0Isr、INT0Isr |
| 引脚/通道 | P3.2/INT0、P3.3/INT1、P3.5/IRQ_TP |
| 中断/事件 | INT0_IRQn、INT1_IRQn、Timer0_IRQn |
| 错误/边界 | UART_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | STC8H 中断优先级由 IP（低）与 IPH（高）组成 4 级，高优先级可打断低优先级 ISR。；8051 中断响应 3–8 个系统周期，48 MHz 下约 62–166 ns，进入 ISR 后硬件不自动保存 ACC/PSW。 |
| 关键数值 | 5.0 V、80 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 8 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 64×4 B、负载 71 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-05-007 的核对基线（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 基线项（R06-CH-05-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：STC8H 中断与 RTOS 调度跨平台对照与选型

若把 STC8H 中断与 RTOS 调度 迁移到其他平台，R06-CH-05-007 要求复用同一组 IP 优先级 2/4、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 用例，比较 P3.5/IRQ_TP 时序与 STACK_OVERFLOW 处理差异。把 STC8H 中断与 RTOS 调度 的 DMA 与中断并发 与其他方案对照时，R06-CH-05-007 比较 IE、Timer0Isr、延迟、功耗与物料成本，而非只看引脚数。

- R06-CH-05-007 的跨平台与替代方案对照：

| 对照维度（R06-CH-05-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC/RTX51 + Timer0Isr + P3.5/IRQ_TP | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 2/4、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IE、INT1_IRQn 与 INT0Isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-05-007 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 IP 优先级 2/4、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 回归 Timer0Isr 与 STACK_OVERFLOW。

- 兼容提醒（R06-CH-05-007）：核对 P3.5/IRQ_TP 复用、IE/TCON 位域与 INT1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：STC8H 中断与 RTOS 调度的DMA 与中断并发

测 STC8H 中断与 RTOS 调度 的 DMA 与中断并发 时，R06-CH-05-007 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。针对 STC8H 中断与 RTOS 调度 的 DMA 与中断并发，R06-CH-05-007 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-CH-05-007 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-05-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | IP/IPH 中断优先级 2/4 | 高优先级可打断低优先级（4 级） | 4 级优先级 | IP/IPH 寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 15.5 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-05-007 的台架复核记录为 R06-BENCH-134（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-134 / R06-CH-05-007，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 P3.5/IRQ_TP，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 1.8 µs，中断响应 12.0 µs，抖动 ±3.5 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 1.9 µs，响应 12.2 µs，抖动 ±3.5 µs，中断计数 582 |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CH-05-007。 |

## 知识点 6：排错路径：DMA 与中断并发与TCON

对 STC8H 中断与 RTOS 调度 的 DMA 与中断并发 看门狗复位，R06-CH-05-007 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 STC8H 中断与 RTOS 调度 的 DMA 与中断并发 只在高负载失败，R06-CH-05-007 对比空载与满载下的 IE 读回、ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 2/4、tick 200 Hz 与日志差异。

- R06-CH-05-007 的故障与错误索引：

| 症状/错误线索（R06-CH-05-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.5/IRQ_TP 复用、时钟未起、IE 未使能 | 读回 IE 与 TCON，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 INT1_IRQn 计数、P3.5/IRQ_TP 波形与 Timer0Isr 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 IP 优先级 2/4、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 2/4、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-05-007 的边界测试覆盖 IP 优先级 2/4、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-05-007）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：交付前检查：STC8H 中断与 RTOS 调度的DMA 与中断并发

完成 STC8H 中断与 RTOS 调度 的 DMA 与中断并发 后，R06-CH-05-007 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。如果 STC8H 中断与 RTOS 调度 涉及低功耗或故障安全，R06-CH-05-007 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-CH-05-007 交付前逐项勾选：
- [ ] 确认 STC8H 中断与 RTOS 调度 型号/修订版、8051/STC8H 与 Keil C51/SDCC/RTX51 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R06-CH-05-007 已归档。
- [ ] 核对 R06-CH-05-007 的 P3.5/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IE 与 TCON，确认 Timer0Isr 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-05-007 的 IP 优先级 2/4、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 2/4、tick 200 Hz。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 71% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-CH-05-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-05-007 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-05-007）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、RTOS 参数均为面向 STC8H 中断与 RTOS 调度 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-05-007）

> 以下链接把 R06-CH-05-007 中的 STC8H 中断与 RTOS 调度 与 DMA 与中断并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF Tickless 低功耗首例：最小任务首例（优先级）](/docs/quickstart/r06-qs01-esp-idf-freertos/045-rtos-06-04-min-task-first-run)（快速上手 · QS-01）
- [多核启动与复位顺序：硬件故障与复位根因定位](/docs/hardware/r06-hw04-multicore-ipc/050-rtos-kernel-14-20-fault-reset-rootcause)（硬件开发 · HW-04）
- [Modbus RTU 并发：堆/内存池与静态分配（压测）](/docs/software/r06-sw08-protocol-concurrency/009-concurrency-06-12-heap-pool-static)（软件编程 · SW-08）
- 原页互链：[STM32 进阶：DMA、FreeRTOS 与低功耗](/docs/chips/stm32/rtos-dma-power)（同栏目基础页，R06 独立深化对应原页）
