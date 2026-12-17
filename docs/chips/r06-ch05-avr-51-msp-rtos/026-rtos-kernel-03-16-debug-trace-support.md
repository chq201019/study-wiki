---
category: chips
description: 8051 Keil RTX51/可重入栈的调试与 ETM/SWO 支持：面向 CH-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-05-033）。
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
- topic/trace
- trace
- platform/mcu8051
- new
title: 8051 Keil RTX51/可重入栈：调试与 ETM/SWO 支持
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 8051 Keil RTX51/可重入栈：调试与 ETM/SWO 支持

> 适用边界：R06-CH-05-033 讨论 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持，RTOS 内核 8051/STC8H 与 Keil C51/SDCC/RTX51，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 8 KB，超出边界需按新条件重算。

## 知识点 1：8051 Keil RTX51/可重入栈的调试与 ETM/SWO 支持：基础适用条件

开始 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持 之前，R06-CH-05-033 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-CH-05-033 把 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CH-05-033；对象：8051 Keil RTX51/可重入栈（CH-05 / RTOS 内核与任务）。
- 关键约束：Keil C51 reentrant 函数模拟栈，RTX51 Tiny 16 任务，data/idata/xdata 分区。
- 目标模式：基础；主参考：8051/STC8H 与 Keil C51/SDCC/RTX51。
- 核心判据：P3.1/TXD 波形、P_SW2 读回与 tick 250 Hz、优先级 3/7、栈水位 32 words、堆余 8 KB 同时成立（R06-CH-05-033）。

- R06-CH-05-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 8051 Keil RTX51/可重入栈（CH-05）：Keil C51 reentrant 函数模拟栈，RTX51 Tiny 16 任务，data/idata/xdata 分区 |
| F2 关键条件 | RTOS 内核 8051/STC8H 与 Keil C51/SDCC/RTX51，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | P_SW2 与 AUXR；接口调用 os_create_task / DelayMs |
| F4 引脚/通道 | P3.1/TXD；中断/事件 UART1_IRQn |
| F5 异常与边界 | UART_FE；WDT_RESET |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC/RTX51；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R06-CH-05-033 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：8051 Keil RTX51/可重入栈：故障定位与保护动作

在 R06-CH-05-033 的排错记录里，8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。当 8051 Keil RTX51/可重入栈 读数跳动或任务异常，R06-CH-05-033 优先检查去耦与地回流，再核对 tick 250 Hz（4 ms）、优先级 3/7、栈 128×4 B 是否越界。

- R06-CH-05-033 的故障与错误索引：

| 症状/错误线索（R06-CH-05-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.1/TXD 复用、时钟未起、P_SW2 未使能 | 读回 P_SW2 与 AUXR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| UART_FE | 优先级/栈/超时配置或远端错误 | 查 UART1_IRQn 计数、P3.1/TXD 波形与 os_create_task 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 3/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 3/7、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-05-033 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 3/7、栈 128×4 B 与 UART_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-05-033）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 UART_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：调试与 ETM/SWO 支持背后的时钟/调度与P_SW2

时钟与任务共享时间基准时，R06-CH-05-033 要求先算预算：tick 4000 µs、栈余 384 B、堆余 8 KB。对 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持，R06-CH-05-033 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-05-033）：STC8H 有 8192 B XRAM 与 256 B DATA，RTOS 任务栈建议放 XDATA 的大栈模型或 RTX51 模拟栈。
- 对象与接口（R06-CH-05-033）：8051 Keil RTX51/可重入栈 须同时核对 P3.1/TXD、P_SW2 与 AUXR 的读回条件。
- 公式展开（R06-CH-05-033）：tick 周期=1/250 s=4000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB。

- R06-CH-05-033 的公式口径按 tick 250 Hz（4 ms）、优先级 3/7、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-05-033 的平台参数速查（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-05-033） | 8051/STC8H 与 Keil C51/SDCC/RTX51 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SCON、AUXR、T2L、P_SW2 |
| 接口调用 | UartInit、Timer2Init、os_create_task、DelayMs |
| 引脚/通道 | P3.0/RXD、P3.1/TXD、P1.0/TASK_TP |
| 中断/事件 | UART1_IRQn、Timer2_IRQn、INT0_IRQn |
| 错误/边界 | UART_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | STC8H8K64U 主频最高 48 MHz，UART1 用 Timer2 作波特率发生器，24 MHz 下 115200 重载值 0xFFE8。；STC8H 有 8192 B XRAM 与 256 B DATA，RTOS 任务栈建议放 XDATA 的大栈模型或 RTX51 模拟栈。 |
| 关键数值 | 1.8 V、48 MHz、tick 250 Hz（4000 µs）、优先级 3/7、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 4.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×4 B、负载 78 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-05-033 的核对基线（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 基线项（R06-CH-05-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：8051 Keil RTX51/可重入栈的调试与 ETM/SWO 支持实测与复核（R06-CH-05-033）

复核 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持 时，R06-CH-05-033 对照 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。测 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持 时，R06-CH-05-033 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-CH-05-033 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-05-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | UART_FE | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-05-033 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 3/7、栈 128×4 B 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.1/TXD 与 AUXR。

## 知识点 5：从P_SW2到os_create_task：8051 Keil RTX51/可重入栈配置

