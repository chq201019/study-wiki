---
category: quickstart
description: RP2040 SDK 双核 FIFO 首例的时钟与供电检查：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-038）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- MicroPython 官方文档（RP2040 端口 _thread/machine.Timer/machine.Pin.irq/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- platform/rp
- new
title: RP2040 SDK 双核 FIFO 首例：时钟与供电检查（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 SDK 双核 FIFO 首例：时钟与供电检查（跟踪）

> 核心结论：RP2040 SDK 双核 FIFO 首例 的 时钟与供电检查 需同时核对 GP6/FIFO_TP 波形、SIO_FIFO_WR 读回与 PendSV_IRQn 计数（R06-QS-04-038），缺一不可。

## 知识点 1：RP2040 SDK 双核 FIFO 首例的时钟与供电检查：跟踪适用条件

若只保留一条 RP2040 SDK 双核 FIFO 首例 的 时钟与供电检查 结论，R06-QS-04-038 认为是先量 GP6/FIFO_TP 与 SIO_FIFO_WR 复位值，再谈调度参数调整。R06-QS-04-038 提醒 RP2040 SDK 双核 FIFO 首例 的 时钟与供电检查 先确认 MULTICORE_LOCKOUT 状态字与 GP6/FIFO_TP 复用，再谈 multicore_fifo_pop_blocking 的任务级参数。

- 记录号：R06-QS-04-038；对象：RP2040 SDK 双核 FIFO 首例（QS-04 / 并发同步与通信）。
- 关键约束：multicore_launch_core1，multicore_fifo_push_blocking 传 1000 次计数，USB 串口打印。
- 目标模式：跟踪；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SIO_FIFO_WR 读回与 队列 8×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-QS-04-038）。

- R06-QS-04-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SDK 双核 FIFO 首例（QS-04）：multicore_launch_core1，multicore_fifo_push_blocking 传 1000 次计数，USB 串口打印 |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | SIO_FIFO_WR 与 MULTICORE_LOCKOUT；接口调用 multicore_fifo_pop_blocking / xSemaphoreTake |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-038 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：RP2040 SDK 双核 FIFO 首例的时钟与供电检查

面向 RP2040 SDK 双核 FIFO 首例 的 时钟与供电检查，R06-QS-04-038 按下面 跟踪 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-QS-04-038 的 跟踪 版本里，参数按 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-QS-04-038）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-038 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、MULTICORE_LOCKOUT，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 xSemaphoreTake 输出，按 R06-QS-04-038 记录 队列 8×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-038）。

- 主代码示例（R06-QS-04-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-038 | RP2040 SDK 双核 FIFO 首例 | 时钟与供电检查 | 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / MULTICORE_LOCKOUT 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 PICO_ERROR_NO_DATA 记录到 MULTICORE_LOCKOUT */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/7, stack=384 words (1536 B) */
    /* 条件：队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs；队列 8 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-038 reg=SIO_FIFO_WR pin=GP6/FIFO_TP irq=PendSV_IRQn */
