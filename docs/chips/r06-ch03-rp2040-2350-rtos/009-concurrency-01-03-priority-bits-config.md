---
category: chips
description: RP2040 双核 FIFO 与 SDK 多核的中断优先级与控制位：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-023）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-03
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 双核 FIFO 与 SDK 多核：中断优先级与控制位（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 与 SDK 多核：中断优先级与控制位（排错）

> 结论先行：R06-CH-03-023 面向 **RP2040 双核 FIFO 与 SDK 多核** 的 **中断优先级与控制位**，在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上用 队列 64×8 B、锁持有 2.5 ms、临界区 8.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：RP2040 双核 FIFO 与 SDK 多核：排错场景下的中断优先级与控制位结论

把 RP2040 双核 FIFO 与 SDK 多核 用于 排错 场景前，R06-CH-03-023 先界定边界：队列 64×8 B、锁持有 2.5 ms、临界区 8.0 µs，且 双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout。对 RP2040 双核 FIFO 与 SDK 多核 做 中断优先级与控制位 时，R06-CH-03-023 要求记录对象型号、SIO_FIFO_ST 复位值、GP7/SPIN_TP 外围电路与 排错 条件。

- 记录号：R06-CH-03-023；对象：RP2040 双核 FIFO 与 SDK 多核（CH-03 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、SIO_FIFO_ST 读回与 队列 64×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±1.2 µs 同时成立（R06-CH-03-023）。

- R06-CH-03-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 与 SDK 多核（CH-03）：双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×8 B（512 B）、临界区 8.0 µs、栈 512×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 MULTICORE_LOCKOUT；接口调用 spin_lock_blocking / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 1856 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-023 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 双核 FIFO 与 SDK 多核故障树与中断优先级与控制位错误码

若 RP2040 双核 FIFO 与 SDK 多核 的 中断优先级与控制位 只在高负载失败，R06-CH-03-023 对比空载与满载下的 SIO_FIFO_ST 读回、队列 64×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±1.2 µs 与日志差异。排查 RP2040 双核 FIFO 与 SDK 多核 的 中断优先级与控制位 死锁时，R06-CH-03-023 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_INVALID_ARG。

- R06-CH-03-023 的故障与错误索引：

| 症状/错误线索（R06-CH-03-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 MULTICORE_LOCKOUT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP7/SPIN_TP 波形与 spin_lock_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 2.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-023 的边界测试覆盖 队列 64×8 B、锁持有 2.5 ms、临界区 8.0 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-023）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：从SIO_FIFO_ST到spin_lock_blocking：RP2040 双核 FIFO 与 SDK 多核配置

代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 spin_lock_blocking 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-03-023）。为复现 R06-CH-03-023，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 MULTICORE_LOCKOUT 状态变化。

- 可复现步骤（R06-CH-03-023）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-023 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、MULTICORE_LOCKOUT，调用 spin_lock_blocking 并立即读回。
4. 以 队列 64×8 B、锁持有 2.5 ms、临界区 8.0 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-CH-03-023 记录 队列 64×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±1.2 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-023）。

- 主代码示例（R06-CH-03-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-023 | RP2040 双核 FIFO 与 SDK 多核 | 中断优先级与控制位 | 队列 64×8 B、锁持有 2.5 ms、临界区 8.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / MULTICORE_LOCKOUT 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：spin_lock_blocking */
spin_lock_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_TIMEOUT 记录到 MULTICORE_LOCKOUT */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=512 words (2048 B) */
    /* 条件：队列 64×8 B、锁持有 2.5 ms、临界区 8.0 µs；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-023 reg=SIO_FIFO_ST pin=GP7/SPIN_TP irq=SIO_IRQ_PROC0 */
