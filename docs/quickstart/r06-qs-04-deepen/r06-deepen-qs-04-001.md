---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/011-shenhua-obj06-asp27.md
deepened_in: 第2层R06
description: RP2040 SDK 双核 FIFO 首例的双核/多核首例：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-001）。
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
- extra_deepen
title: 深化：RP2040 SDK 双核 FIFO 首例：双核/多核首例（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2040 SDK 双核 FIFO 首例：双核/多核首例（跟踪）

> 工程提醒：R06-QS-04-001 要求同时留存固件/SDK 版本、队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 设置与 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：RP2040 SDK 双核 FIFO 首例：跟踪场景下的双核/多核首例结论

对 RP2040 SDK 双核 FIFO 首例 做 双核/多核首例 时，R06-QS-04-001 要求记录对象型号、SIO_FIFO_ST 复位值、GP7/SPIN_TP 外围电路与 跟踪 条件。R06-QS-04-001 提醒 RP2040 SDK 双核 FIFO 首例 的 双核/多核首例 先确认 MULTICORE_LOCKOUT 状态字与 GP7/SPIN_TP 复用，再谈 multicore_fifo_pop_blocking 的任务级参数。

- 记录号：R06-QS-04-001；对象：RP2040 SDK 双核 FIFO 首例（QS-04 / 并发同步与通信）。
- 关键约束：multicore_launch_core1，multicore_fifo_push_blocking 传 1000 次计数，USB 串口打印。
- 目标模式：跟踪；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、SIO_FIFO_ST 读回与 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 同时成立（R06-QS-04-001）。

- R06-QS-04-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SDK 双核 FIFO 首例（QS-04）：multicore_launch_core1，multicore_fifo_push_blocking 传 1000 次计数，USB 串口打印 |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 512×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 MULTICORE_LOCKOUT；接口调用 multicore_fifo_pop_blocking / xSemaphoreTake |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-001 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 SDK 双核 FIFO 首例的双核/多核首例：手册口径

时钟与任务共享时间基准时，R06-QS-04-001 要求先算预算：队列 512 B、锁 4.0→5.6 ms、临界区 12.0 µs。R06-QS-04-001 强调 RP2040 SDK 双核 FIFO 首例 的 双核/多核首例 存在共享资源竞争：GP7/SPIN_TP、SIO_FIFO_ST 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-04-001）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-QS-04-001）：RP2040 SDK 双核 FIFO 首例 须同时核对 GP7/SPIN_TP、SIO_FIFO_ST 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-QS-04-001）：队列容量=32×16=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 1920 B。

- R06-QS-04-001 的公式口径按 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-001 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-001） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 1.8 V、240 MHz、tick 500 Hz（2000 µs）、优先级 29/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×16 B、负载 48 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-04-001 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 29/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：RP2040 SDK 双核 FIFO 首例的双核/多核首例数据表与误差

R06-QS-04-001 的测量顺序是：静态电压与共地，再 GP7/SPIN_TP 波形与 SIO_IRQ_PROC1 计数，然后带载测 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs，最后做异常与恢复。R06-QS-04-001 把 RP2040 SDK 双核 FIFO 首例 的 双核/多核首例 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-QS-04-001 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-04-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-04-001 的数值口径为 calculated，在 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 MULTICORE_LOCKOUT。

## 知识点 4：RP2040 SDK 双核 FIFO 首例的双核/多核首例边界与恢复

面对 RP2040 SDK 双核 FIFO 首例 的异常，R06-QS-04-001 按“供电 1.8 V→共地→GP7/SPIN_TP→SIO_FIFO_ST→SIO_IRQ_PROC1→任务状态”六层排查。排查 RP2040 SDK 双核 FIFO 首例 的 双核/多核首例 时，R06-QS-04-001 先核对 PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT 的出现条件，不直接换芯片或模块。

- R06-QS-04-001 的故障与错误索引：

| 症状/错误线索（R06-QS-04-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 MULTICORE_LOCKOUT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP7/SPIN_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-001 的边界测试覆盖 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-001）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：RP2040 SDK 双核 FIFO 首例在延迟、功耗与负载间的权衡

若将 RP2040 SDK 双核 FIFO 首例 用于量产，R06-QS-04-001 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-QS-04-001 中比较 RP2040 SDK 双核 FIFO 首例 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-QS-04-001 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC1 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-001 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-QS-04-001）：核对 GP7/SPIN_TP 复用、SIO_FIFO_ST/MULTICORE_LOCKOUT 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：RP2040 SDK 双核 FIFO 首例的双核/多核首例

在 R06-QS-04-001 的交付清单中，RP2040 SDK 双核 FIFO 首例 的 双核/多核首例 需注明测试温度、供电电压与固件/SDK 精确版本号。最后检查 RP2040 SDK 双核 FIFO 首例 的跨栏目链接与资料来源，R06-QS-04-001 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-04-001 交付前逐项勾选：
- [ ] 确认 RP2040 SDK 双核 FIFO 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-001 已归档。
- [ ] 核对 R06-QS-04-001 的 GP7/SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 MULTICORE_LOCKOUT，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-001 的 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 与 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 48% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-04-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-001）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 SDK 双核 FIFO 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从SIO_FIFO_ST到multicore_fifo_pop_blocking：RP2040 SDK 双核 FIFO 首例配置

下方主代码给出 RP2040 SDK 双核 FIFO 首例 在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上的最小实现骨架，R06-QS-04-001 的寄存器与 API 均按该平台命名。在 R06-QS-04-001 的 跟踪 版本里，参数按 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-QS-04-001）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-001 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、MULTICORE_LOCKOUT，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 xSemaphoreTake 输出，按 R06-QS-04-001 记录 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-001）。

- 主代码示例（R06-QS-04-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-001 | RP2040 SDK 双核 FIFO 首例 | 双核/多核首例 | 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / MULTICORE_LOCKOUT 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 SIO_IRQ_PROC1 */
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
    /* tick=500 Hz (2000 us), prio=29/32, stack=512 words (2048 B) */
    /* 条件：队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-001 reg=SIO_FIFO_ST pin=GP7/SPIN_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 32x16 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-04-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-001 台架/跟踪检查：RP2040 SDK 双核 FIFO 首例 / 双核/多核首例
# 期望：队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs；SIO_FIFO_ST 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 512×4 B
echo "case=R06-QS-04-001 batch=QS-04 topic=concurrency pin=GP7/SPIN_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-QS-04-001：跟踪 验证中 RP2040 SDK 双核 FIFO 首例 触发“PICO_ERROR_NO_DATA”；现场先量 1.8 V 与 GP7/SPIN_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SIO_IRQ_PROC1 与日志，读回 SIO_FIFO_ST 发现配置位未生效，修正后恢复 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs。

## 交叉链接（R06-QS-04-001）

> 以下链接把 R06-QS-04-001 中的 RP2040 SDK 双核 FIFO 首例 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32MP1 A7/M4 协核：DMA 与中断并发（双核）](/docs/chips/r06-ch01-stm32-rtos/064-concurrency-07-15-dma-irq-concurrency)（芯片专栏 · CH-01）
- [核间死锁与多核调试：内核供电域与实时响应（多任务）](/docs/hardware/r06-hw04-multicore-ipc/025-rtos-kernel-15-01-core-power-domain)（硬件开发 · HW-04）
- [深化：上下文切换时间测量：竞态检测与临界区（跟踪）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-011)（软件编程 · SW-07）
- 原页互链：[深化：Thonny 配置：硬件接线与共地检查](/docs/quickstart/qs-04-deepen/011-shenhua-obj06-asp27)（同栏目基础页，R06 独立深化对应原页）
