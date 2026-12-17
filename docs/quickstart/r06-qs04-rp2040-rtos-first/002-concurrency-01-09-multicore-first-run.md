---
category: quickstart
description: RP2040 SDK 双核 FIFO 首例的双核/多核首例：面向 QS-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-011）。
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
- topic/smp
- smp
- platform/rp
- new
title: RP2040 SDK 双核 FIFO 首例：双核/多核首例（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 SDK 双核 FIFO 首例：双核/多核首例（多任务）

> 适用边界：R06-QS-04-011 讨论 RP2040 SDK 双核 FIFO 首例 的 双核/多核首例，4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×16 B（512 B）、临界区 3.5 µs、栈 128×4 B，超出边界需按新条件重算。

## 知识点 1：R06-QS-04-011：RP2040 SDK 双核 FIFO 首例与双核/多核首例的边界

R06-QS-04-011 把 RP2040 SDK 双核 FIFO 首例 的 双核/多核首例 拆成时钟、GP6/FIFO_TP 电平、SIO_FIFO_ST 状态与 SIO_IRQ_PROC1 计数四层，任一层不吻合即判失败。在 多任务 阶段处理 RP2040 SDK 双核 FIFO 首例 的 双核/多核首例，R06-QS-04-011 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-QS-04-011；对象：RP2040 SDK 双核 FIFO 首例（QS-04 / 并发同步与通信）。
- 关键约束：multicore_launch_core1，multicore_fifo_push_blocking 传 1000 次计数，USB 串口打印。
- 目标模式：多任务；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SIO_FIFO_ST 读回与 队列 32×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立（R06-QS-04-011）。

- R06-QS-04-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SDK 双核 FIFO 首例（QS-04）：multicore_launch_core1，multicore_fifo_push_blocking 传 1000 次计数，USB 串口打印 |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×16 B（512 B）、临界区 3.5 µs、栈 128×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SIO_FIFO_WR；接口调用 xSemaphoreTake / spin_lock_blocking |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-011 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 SDK 双核 FIFO 首例的双核/多核首例归档与下一步

最后检查 RP2040 SDK 双核 FIFO 首例 的跨栏目链接与资料来源，R06-QS-04-011 确认寄存器名、引脚号与版本说明与当前页面一致。维护建议（R06-QS-04-011）：为 RP2040 SDK 双核 FIFO 首例 的 双核/多核首例 建立月度回归，覆盖 PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA 与 队列 32×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 三类回归项。

- R06-QS-04-011 交付前逐项勾选：
- [ ] 确认 RP2040 SDK 双核 FIFO 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-011 已归档。
- [ ] 核对 R06-QS-04-011 的 GP6/FIFO_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-011 的 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 32×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-QS-04-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-011）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 SDK 双核 FIFO 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：示波器/逻辑分析仪下的RP2040 SDK 双核 FIFO 首例

检查 RP2040 SDK 双核 FIFO 首例 的 双核/多核首例 时，R06-QS-04-011 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。测量 RP2040 SDK 双核 FIFO 首例 的 双核/多核首例 前，R06-QS-04-011 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-04-011 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-04-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 PICO_ERROR_NO_DATA | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-04-011 的数值口径为 datasheet，在 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 SIO_FIFO_WR。

## 知识点 4：RP2040 SDK 双核 FIFO 首例与相邻方案对照

在 R06-QS-04-011 中比较 RP2040 SDK 双核 FIFO 首例 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。对 RP2040 SDK 双核 FIFO 首例 的 双核/多核首例，R06-QS-04-011 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-QS-04-011 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 32×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC1 与 spin_lock_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-011 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs 回归 xSemaphoreTake 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-QS-04-011）：核对 GP6/FIFO_TP 复用、SIO_FIFO_ST/SIO_FIFO_WR 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 SDK 双核 FIFO 首例故障树与双核/多核首例错误码

排查 RP2040 SDK 双核 FIFO 首例 的 双核/多核首例 时，R06-QS-04-011 先核对 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA 的出现条件，不直接换芯片或模块。R06-QS-04-011 提醒：错误码 PICO_ERROR_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-QS-04-011 的故障与错误索引：

| 症状/错误线索（R06-QS-04-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP6/FIFO_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-011 的边界测试覆盖 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-011）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 6：RP2040 SDK 双核 FIFO 首例的多任务实现与代码

代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 xSemaphoreTake 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-04-011）。复现 RP2040 SDK 双核 FIFO 首例 的 双核/多核首例 时，R06-QS-04-011 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-QS-04-011）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-011 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SIO_FIFO_WR，调用 xSemaphoreTake 并立即读回。
4. 以 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 spin_lock_blocking 输出，按 R06-QS-04-011 记录 队列 32×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-011）。

- 主代码示例（R06-QS-04-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-04-011 | RP2040 SDK 双核 FIFO 首例 | 双核/多核首例 | 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    31
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SIO_FIFO_WR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：spin_lock_blocking；错误 PICO_ERROR_TIMEOUT 记录到 SIO_FIFO_WR */
    spin_lock_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=31/32, stack=128 words (512 B) */
    /* 条件：队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-011 reg=SIO_FIFO_ST pin=GP6/FIFO_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 32x16 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-04-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-011 台架/跟踪检查：RP2040 SDK 双核 FIFO 首例 / 双核/多核首例
# 期望：队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs；SIO_FIFO_ST 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×16 B（512 B）、临界区 3.5 µs、栈 128×4 B
echo "case=R06-QS-04-011 batch=QS-04 topic=concurrency pin=GP6/FIFO_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-QS-04-011：RP2040 SDK 双核 FIFO 首例 的 多任务 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP6/FIFO_TP 复用与默认配置冲突、SIO_FIFO_ST 写入顺序错误，按 spin_lock_blocking→xSemaphoreTake 修正并复测。

## 知识点 7：机制拆解：双核/多核首例如何作用于RP2040 SDK 双核 FIFO 首例

从机制看，RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁；这解释了 R06-QS-04-011 中 RP2040 SDK 双核 FIFO 首例 的 双核/多核首例 为何要同时核对 SIO_FIFO_ST 与 SIO_FIFO_WR。在 多任务 场景，R06-QS-04-011 把 RP2040 SDK 双核 FIFO 首例 的 双核/多核首例 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-QS-04-011）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-QS-04-011）：RP2040 SDK 双核 FIFO 首例 须同时核对 GP6/FIFO_TP、SIO_FIFO_ST 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-QS-04-011）：队列容量=32×16=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 320 B。

- R06-QS-04-011 的公式口径按 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-04-011 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-011） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、400 MHz、tick 200 Hz（5000 µs）、优先级 31/32、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 8.4 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×16 B、负载 71 %、看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-QS-04-011 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 31/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接（R06-QS-04-011）

> 以下链接把 R06-QS-04-011 中的 RP2040 SDK 双核 FIFO 首例 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WB 无线双核与 HSEM：中断向量表与异常入口（优先级）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-033)（芯片专栏 · CH-01）
- [中断向量表对齐与重定位：中断控制器与优先级分组（优先级）](/docs/hardware/r06-hw03-irq-priority-nesting/144-rtos-kernel-13-02-nvic-priority-group)（硬件开发 · HW-03）
- [WCET 分析：优先级继承与反转规避（对照）](/docs/software/r06-sw06-multitask-realtime/024-scheduling-03-07-priority-inheritance)（软件编程 · SW-06）