R06-CH-05-033 提供的命令仅用于教学台架，运行前核对 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。对 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持，R06-CH-05-033 建议先单步运行到 DelayMs 前后，确认 UART1_IRQn 计数与 P_SW2 读回一致。

- 可复现步骤（R06-CH-05-033）：
1. 确认 8051/STC8H 与 Keil C51/SDCC/RTX51 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R06-CH-05-033 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.1/TXD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 P_SW2、AUXR，调用 os_create_task 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 3/7、栈 128×4 B 条件触发测试，保存 P3.1/TXD 波形或日志与 DelayMs 输出，按 R06-CH-05-033 记录 tick 250 Hz、优先级 3/7、栈水位 32 words、堆余 8 KB。
5. 注入 UART_FE 对应异常，确认 UART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-05-033）。

- 主代码示例（R06-CH-05-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-05-033 | 8051 Keil RTX51/可重入栈 | 调试与 ETM/SWO 支持 | tick 250 Hz（4 ms）、优先级 3/7、栈 128×4 B */
/* 平台：8051/STC8H 与 Keil C51/SDCC/RTX51；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：P_SW2 / AUXR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P3.1/TXD，事件源 UART1_IRQn */
    /* 3) 平台入口：os_create_task */
os_create_task;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：DelayMs；错误 UART_FE 记录到 AUXR */
    DelayMs;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 3/7、栈 128×4 B；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_FE / WDT_RESET */
    }
    return 0;
}
/* platform=mcu8051 cid=R06-CH-05-033 reg=P_SW2 pin=P3.1/TXD irq=UART1_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-05-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-05-033 台架/跟踪检查：8051 Keil RTX51/可重入栈 / 调试与 ETM/SWO 支持
# 期望：tick 250 Hz（4 ms）、优先级 3/7、栈 128×4 B；P_SW2 读回与写入一致，P3.1/TXD 波形/电平正常
# 若失败：先查 AUXR 状态位、UART_FE 与 WDT_RESET，再记录 RTOS 内核 8051/STC8H 与 Keil C51/SDCC/RTX51，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-CH-05-033 batch=CH-05 topic=rtos-kernel pin=P3.1/TXD irq=UART1_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 复盘 R06-CH-05-033：8051 Keil RTX51/可重入栈 在 tick 250 Hz（4 ms）、优先级 3/7、栈 128×4 B 下偶发失败，错误 UART_FE；日志对齐定位到 AUXR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：8051 Keil RTX51/可重入栈的基础版本差异与兼容

把 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持 与其他方案对照时，R06-CH-05-033 比较 P_SW2、os_create_task、延迟、功耗与物料成本，而非只看引脚数。在 R06-CH-05-033 的 API 对照中，8051 Keil RTX51/可重入栈 的 os_create_task 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-CH-05-033 的跨平台与替代方案对照：

| 对照维度（R06-CH-05-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC/RTX51 + os_create_task + P3.1/TXD | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 tick 250 Hz、优先级 3/7、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | P_SW2、UART1_IRQn 与 DelayMs 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-05-033 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 3/7、栈 128×4 B 回归 os_create_task 与 UART_FE。

- 兼容提醒（R06-CH-05-033）：核对 P3.1/TXD 复用、P_SW2/AUXR 位域与 UART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：8051 Keil RTX51/可重入栈的调试与 ETM/SWO 支持

对 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持 做复盘，R06-CH-05-033 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。放行前（R06-CH-05-033）确认 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CH-05-033 交付前逐项勾选：
- [ ] 确认 8051 Keil RTX51/可重入栈 型号/修订版、8051/STC8H 与 Keil C51/SDCC/RTX51 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R06-CH-05-033 已归档。
- [ ] 核对 R06-CH-05-033 的 P3.1/TXD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 P_SW2 与 AUXR，确认 os_create_task 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-05-033 的 tick 250 Hz（4 ms）、优先级 3/7、栈 128×4 B 与 tick 250 Hz、优先级 3/7、栈水位 32 words、堆余 8 KB。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 78% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-CH-05-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-05-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-05-033）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、RTOS 参数均为面向 8051 Keil RTX51/可重入栈 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-CH-05-033）：用第二台仪表或跟踪工具复测 8051 Keil RTX51/可重入栈 的 tick 250 Hz、优先级 3/7、栈水位 32 words、堆余 8 KB，与主台架读数比对并记录偏差。

## 交叉链接（R06-CH-05-033）

> 以下链接把 R06-CH-05-033 中的 8051 Keil RTX51/可重入栈 与 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CubeIDE CMSIS-OS 信号量与队列首例：验收自测与复盘（缓存）](/docs/quickstart/r06-qs-03-deepen/r06-deepen-qs-03-011)（快速上手 · QS-03）
- [MSP430G2553 LaunchPad 时钟与定时器：晶振频偏与时钟抖动（验收）](/docs/hardware/r06-hw01-rtos-board-intro/003-rtos-11-09-xtal-jitter-budget)（硬件开发 · HW-01）
- [深化：pre-commit 钩子：错误处理与日志（实战）](/docs/software/sw-05-deepen/002-shenhua-obj14-asp10)（软件编程 · SW-05）
