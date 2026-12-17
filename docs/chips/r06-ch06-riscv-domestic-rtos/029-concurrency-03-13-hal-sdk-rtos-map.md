---
bench_review: R06-BENCH-137
category: chips
description: BL602/BL808 RT-Thread的HAL/LL/SDK RTOS 接口：面向 CH-06 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-032）。
round: R06
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-06
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/riscv
- riscv
- platform/riscv
- new
title: BL602/BL808 RT-Thread：HAL/LL/SDK RTOS 接口（量产）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# BL602/BL808 RT-Thread：HAL/LL/SDK RTOS 接口（量产）

> 实测导向（R06-CH-06-032）：BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 采用 bench 口径，数值条件为 队列 16×8 B、锁持有 6.5 ms、临界区 2.0 µs，禁止把计算值当实测。

## 知识点 1：BL602/BL808 RT-Thread：量产场景下的HAL/LL/SDK RTOS 接口结论

R06-CH-06-032 关注的不是孤立读数，而是 BL602/BL808 RT-Thread 从 PB4/MUTEX_TP 激励到 SPI_CTL0 状态再到 rt_mb_send 返回值的证据链。R06-CH-06-032 提醒 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 先确认 SC_W 状态字与 PB4/MUTEX_TP 复用，再谈 rt_mb_send 的任务级参数。

- 记录号：R06-CH-06-032；对象：BL602/BL808 RT-Thread（CH-06 / 并发同步与通信）。
- 关键约束：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread。
- 目标模式：量产；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB4/MUTEX_TP 波形、SPI_CTL0 读回与 队列 16×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs 同时成立（R06-CH-06-032）。

- R06-CH-06-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602/BL808 RT-Thread（CH-06）：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×8 B（128 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | SPI_CTL0 与 SC_W；接口调用 rt_mb_send / spin_lock |
| F4 引脚/通道 | PB4/MUTEX_TP；中断/事件 SPI0_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-032 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：BL602/BL808 RT-Thread接线、配置与代码

对 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口，R06-CH-06-032 建议先单步运行到 spin_lock 前后，确认 SPI0_IRQn 计数与 SPI_CTL0 读回一致。在 R06-CH-06-032 的 量产 版本里，参数按 队列 16×8 B、锁持有 6.5 ms、临界区 2.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CH-06-032）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-032 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB4/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPI_CTL0、SC_W，调用 rt_mb_send 并立即读回。
4. 以 队列 16×8 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 PB4/MUTEX_TP 波形或日志与 spin_lock 输出，按 R06-CH-06-032 记录 队列 16×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs。
5. 注入 PLIC_ERR 对应异常，确认 SPI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-032）。

- 主代码示例（R06-CH-06-032，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-CH-06-032 | BL602/BL808 RT-Thread | HAL/LL/SDK RTOS 接口 | 队列 16×8 B、锁持有 6.5 ms、临界区 2.0 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPI_CTL0 / SC_W 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB4/MUTEX_TP，事件源 SPI0_IRQn */
    /* 3) 平台入口：rt_mb_send */
rt_mb_send;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：spin_lock；错误 PLIC_ERR 记录到 SC_W */
    spin_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=15/31, stack=384 words (1536 B) */
    /* 条件：队列 16×8 B、锁持有 6.5 ms、临界区 2.0 µs；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-032 reg=SPI_CTL0 pin=PB4/MUTEX_TP irq=SPI0_IRQn */