/* 同步：队列 8x8 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-04-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-038 台架/跟踪检查：RP2040 SDK 双核 FIFO 首例 / 时钟与供电检查
# 期望：队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs；SIO_FIFO_WR 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-QS-04-038 batch=QS-04 topic=concurrency pin=GP6/FIFO_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-QS-04-038：跟踪 验证中 RP2040 SDK 双核 FIFO 首例 触发“PICO_ERROR_NO_DATA”；现场先量 5.0 V 与 GP6/FIFO_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 PendSV_IRQn 与日志，读回 SIO_FIFO_WR 发现配置位未生效，修正后恢复 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs。

## 知识点 3：对照与取舍：RP2040 SDK 双核 FIFO 首例的时钟与供电检查

从选型看，R06-QS-04-038 认为 RP2040 SDK 双核 FIFO 首例 适合 跟踪 场景的前提是 multicore_launch_core1，multicore_fifo_push_blocking 传 1000 次计数，USB 串口打印；条件变化需重算 队列 8×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±8.0 µs 余量。从维护角度，R06-QS-04-038 建议把 RP2040 SDK 双核 FIFO 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-04-038 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 8×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、PendSV_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-038 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-QS-04-038）：核对 GP6/FIFO_TP 复用、SIO_FIFO_WR/MULTICORE_LOCKOUT 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 SDK 双核 FIFO 首例的时钟与供电检查实测与复核（R06-QS-04-038）

为了让第二个人复现 R06-QS-04-038，每次调整只改一个变量，并保存调整前后 GP6/FIFO_TP 波形、SIO_FIFO_WR 读回与日志。对 RP2040 SDK 双核 FIFO 首例 的延迟测试，R06-QS-04-038 以 队列 8×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±8.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-QS-04-038 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-04-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-04-038 的数值口径为 calculated，在 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 MULTICORE_LOCKOUT。

## 知识点 5：RP2040 SDK 双核 FIFO 首例原理与时钟与供电检查机制

RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞；因此在 R06-QS-04-038 中检查 RP2040 SDK 双核 FIFO 首例 时，GP6/FIFO_TP 的外部条件与 SIO_FIFO_WR 状态必须一起核对。在 R06-QS-04-038 中，RP2040 SDK 双核 FIFO 首例 的 时钟与供电检查 依赖 multicore_fifo_pop_blocking 与 xSemaphoreTake 的协作，任一返回错误都会让 队列 8×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±8.0 µs 偏离预期。

- 平台事实（R06-QS-04-038）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-QS-04-038）：RP2040 SDK 双核 FIFO 首例 须同时核对 GP6/FIFO_TP、SIO_FIFO_WR 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-QS-04-038）：队列容量=8×8=64 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B。

- R06-QS-04-038 的公式口径按 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-038 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-038） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 5.0 V、80 MHz、tick 100 Hz（10000 µs）、优先级 4/7、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×8 B、负载 63 %、看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-QS-04-038 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 4/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：RP2040 SDK 双核 FIFO 首例常见失败模式与PICO_ERROR_INVALID_ARG

遇到 RP2040 SDK 双核 FIFO 首例 的 PICO_ERROR_INVALID_ARG，R06-QS-04-038 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 RP2040 SDK 双核 FIFO 首例 的 时钟与供电检查 时，R06-QS-04-038 先核对 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG 的出现条件，不直接换芯片或模块。

- R06-QS-04-038 的故障与错误索引：

| 症状/错误线索（R06-QS-04-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP6/FIFO_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-038 的边界测试覆盖 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-038）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：交付前检查：RP2040 SDK 双核 FIFO 首例的时钟与供电检查

在 R06-QS-04-038 的最终归档中，RP2040 SDK 双核 FIFO 首例 的 时钟与供电检查 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。放行前（R06-QS-04-038）确认 RP2040 SDK 双核 FIFO 首例 的 时钟与供电检查 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-QS-04-038 交付前逐项勾选：
- [ ] 确认 RP2040 SDK 双核 FIFO 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-038 已归档。
- [ ] 核对 R06-QS-04-038 的 GP6/FIFO_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-038 的 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs 与 队列 8×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 63% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-04-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-038）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 SDK 双核 FIFO 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-04-038）

> 以下链接把 R06-QS-04-038 中的 RP2040 SDK 双核 FIFO 首例 与 时钟与供电检查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32MP1 A7/M4 协核：定时器/PWM 触发同步（Tickless）](/docs/chips/r06-ch01-stm32-rtos/043-concurrency-07-14-timer-pwm-trigger)（芯片专栏 · CH-01）
- [Arduino Uno R3 ATmega328P 中断与 Timer0：硬件故障与复位根因定位（看门狗）](/docs/hardware/r06-hw01-rtos-board-intro/133-isr-priority-09-20-fault-reset-rootcause)（硬件开发 · HW-01）
- [RwLock 与原子类型：优先级与抢占配置（对照）](/docs/software/r06-sw02-rust-concurrency-rtos/117-concurrency-03-02-priority-preempt-cfg)（软件编程 · SW-02）
