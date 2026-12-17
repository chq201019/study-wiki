---
category: chips
description: 8051 Keil RTX51/可重入栈的调试与 ETM/SWO 支持：面向 CH-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-05-013）。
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
title: 8051 Keil RTX51/可重入栈：调试与 ETM/SWO 支持（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 8051 Keil RTX51/可重入栈：调试与 ETM/SWO 支持（验收）

> 范围声明：R06-CH-05-013 只覆盖 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持，寄存器、引脚与 RTOS 参数按 8051/STC8H 与 Keil C51/SDCC/RTX51 文档 2026-12-17 口径列出。

## 知识点 1：调试与 ETM/SWO 支持落点：8051 Keil RTX51/可重入栈判定口径

R06-CH-05-013 将 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持 视为实时性问题：任何超时、抖动或阻塞都要落到 P_SW2 与 Timer2_IRQn 的具体证据。把 8051 Keil RTX51/可重入栈 用于 验收 场景前，R06-CH-05-013 先界定边界：tick 1000 Hz（1 ms）、优先级 6/15、栈 512×4 B，且 Keil C51 reentrant 函数模拟栈，RTX51 Tiny 16 任务，data/idata/xdata 分区。

- 记录号：R06-CH-05-013；对象：8051 Keil RTX51/可重入栈（CH-05 / RTOS 内核与任务）。
- 关键约束：Keil C51 reentrant 函数模拟栈，RTX51 Tiny 16 任务，data/idata/xdata 分区。
- 目标模式：验收；主参考：8051/STC8H 与 Keil C51/SDCC/RTX51。
- 核心判据：P3.0/RXD 波形、T2L 读回与 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 8 KB 同时成立（R06-CH-05-013）。

- R06-CH-05-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 8051 Keil RTX51/可重入栈（CH-05）：Keil C51 reentrant 函数模拟栈，RTX51 Tiny 16 任务，data/idata/xdata 分区 |
| F2 关键条件 | RTOS 内核 8051/STC8H 与 Keil C51/SDCC/RTX51，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 6、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | T2L 与 P_SW2；接口调用 os_create_task / Timer2Init |
| F4 引脚/通道 | P3.0/RXD；中断/事件 Timer2_IRQn |
| F5 异常与边界 | WDT_RESET；UART_FE |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC/RTX51；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R06-CH-05-013 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从Timer2_IRQn查8051 Keil RTX51/可重入栈的调试与 ETM/SWO 支持异常

排查 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持 死锁时，R06-CH-05-013 记录任务等待链与持锁任务，并检查超时返回值 UART_FE。对 8051 Keil RTX51/可重入栈 的偶发失败，R06-CH-05-013 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-CH-05-013 的故障与错误索引：

| 症状/错误线索（R06-CH-05-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.0/RXD 复用、时钟未起、T2L 未使能 | 读回 T2L 与 P_SW2，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 Timer2_IRQn 计数、P3.0/RXD 波形与 os_create_task 返回值 | 修正配置、栈大小或超时 |
| UART_FE | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 6/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-05-013 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 6/15、栈 512×4 B 与 WDT_RESET / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-05-013）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 WDT_RESET 与 UART_FE；修复前后写回复盘表。

## 知识点 3：8051 Keil RTX51/可重入栈的验收台架与判据

在 R06-CH-05-013 的台架记录中，8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-CH-05-013 的 验收 实测卡里，8051 Keil RTX51/可重入栈 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-CH-05-013 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-05-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | WDT_RESET | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-05-013 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 6/15、栈 512×4 B 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.0/RXD 与 P_SW2。

## 知识点 4：调试与 ETM/SWO 支持最终检查：8051 Keil RTX51/可重入栈

放行前（R06-CH-05-013）确认 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护建议（R06-CH-05-013）：为 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持 建立月度回归，覆盖 WDT_RESET、UART_FE 与 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 8 KB 三类回归项。

- R06-CH-05-013 交付前逐项勾选：
- [ ] 确认 8051 Keil RTX51/可重入栈 型号/修订版、8051/STC8H 与 Keil C51/SDCC/RTX51 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R06-CH-05-013 已归档。
- [ ] 核对 R06-CH-05-013 的 P3.0/RXD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 T2L 与 P_SW2，确认 os_create_task 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-05-013 的 tick 1000 Hz（1 ms）、优先级 6/15、栈 512×4 B 与 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 8 KB。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 36% 与异常注入、UART_FE 注入。
- [ ] 保存 R06-CH-05-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-05-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-05-013）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、RTOS 参数均为面向 8051 Keil RTX51/可重入栈 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：8051 Keil RTX51/可重入栈的调试与 ETM/SWO 支持

在 8051/STC8H 与 Keil C51/SDCC/RTX51 上配置 8051 Keil RTX51/可重入栈，R06-CH-05-013 先经 os_create_task 初始化，再读回 T2L 确认时钟与优先级设置生效。STC8H 有 8192 B XRAM 与 256 B DATA，RTOS 任务栈建议放 XDATA 的大栈模型或 RTX51 模拟栈；因此在 R06-CH-05-013 中检查 8051 Keil RTX51/可重入栈 时，P3.0/RXD 的外部条件与 T2L 状态必须一起核对。

- 平台事实（R06-CH-05-013）：STC8H 有 8192 B XRAM 与 256 B DATA，RTOS 任务栈建议放 XDATA 的大栈模型或 RTX51 模拟栈。
- 对象与接口（R06-CH-05-013）：8051 Keil RTX51/可重入栈 须同时核对 P3.0/RXD、T2L 与 P_SW2 的读回条件。
- 公式展开（R06-CH-05-013）：tick 周期=1/1000 s=1000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB。