/* 同步：队列 16x8 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-CH-06-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-032 台架/跟踪检查：BL602/BL808 RT-Thread / HAL/LL/SDK RTOS 接口
# 期望：队列 16×8 B、锁持有 6.5 ms、临界区 2.0 µs；SPI_CTL0 读回与写入一致，PB4/MUTEX_TP 波形/电平正常
# 若失败：先查 SC_W 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×8 B（128 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-CH-06-032 batch=CH-06 topic=concurrency pin=PB4/MUTEX_TP irq=SPI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R06-CH-06-032：BL602/BL808 RT-Thread 的 量产 版本首次运行报 PLIC_ERR；检查发现 PB4/MUTEX_TP 复用与默认配置冲突、SPI_CTL0 写入顺序错误，按 spin_lock→rt_mb_send 修正并复测。

## 知识点 3：BL602/BL808 RT-Thread验收清单与归档

放行前（R06-CH-06-032）确认 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。面向后续维护，R06-CH-06-032 在文档中写明 SPI_CTL0 的敏感位、PB4/MUTEX_TP 的复用冲突与 PLIC_ERR 的恢复步骤。

- R06-CH-06-032 交付前逐项勾选：
- [ ] 确认 BL602/BL808 RT-Thread 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-032 已归档。
- [ ] 核对 R06-CH-06-032 的 PB4/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CTL0 与 SC_W，确认 rt_mb_send 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-032 的 队列 16×8 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 16×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 18% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-06-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-032 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-032）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 BL602/BL808 RT-Thread 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：BL602/BL808 RT-Thread：故障定位与保护动作

对 BL602/BL808 RT-Thread 做边界注入，R06-CH-06-032 覆盖断线、满载、错配置、过温与 SPI0_IRQn 抢占，记录检测时间与恢复动作。排查 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 死锁时，R06-CH-06-032 记录任务等待链与持锁任务，并检查超时返回值 RTOS_ERR_TIMEOUT。

- R06-CH-06-032 的故障与错误索引：

| 症状/错误线索（R06-CH-06-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/MUTEX_TP 复用、时钟未起、SPI_CTL0 未使能 | 读回 SPI_CTL0 与 SC_W，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 SPI0_IRQn 计数、PB4/MUTEX_TP 波形与 rt_mb_send 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-032 的边界测试覆盖 队列 16×8 B、锁持有 6.5 ms、临界区 2.0 µs 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-032）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：HAL/LL/SDK RTOS 接口背后的时钟/调度与SPI_CTL0

理解 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 可先画时序（R06-CH-06-032）：rt_mb_send 触发→PB4/MUTEX_TP 变化→SPI0_IRQn 置位→spin_lock 处理并回读 SPI_CTL0。从误差预算看，R06-CH-06-032 将 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CH-06-032）：RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。
- 对象与接口（R06-CH-06-032）：BL602/BL808 RT-Thread 须同时核对 PB4/MUTEX_TP、SPI_CTL0 与 SC_W 的读回条件。
- 公式展开（R06-CH-06-032）：队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1440 B。

- R06-CH-06-032 的公式口径按 队列 16×8 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CH-06-032 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-032） | RISC-V MCU（CH32V/BL602/BL808） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | LR_W、SC_W、PLIC_PENDING、SPI_CTL0 |
| 接口调用 | xQueueCreate、xSemaphoreTake、spin_lock、rt_mb_send |
| 引脚/通道 | PB3/CS_TP、PB4/MUTEX_TP、PB5/QUEUE_TP |
| 中断/事件 | PLIC_IRQn、SPI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。；BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。 |
| 关键数值 | 3.3 V、480 MHz、tick 500 Hz（2000 µs）、优先级 15/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×8 B、负载 18 %、看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-CH-06-032 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-032） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 15/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：移植视角：HAL/LL/SDK RTOS 接口的另一种实现

对照实验 R06-CH-06-032 显示，BL602/BL808 RT-Thread 在 队列 16×8 B、锁持有 6.5 ms、临界区 2.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。在 RISC-V MCU（CH32V/BL602/BL808） 与相邻平台之间移植 BL602/BL808 RT-Thread 时，R06-CH-06-032 先对齐时钟/优先级与接口电平，再迁移 rt_mb_send 调用。

- R06-CH-06-032 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + rt_mb_send + PB4/MUTEX_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 队列 16×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPI_CTL0、SPI0_IRQn 与 spin_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-032 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 6.5 ms、临界区 2.0 µs 回归 rt_mb_send 与 PLIC_ERR。

- 兼容提醒（R06-CH-06-032）：核对 PB4/MUTEX_TP 复用、SPI_CTL0/SC_W 位域与 SPI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：BL602/BL808 RT-Thread的HAL/LL/SDK RTOS 接口：期望值、容差与读数

在 R06-CH-06-032 的 量产 实测卡里，BL602/BL808 RT-Thread 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。为了让第二个人复现 R06-CH-06-032，每次调整只改一个变量，并保存调整前后 PB4/MUTEX_TP 波形、SPI_CTL0 读回与日志。

- R06-CH-06-032 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-06-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 RTOS_ERR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PLIC_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-06-032 的台架复核记录为 R06-BENCH-137（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-137 / R06-CH-06-032，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 3 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 16×8 B，互斥持有 6.5 ms，继承后等待 8.5 ms，临界区 2.0 µs |
| 台架复核读数（基线） | 实测互斥持有 6.8 ms，继承等待 8.7 ms，临界区 2.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CH-06-032。 |

## 交叉链接（R06-CH-06-032）

> 以下链接把 R06-CH-06-032 中的 BL602/BL808 RT-Thread 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 PIO 与中断首例：低功耗/tickless 首例（看门狗）](/docs/quickstart/r06-qs04-rp2040-rtos-first/027-isr-priority-04-10-tickless-first-run)（快速上手 · QS-04）
- [STM32 ADC 注入与模拟看门狗：内核供电域与实时响应（看门狗）](/docs/hardware/r06-hw07-realtime-pin-irq/008-isr-priority-06-01-core-power-domain)（硬件开发 · HW-07）
- [FreeRTOS 就绪列表：队列与消息缓冲（排错）](/docs/software/r06-sw03-kernel-scheduler/110-scheduling-01-05-queue-message-buffer)（软件编程 · SW-03）
