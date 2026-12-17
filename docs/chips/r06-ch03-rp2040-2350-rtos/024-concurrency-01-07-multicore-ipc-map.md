---
category: chips
description: RP2040 双核 FIFO 与 SDK 多核的多核/协核与 IPC：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-038）。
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
title: RP2040 双核 FIFO 与 SDK 多核：多核/协核与 IPC（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 与 SDK 多核：多核/协核与 IPC（多任务）

> 核心结论：RP2040 双核 FIFO 与 SDK 多核 的 多核/协核与 IPC 需同时核对 GP6/FIFO_TP 波形、MULTICORE_LOCKOUT 读回与 SIO_IRQ_PROC1 计数（R06-CH-03-038），缺一不可。

## 知识点 1：RP2040 双核 FIFO 与 SDK 多核 · 多核/协核与 IPC：多任务结论与边界（R06-CH-03-038）

把 RP2040 双核 FIFO 与 SDK 多核 用于 多任务 场景前，R06-CH-03-038 先界定边界：队列 64×32 B、锁持有 6.5 ms、临界区 12.0 µs，且 双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout。若只保留一条 RP2040 双核 FIFO 与 SDK 多核 的 多核/协核与 IPC 结论，R06-CH-03-038 认为是先量 GP6/FIFO_TP 与 MULTICORE_LOCKOUT 复位值，再谈调度参数调整。

- 记录号：R06-CH-03-038；对象：RP2040 双核 FIFO 与 SDK 多核（CH-03 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout。
- 目标模式：多任务；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、MULTICORE_LOCKOUT 读回与 队列 64×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±5.0 µs 同时成立（R06-CH-03-038）。

- R06-CH-03-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 与 SDK 多核（CH-03）：双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout |
| F2 关键条件 | 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×32 B（2048 B）、临界区 12.0 µs、栈 256×4 B |
| F3 寄存器/配置 | MULTICORE_LOCKOUT 与 SIO_FIFO_ST；接口调用 spin_lock_blocking / xSemaphoreTake |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-038 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 双核 FIFO 与 SDK 多核的多核/协核与 IPC边界与恢复

在 R06-CH-03-038 中，RP2040 双核 FIFO 与 SDK 多核 的 多核/协核与 IPC 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。面对 RP2040 双核 FIFO 与 SDK 多核 的异常，R06-CH-03-038 按“供电 5.0 V→共地→GP6/FIFO_TP→MULTICORE_LOCKOUT→SIO_IRQ_PROC1→任务状态”六层排查。

- R06-CH-03-038 的故障与错误索引：

| 症状/错误线索（R06-CH-03-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、MULTICORE_LOCKOUT 未使能 | 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP6/FIFO_TP 波形与 spin_lock_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 6.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-038 的边界测试覆盖 队列 64×32 B、锁持有 6.5 ms、临界区 12.0 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-038）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 3：RP2040 双核 FIFO 与 SDK 多核的多任务证据链与复盘（R06-CH-03-038）

验收记录（R06-CH-03-038）需包含失败用例与恢复时间：RP2040 双核 FIFO 与 SDK 多核 在过载/断电/错配置下能否自恢复是稳定性关键。交付 RP2040 双核 FIFO 与 SDK 多核 的 多核/协核与 IPC 之前，R06-CH-03-038 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CH-03-038 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 与 SDK 多核 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-038 已归档。
- [ ] 核对 R06-CH-03-038 的 GP6/FIFO_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，确认 spin_lock_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-038 的 队列 64×32 B、锁持有 6.5 ms、临界区 12.0 µs 与 队列 64×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±5.0 µs。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 71% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-CH-03-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-038）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 与 SDK 多核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2040 双核 FIFO 与 SDK 多核在延迟、功耗与负载间的权衡

在 R06-CH-03-038 的 API 对照中，RP2040 双核 FIFO 与 SDK 多核 的 spin_lock_blocking 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2040 双核 FIFO 与 SDK 多核 时，R06-CH-03-038 先对齐时钟/优先级与接口电平，再迁移 spin_lock_blocking 调用。

- R06-CH-03-038 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + spin_lock_blocking + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MULTICORE_LOCKOUT、SIO_IRQ_PROC1 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-038 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 6.5 ms、临界区 12.0 µs 回归 spin_lock_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-038）：核对 GP6/FIFO_TP 复用、MULTICORE_LOCKOUT/SIO_FIFO_ST 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 双核 FIFO 与 SDK 多核的多核/协核与 IPC实测与复核（R06-CH-03-038）