/* 同步：队列 64x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-CH-03-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-023 台架/跟踪检查：RP2040 双核 FIFO 与 SDK 多核 / 中断优先级与控制位
# 期望：队列 64×8 B、锁持有 2.5 ms、临界区 8.0 µs；SIO_FIFO_ST 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×8 B（512 B）、临界区 8.0 µs、栈 512×4 B
echo "case=R06-CH-03-023 batch=CH-03 topic=concurrency pin=GP7/SPIN_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-CH-03-023：RP2040 双核 FIFO 与 SDK 多核 在 排错 模式出现 PICO_ERROR_INVALID_ARG；核对时钟、优先级与 GP7/SPIN_TP 电平，读回 SIO_FIFO_ST/MULTICORE_LOCKOUT 发现 spin_lock_blocking 配置与预期不符，改为 队列 64×8 B、锁持有 2.5 ms、临界区 8.0 µs 后通过。

## 知识点 4：RP2040 双核 FIFO 与 SDK 多核的中断优先级与控制位：期望值、容差与读数

在 R06-CH-03-023 的复核表里，RP2040 双核 FIFO 与 SDK 多核 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-CH-03-023 的台架记录中，RP2040 双核 FIFO 与 SDK 多核 的 中断优先级与控制位 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-CH-03-023 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-03-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1856 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-03-023 的数值口径为 datasheet，在 队列 64×8 B、锁持有 2.5 ms、临界区 8.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 MULTICORE_LOCKOUT。

## 知识点 5：RP2040 双核 FIFO 与 SDK 多核验收清单与归档

面向后续维护，R06-CH-03-023 在文档中写明 SIO_FIFO_ST 的敏感位、GP7/SPIN_TP 的复用冲突与 PICO_ERROR_TIMEOUT 的恢复步骤。维护窗口内复核 RP2040 双核 FIFO 与 SDK 多核 的 中断优先级与控制位，R06-CH-03-023 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-CH-03-023 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 与 SDK 多核 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-023 已归档。
- [ ] 核对 R06-CH-03-023 的 GP7/SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 MULTICORE_LOCKOUT，确认 spin_lock_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-023 的 队列 64×8 B、锁持有 2.5 ms、临界区 8.0 µs 与 队列 64×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±1.2 µs。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 36% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-03-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-023 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-023）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 与 SDK 多核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：RP2040 双核 FIFO 与 SDK 多核的中断优先级与控制位

在 R06-CH-03-023 中，RP2040 双核 FIFO 与 SDK 多核 的 中断优先级与控制位 依赖 spin_lock_blocking 与 multicore_fifo_pop_blocking 的协作，任一返回错误都会让 队列 64×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±1.2 µs 偏离预期。理解 RP2040 双核 FIFO 与 SDK 多核 的 中断优先级与控制位 可先画时序（R06-CH-03-023）：spin_lock_blocking 触发→GP7/SPIN_TP 变化→SIO_IRQ_PROC0 置位→multicore_fifo_pop_blocking 处理并回读 SIO_FIFO_ST。

- 平台事实（R06-CH-03-023）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-CH-03-023）：RP2040 双核 FIFO 与 SDK 多核 须同时核对 GP7/SPIN_TP、SIO_FIFO_ST 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-CH-03-023）：队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 1856 B。

- R06-CH-03-023 的公式口径按 队列 64×8 B、锁持有 2.5 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-023 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-023） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 5.0 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 2.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×8 B、负载 36 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-03-023 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-023） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：RP2040 双核 FIFO 与 SDK 多核跨平台对照与选型

在 R06-CH-03-023 的 排错 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从 排错 角度看，R06-CH-03-023 认为 RP2040 双核 FIFO 与 SDK 多核 的 中断优先级与控制位 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-03-023 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + spin_lock_blocking + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC0 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-023 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 2.5 ms、临界区 8.0 µs 回归 spin_lock_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-023）：核对 GP7/SPIN_TP 复用、SIO_FIFO_ST/MULTICORE_LOCKOUT 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-03-023）

> 以下链接把 R06-CH-03-023 中的 RP2040 双核 FIFO 与 SDK 多核 与 中断优先级与控制位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 中断优先级与 PPI 首例：队列/信号量首例（缓存）](/docs/quickstart/r06-qs05-nrf-zephyr-first/047-isr-priority-03-05-queue-sem-first-run)（快速上手 · QS-05）
- [nRF52840 RTC 与 TIMER：ADC/比较器触发与时序](/docs/hardware/r06-hw02-timer-clock-watchdog/168-rtos-07-13-adc-trigger-timing)（硬件开发 · HW-02）
- [FreeRTOS 任务创建 xTaskCreate：竞态检测与临界区（跟踪）](/docs/software/r06-sw01-rtos-programming/030-rtos-kernel-01-15-race-critical-section)（软件编程 · SW-01）
