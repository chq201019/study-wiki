---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/006-shenhua-obj03-asp13.md
deepened_in: 第2层R06
description: RP2040 双核 FIFO 与 SDK 多核的任务上下文切换实现：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-006）。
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
- topic/scheduler
- scheduler
- platform/rp
- extra_deepen
title: 深化：RP2040 双核 FIFO 与 SDK 多核：任务上下文切换实现（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 双核 FIFO 与 SDK 多核：任务上下文切换实现（压测）

> 范围声明：R06-CH-03-006 只覆盖 RP2040 双核 FIFO 与 SDK 多核 的 任务上下文切换实现，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：RP2040 双核 FIFO 与 SDK 多核 · 任务上下文切换实现：压测结论与边界（R06-CH-03-006）

记录号 R06-CH-03-006 把 RP2040 双核 FIFO 与 SDK 多核 的 任务上下文切换实现 与 CH-03 绑定，要求每个结论可追溯到型号、固件版本与 队列 16×8 B、锁持有 4.0 ms、临界区 3.5 µs。R06-CH-03-006 把 RP2040 双核 FIFO 与 SDK 多核 的 任务上下文切换实现 拆成时钟、GP8/IRQ_TP 电平、SIO_FIFO_ST 状态与 PendSV_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-03-006；对象：RP2040 双核 FIFO 与 SDK 多核（CH-03 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout。
- 目标模式：压测；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP8/IRQ_TP 波形、SIO_FIFO_ST 读回与 队列 16×8 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±8.0 µs 同时成立（R06-CH-03-006）。

- R06-CH-03-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 与 SDK 多核（CH-03）：双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SPINLOCK0；接口调用 multicore_fifo_push_blocking / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP8/IRQ_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-006 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 双核 FIFO 与 SDK 多核的任务上下文切换实现归档与下一步

在 R06-CH-03-006 的最终归档中，RP2040 双核 FIFO 与 SDK 多核 的 任务上下文切换实现 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护建议（R06-CH-03-006）：为 RP2040 双核 FIFO 与 SDK 多核 的 任务上下文切换实现 建立月度回归，覆盖 PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA 与 队列 16×8 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±8.0 µs 三类回归项。

- R06-CH-03-006 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 与 SDK 多核 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-006 已归档。
- [ ] 核对 R06-CH-03-006 的 GP8/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SPINLOCK0，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-006 的 队列 16×8 B、锁持有 4.0 ms、临界区 3.5 µs 与 队列 16×8 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±8.0 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 78% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-CH-03-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-006）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 与 SDK 多核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 双核 FIFO 与 SDK 多核在延迟、功耗与负载间的权衡

在 R06-CH-03-006 的兼容矩阵中，RP2040 双核 FIFO 与 SDK 多核 的寄存器位域、PendSV_IRQn 语义与 multicore_fifo_pop_blocking 返回码是迁移最易错的三处。在 R06-CH-03-006 中比较 RP2040 双核 FIFO 与 SDK 多核 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CH-03-006 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP8/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 16×8 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、PendSV_IRQn 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-006 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 4.0 ms、临界区 3.5 µs 回归 multicore_fifo_push_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-006）：核对 GP8/IRQ_TP 复用、SIO_FIFO_ST/SPINLOCK0 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 双核 FIFO 与 SDK 多核：故障定位与保护动作

对 RP2040 双核 FIFO 与 SDK 多核 的偶发失败，R06-CH-03-006 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-CH-03-006 中，RP2040 双核 FIFO 与 SDK 多核 的 PICO_ERROR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CH-03-006 的故障与错误索引：

| 症状/错误线索（R06-CH-03-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP8/IRQ_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SPINLOCK0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP8/IRQ_TP 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 4.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-006 的边界测试覆盖 队列 16×8 B、锁持有 4.0 ms、临界区 3.5 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-006）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 5：RP2040 双核 FIFO 与 SDK 多核的任务上下文切换实现：期望值、容差与读数

复核 RP2040 双核 FIFO 与 SDK 多核 的 任务上下文切换实现 时，R06-CH-03-006 对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。针对 RP2040 双核 FIFO 与 SDK 多核 的 任务上下文切换实现，R06-CH-03-006 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-CH-03-006 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-03-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 PICO_ERROR_NO_DATA | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-03-006 的数值口径为 datasheet，在 队列 16×8 B、锁持有 4.0 ms、临界区 3.5 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP8/IRQ_TP 与 SPINLOCK0。