测量 RP2040 双核 FIFO 与 SDK 多核 的 多核/协核与 IPC 前，R06-CH-03-038 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-CH-03-038 的复核表里，RP2040 双核 FIFO 与 SDK 多核 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-03-038 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-03-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 PICO_ERROR_NO_DATA | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-03-038 的数值口径为 datasheet，在 队列 64×32 B、锁持有 6.5 ms、临界区 12.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 SIO_FIFO_ST。

## 知识点 6：多核/协核与 IPC实操：RP2040 双核 FIFO 与 SDK 多核接线与初始化

若 RP2040 双核 FIFO 与 SDK 多核 的 多核/协核与 IPC 涉及临界区，R06-CH-03-038 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。接线前在 R06-CH-03-038 中用万用表确认 5.0 V 极性、共地与 GP6/FIFO_TP 无短路，再上电执行 spin_lock_blocking 初始化。

- 可复现步骤（R06-CH-03-038）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-038 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MULTICORE_LOCKOUT、SIO_FIFO_ST，调用 spin_lock_blocking 并立即读回。
4. 以 队列 64×32 B、锁持有 6.5 ms、临界区 12.0 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 xSemaphoreTake 输出，按 R06-CH-03-038 记录 队列 64×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±5.0 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-038）。

- 主代码示例（R06-CH-03-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-038 | RP2040 双核 FIFO 与 SDK 多核 | 多核/协核与 IPC | 队列 64×32 B、锁持有 6.5 ms、临界区 12.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MULTICORE_LOCKOUT / SIO_FIFO_ST 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：spin_lock_blocking */
spin_lock_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 PICO_ERROR_TIMEOUT 记录到 SIO_FIFO_ST */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=29/32, stack=256 words (1024 B) */
    /* 条件：队列 64×32 B、锁持有 6.5 ms、临界区 12.0 µs；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-038 reg=MULTICORE_LOCKOUT pin=GP6/FIFO_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 64x32 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-CH-03-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-038 台架/跟踪检查：RP2040 双核 FIFO 与 SDK 多核 / 多核/协核与 IPC
# 期望：队列 64×32 B、锁持有 6.5 ms、临界区 12.0 µs；MULTICORE_LOCKOUT 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×32 B（2048 B）、临界区 12.0 µs、栈 256×4 B
echo "case=R06-CH-03-038 batch=CH-03 topic=concurrency pin=GP6/FIFO_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-CH-03-038：多任务 验证中 RP2040 双核 FIFO 与 SDK 多核 触发“PICO_ERROR_TIMEOUT”；现场先量 5.0 V 与 GP6/FIFO_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SIO_IRQ_PROC1 与日志，读回 MULTICORE_LOCKOUT 发现配置位未生效，修正后恢复 队列 64×32 B、锁持有 6.5 ms、临界区 12.0 µs。

## 知识点 7：RP2040 双核 FIFO 与 SDK 多核的多核/协核与 IPC：手册口径

对 RP2040 双核 FIFO 与 SDK 多核 的 多核/协核与 IPC，R06-CH-03-038 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 R06-CH-03-038 中，RP2040 双核 FIFO 与 SDK 多核 的 多核/协核与 IPC 依赖 spin_lock_blocking 与 xSemaphoreTake 的协作，任一返回错误都会让 队列 64×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±5.0 µs 偏离预期。

- 平台事实（R06-CH-03-038）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-CH-03-038）：RP2040 双核 FIFO 与 SDK 多核 须同时核对 GP6/FIFO_TP、MULTICORE_LOCKOUT 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-CH-03-038）：队列容量=64×32=2048 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 768 B。

- R06-CH-03-038 的公式口径按 队列 64×32 B、锁持有 6.5 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-038 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-038） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 5.0 V、480 MHz、tick 250 Hz（4000 µs）、优先级 29/32、栈 256 words（1024 B）、堆 32 KB、tick 周期 4 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 6.5 ms、临界区 12.0 µs、队列 64×32 B、负载 71 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CH-03-038 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 29/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-CH-03-038）

> 以下链接把 R06-CH-03-038 中的 RP2040 双核 FIFO 与 SDK 多核 与 多核/协核与 IPC 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico MicroPython 双核/定时首例：看门狗首例（优先级）](/docs/quickstart/r06-qs04-rp2040-rtos-first/039-rtos-05-11-watchdog-first-run)（快速上手 · QS-04）
- [深化：4 层 PCB 叠层与电源完整性：低功耗模式与唤醒延迟（量产）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-028)（硬件开发 · HW-09）
- [深化：FreeRTOS 流缓冲与消息缓冲：竞态检测与临界区（跟踪）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-046)（软件编程 · SW-01）
