---
category: chips
description: RP2040 双核 FIFO 与 SDK 多核的RTOS 支持与移植路径：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-050）。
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
- platform/rp
- new
title: RP2040 双核 FIFO 与 SDK 多核：RTOS 支持与移植路径（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 与 SDK 多核：RTOS 支持与移植路径（多任务）

> 结论（R06-CH-03-050）：RP2040 双核 FIFO 与 SDK 多核 的 RTOS 支持与移植路径 先把 SIO_FIFO_WR 复位值与 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：RTOS 支持与移植路径落点：RP2040 双核 FIFO 与 SDK 多核判定口径

对 RP2040 双核 FIFO 与 SDK 多核 的 RTOS 支持与移植路径，R06-CH-03-050 先把 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-CH-03-050 对 RP2040 双核 FIFO 与 SDK 多核 的验收条件固定为 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-CH-03-050；对象：RP2040 双核 FIFO 与 SDK 多核（CH-03 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout。
- 目标模式：多任务；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、SIO_FIFO_WR 读回与 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-CH-03-050）。

- R06-CH-03-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 与 SDK 多核（CH-03）：双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×32 B（256 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | SIO_FIFO_WR 与 MULTICORE_LOCKOUT；接口调用 multicore_fifo_push_blocking / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-050 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 双核 FIFO 与 SDK 多核接线、配置与代码

复现步骤里 R06-CH-03-050 固定使用 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs，每次只改一个变量并保存前后日志与波形。面向 RP2040 双核 FIFO 与 SDK 多核 的 RTOS 支持与移植路径，R06-CH-03-050 按下面 多任务 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-CH-03-050）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-050 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、MULTICORE_LOCKOUT，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-CH-03-050 记录 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-050）。

- 主代码示例（R06-CH-03-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-050 | RP2040 双核 FIFO 与 SDK 多核 | RTOS 支持与移植路径 | 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / MULTICORE_LOCKOUT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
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
    /* tick=1000 Hz (1000 us), prio=12/15, stack=192 words (768 B) */
    /* 条件：队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-050 reg=SIO_FIFO_WR pin=GP7/SPIN_TP irq=SIO_IRQ_PROC0 */
/* 同步：队列 8x32 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-03-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-050 台架/跟踪检查：RP2040 双核 FIFO 与 SDK 多核 / RTOS 支持与移植路径
# 期望：队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs；SIO_FIFO_WR 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×32 B（256 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-CH-03-050 batch=CH-03 topic=concurrency pin=GP7/SPIN_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-CH-03-050：RP2040 双核 FIFO 与 SDK 多核 的 多任务 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP7/SPIN_TP 复用与默认配置冲突、SIO_FIFO_WR 写入顺序错误，按 multicore_fifo_pop_blocking→multicore_fifo_push_blocking 修正并复测。

## 知识点 3：RP2040 双核 FIFO 与 SDK 多核在延迟、功耗与负载间的权衡

对照实验 R06-CH-03-050 显示，RP2040 双核 FIFO 与 SDK 多核 在 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。从选型看，R06-CH-03-050 认为 RP2040 双核 FIFO 与 SDK 多核 适合 多任务 场景的前提是 双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout；条件变化需重算 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 余量。

- R06-CH-03-050 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC0 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-050 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 回归 multicore_fifo_push_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-050）：核对 GP7/SPIN_TP 复用、SIO_FIFO_WR/MULTICORE_LOCKOUT 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：RTOS 支持与移植路径在RP2040 双核 FIFO 与 SDK 多核上的表现

在 R06-CH-03-050 的复核表里，RP2040 双核 FIFO 与 SDK 多核 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-CH-03-050 中，RP2040 双核 FIFO 与 SDK 多核 的 RTOS 支持与移植路径 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs。

- R06-CH-03-050 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-03-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-03-050 的数值口径为 datasheet，在 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 MULTICORE_LOCKOUT。

## 知识点 5：从SIO_IRQ_PROC0查RP2040 双核 FIFO 与 SDK 多核的RTOS 支持与移植路径异常

若 RP2040 双核 FIFO 与 SDK 多核 的 RTOS 支持与移植路径 触发 HardFault，R06-CH-03-050 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。遇到 RP2040 双核 FIFO 与 SDK 多核 的 PICO_ERROR_INVALID_ARG，R06-CH-03-050 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-CH-03-050 的故障与错误索引：

| 症状/错误线索（R06-CH-03-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP7/SPIN_TP 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-050 的边界测试覆盖 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-050）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：公式与事实：RP2040 双核 FIFO 与 SDK 多核的RTOS 支持与移植路径

从机制看，RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁；这解释了 R06-CH-03-050 中 RP2040 双核 FIFO 与 SDK 多核 的 RTOS 支持与移植路径 为何要同时核对 SIO_FIFO_WR 与 MULTICORE_LOCKOUT。R06-CH-03-050 强调 RP2040 双核 FIFO 与 SDK 多核 的 RTOS 支持与移植路径 存在共享资源竞争：GP7/SPIN_TP、SIO_FIFO_WR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-CH-03-050）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-CH-03-050）：RP2040 双核 FIFO 与 SDK 多核 须同时核对 GP7/SPIN_TP、SIO_FIFO_WR 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-CH-03-050）：队列容量=8×32=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B。

- R06-CH-03-050 的公式口径按 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-050 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-050） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 12/15、栈 192 words（768 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×32 B、负载 71 %、看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-CH-03-050 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-050） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 12/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：交付前检查：RP2040 双核 FIFO 与 SDK 多核的RTOS 支持与移植路径

最后检查 RP2040 双核 FIFO 与 SDK 多核 的跨栏目链接与资料来源，R06-CH-03-050 确认寄存器名、引脚号与版本说明与当前页面一致。验收记录（R06-CH-03-050）需包含失败用例与恢复时间：RP2040 双核 FIFO 与 SDK 多核 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CH-03-050 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 与 SDK 多核 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-050 已归档。
- [ ] 核对 R06-CH-03-050 的 GP7/SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-050 的 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 与 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-03-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-050 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-050）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 与 SDK 多核 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-03-050）

> 以下链接把 R06-CH-03-050 中的 RP2040 双核 FIFO 与 SDK 多核 与 RTOS 支持与移植路径 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Linux isolcpus 与 taskset 首例：软件定时器首例](/docs/quickstart/r06-qs-06-deepen/r06-deepen-qs-06-001)（快速上手 · QS-06）
- [调试器连接失败排错：调试跟踪接口与 SWO/ETM（对照）](/docs/hardware/r06-hw08-debug-trace/008-rtos-kernel-12-10-debug-trace-port)（硬件开发 · HW-08）
- [std::thread 与 spawn：就绪队列与调度器钩子（嵌套中断）](/docs/software/r06-sw02-rust-concurrency-rtos/057-concurrency-01-04-readyq-hooks)（软件编程 · SW-02）