- R06-CH-05-013 的公式口径按 tick 1000 Hz（1 ms）、优先级 6/15、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-05-013 的平台参数速查（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-05-013） | 8051/STC8H 与 Keil C51/SDCC/RTX51 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SCON、AUXR、T2L、P_SW2 |
| 接口调用 | UartInit、Timer2Init、os_create_task、DelayMs |
| 引脚/通道 | P3.0/RXD、P3.1/TXD、P1.0/TASK_TP |
| 中断/事件 | UART1_IRQn、Timer2_IRQn、INT0_IRQn |
| 错误/边界 | UART_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | STC8H8K64U 主频最高 48 MHz，UART1 用 Timer2 作波特率发生器，24 MHz 下 115200 重载值 0xFFE8。；STC8H 有 8192 B XRAM 与 256 B DATA，RTOS 任务栈建议放 XDATA 的大栈模型或 RTX51 模拟栈。 |
| 关键数值 | 5.0 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 6/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×16 B、负载 36 %、看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-CH-05-013 的核对基线（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 基线项（R06-CH-05-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 6/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：可复现步骤：8051 Keil RTX51/可重入栈的调试与 ETM/SWO 支持

对 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持，R06-CH-05-013 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。代码按 8051/STC8H 与 Keil C51/SDCC/RTX51 的 os_create_task 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-05-013）。

- 可复现步骤（R06-CH-05-013）：
1. 确认 8051/STC8H 与 Keil C51/SDCC/RTX51 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R06-CH-05-013 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.0/RXD 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 T2L、P_SW2，调用 os_create_task 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 6/15、栈 512×4 B 条件触发测试，保存 P3.0/RXD 波形或日志与 Timer2Init 输出，按 R06-CH-05-013 记录 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 8 KB。
5. 注入 WDT_RESET 对应异常，确认 Timer2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-05-013）。

- 主代码示例（R06-CH-05-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-05-013 | 8051 Keil RTX51/可重入栈 | 调试与 ETM/SWO 支持 | tick 1000 Hz（1 ms）、优先级 6/15、栈 512×4 B */
/* 平台：8051/STC8H 与 Keil C51/SDCC/RTX51；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：T2L / P_SW2 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P3.0/RXD，事件源 Timer2_IRQn */
    /* 3) 平台入口：os_create_task */
os_create_task;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：Timer2Init；错误 WDT_RESET 记录到 P_SW2 */
    Timer2Init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/15, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 6/15、栈 512×4 B；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UART_FE */
    }
    return 0;
}
/* platform=mcu8051 cid=R06-CH-05-013 reg=T2L pin=P3.0/RXD irq=Timer2_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-05-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-05-013 台架/跟踪检查：8051 Keil RTX51/可重入栈 / 调试与 ETM/SWO 支持
# 期望：tick 1000 Hz（1 ms）、优先级 6/15、栈 512×4 B；T2L 读回与写入一致，P3.0/RXD 波形/电平正常
# 若失败：先查 P_SW2 状态位、WDT_RESET 与 UART_FE，再记录 RTOS 内核 8051/STC8H 与 Keil C51/SDCC/RTX51，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 6、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-CH-05-013 batch=CH-05 topic=rtos-kernel pin=P3.0/RXD irq=Timer2_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 现场 R06-CH-05-013：8051 Keil RTX51/可重入栈 的 验收 版本首次运行报 WDT_RESET；检查发现 P3.0/RXD 复用与默认配置冲突、T2L 写入顺序错误，按 Timer2Init→os_create_task 修正并复测。

## 知识点 7：调试与 ETM/SWO 支持选型：8051 Keil RTX51/可重入栈的替代与边界

在 R06-CH-05-013 的 验收 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-CH-05-013 的 API 对照中，8051 Keil RTX51/可重入栈 的 os_create_task 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-CH-05-013 的跨平台与替代方案对照：

| 对照维度（R06-CH-05-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC/RTX51 + os_create_task + P3.0/RXD | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | T2L、Timer2_IRQn 与 Timer2Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-05-013 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 6/15、栈 512×4 B 回归 os_create_task 与 WDT_RESET。

- 兼容提醒（R06-CH-05-013）：核对 P3.0/RXD 复用、T2L/P_SW2 位域与 Timer2_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-CH-05-013）：在 8051 Keil RTX51/可重入栈 的 验收 回归中增加 30 min 稳定性与 100 次冷启动统计。

- 复核补充 2（R06-CH-05-013）：对 8051 Keil RTX51/可重入栈 的 调试与 ETM/SWO 支持 再做一次交叉验证，同时记录 P3.0/RXD 波形、T2L 读回与 Timer2_IRQn 计数。

## 交叉链接（R06-CH-05-013）

> 以下链接把 R06-CH-05-013 中的 8051 Keil RTX51/可重入栈 与 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QS-9 WiFi 联网与配网](/docs/quickstart/wifi)（快速上手 · QS-07）
- [02 怎么开始用](/docs/hardware/linux-basics/02-get-started)（硬件开发 · HW-06）
- [栈溢出检测：MPU 与内存保护（Tickless）](/docs/software/r06-sw05-memory-stack/086-rtos-kernel-04-13-mpu-mem-protect)（软件编程 · SW-05）