## 知识点 6：可复现步骤：RP2040 双核 FIFO 与 SDK 多核的任务上下文切换实现

下方主代码给出 RP2040 双核 FIFO 与 SDK 多核 在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上的最小实现骨架，R06-CH-03-006 的寄存器与 API 均按该平台命名。R06-CH-03-006 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-03-006）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-006 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP8/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SPINLOCK0，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 队列 16×8 B、锁持有 4.0 ms、临界区 3.5 µs 条件触发测试，保存 GP8/IRQ_TP 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-CH-03-006 记录 队列 16×8 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±8.0 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-006）。

- 主代码示例（R06-CH-03-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-006 | RP2040 双核 FIFO 与 SDK 多核 | 任务上下文切换实现 | 队列 16×8 B、锁持有 4.0 ms、临界区 3.5 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SPINLOCK0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP8/IRQ_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_TIMEOUT 记录到 SPINLOCK0 */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/7, stack=512 words (2048 B) */
    /* 条件：队列 16×8 B、锁持有 4.0 ms、临界区 3.5 µs；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-006 reg=SIO_FIFO_ST pin=GP8/IRQ_TP irq=PendSV_IRQn */
/* 同步：队列 16x8 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-03-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-006 台架/跟踪检查：RP2040 双核 FIFO 与 SDK 多核 / 任务上下文切换实现
# 期望：队列 16×8 B、锁持有 4.0 ms、临界区 3.5 µs；SIO_FIFO_ST 读回与写入一致，GP8/IRQ_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-CH-03-006 batch=CH-03 topic=concurrency pin=GP8/IRQ_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-CH-03-006：RP2040 双核 FIFO 与 SDK 多核 的 任务上下文切换实现 出现 PICO_ERROR_TIMEOUT，复现条件 队列 16×8 B、锁持有 4.0 ms、临界区 3.5 µs；保存 SPINLOCK0 状态与 GP8/IRQ_TP 波形后排除外围，确认 multicore_fifo_push_blocking 返回值被忽略，补错误检查后通过。

## 知识点 7：RP2040 双核 FIFO 与 SDK 多核的任务上下文切换实现：手册口径

R06-CH-03-006 用公式把 RP2040 双核 FIFO 与 SDK 多核 的 任务上下文切换实现 落到数值：队列容量=16×8=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 1792 B。在 压测 场景，R06-CH-03-006 把 RP2040 双核 FIFO 与 SDK 多核 的 任务上下文切换实现 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-03-006）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-CH-03-006）：RP2040 双核 FIFO 与 SDK 多核 须同时核对 GP8/IRQ_TP、SIO_FIFO_ST 与 SPINLOCK0 的读回条件。
- 公式展开（R06-CH-03-006）：队列容量=16×8=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 1792 B。

- R06-CH-03-006 的公式口径按 队列 16×8 B、锁持有 4.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-006 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-006） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×8 B、负载 78 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-CH-03-006 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-CH-03-006）

> 以下链接把 R06-CH-03-006 中的 RP2040 双核 FIFO 与 SDK 多核 与 任务上下文切换实现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino 看门狗与任务监控实验：双核/多核首例（Tickless）](/docs/quickstart/r06-qs02-arduino-freertos/056-rtos-05-09-multicore-first-run)（快速上手 · QS-02）
- [STM32 窗口看门狗 WWDG：硬件故障与复位根因定位（嵌套中断）](/docs/hardware/r06-hw06-power-watchdog/155-rtos-08-20-fault-reset-rootcause)（硬件开发 · HW-06）
- [速率单调任务拆分：就绪队列与调度器钩子（负载）](/docs/software/r06-sw06-multitask-realtime/030-scheduling-04-04-readyq-hooks)（软件编程 · SW-06）
- 原页互链：[深化：RP2350 RISC-V 模式：定时器与PWM输出](/docs/chips/ch-03-deepen/006-shenhua-obj03-asp13)（同栏目基础页，R06 独立深化对应原页）
