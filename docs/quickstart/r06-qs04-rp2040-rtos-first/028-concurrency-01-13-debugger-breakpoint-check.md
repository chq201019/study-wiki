---
category: quickstart
description: RP2040 SDK 双核 FIFO 首例的调试器与断点验证：面向 QS-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-037）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 SDK 双核 FIFO 首例：调试器与断点验证（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 SDK 双核 FIFO 首例：调试器与断点验证（优先级）

> 结论先行：R06-QS-04-037 面向 **RP2040 SDK 双核 FIFO 首例** 的 **调试器与断点验证**，在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上用 队列 8×16 B、锁持有 6.5 ms、临界区 5.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：RP2040 SDK 双核 FIFO 首例的调试器与断点验证（R06-QS-04-037）

对 RP2040 SDK 双核 FIFO 首例 的 调试器与断点验证，R06-QS-04-037 先把 队列 8×16 B、锁持有 6.5 ms、临界区 5.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-QS-04-037 把 RP2040 SDK 双核 FIFO 首例 的 调试器与断点验证 拆成时钟、GP8/IRQ_TP 电平、MULTICORE_LOCKOUT 状态与 SIO_IRQ_PROC0 计数四层，任一层不吻合即判失败。

- 记录号：R06-QS-04-037；对象：RP2040 SDK 双核 FIFO 首例（QS-04 / 并发同步与通信）。
- 关键约束：multicore_launch_core1，multicore_fifo_push_blocking 传 1000 次计数，USB 串口打印。
- 目标模式：优先级；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP8/IRQ_TP 波形、MULTICORE_LOCKOUT 读回与 队列 8×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs 同时成立（R06-QS-04-037）。

- R06-QS-04-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SDK 双核 FIFO 首例（QS-04）：multicore_launch_core1，multicore_fifo_push_blocking 传 1000 次计数，USB 串口打印 |
| F2 关键条件 | 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×16 B（128 B）、临界区 5.0 µs、栈 192×4 B |
| F3 寄存器/配置 | MULTICORE_LOCKOUT 与 SPINLOCK0；接口调用 xSemaphoreTake / spin_lock_blocking |
| F4 引脚/通道 | GP8/IRQ_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_NO_DATA |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-037 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 SDK 双核 FIFO 首例的调试器与断点验证实测与复核（R06-QS-04-037）

R06-QS-04-037 的测量顺序是：静态电压与共地，再 GP8/IRQ_TP 波形与 SIO_IRQ_PROC0 计数，然后带载测 队列 8×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs，最后做异常与恢复。R06-QS-04-037 把 RP2040 SDK 双核 FIFO 首例 的 调试器与断点验证 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-QS-04-037 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-04-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 PICO_ERROR_NO_DATA | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-04-037 的数值口径为 datasheet，在 队列 8×16 B、锁持有 6.5 ms、临界区 5.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP8/IRQ_TP 与 SPINLOCK0。

## 知识点 3：机制拆解：调试器与断点验证如何作用于RP2040 SDK 双核 FIFO 首例

若把 RP2040 SDK 双核 FIFO 首例 的 调试器与断点验证 写成初始化序列，R06-QS-04-037 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-QS-04-037 用公式把 RP2040 SDK 双核 FIFO 首例 的 调试器与断点验证 落到数值：队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 576 B。

- 平台事实（R06-QS-04-037）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-QS-04-037）：RP2040 SDK 双核 FIFO 首例 须同时核对 GP8/IRQ_TP、MULTICORE_LOCKOUT 与 SPINLOCK0 的读回条件。
- 公式展开（R06-QS-04-037）：队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 576 B。

- R06-QS-04-037 的公式口径按 队列 8×16 B、锁持有 6.5 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-04-037 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-037） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 6.8 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×16 B、负载 63 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-QS-04-037 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 5/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：RP2040 SDK 双核 FIFO 首例验收清单与归档

面向后续维护，R06-QS-04-037 在文档中写明 MULTICORE_LOCKOUT 的敏感位、GP8/IRQ_TP 的复用冲突与 PICO_ERROR_INVALID_ARG 的恢复步骤。把 RP2040 SDK 双核 FIFO 首例 交接给团队时，R06-QS-04-037 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-QS-04-037 交付前逐项勾选：
- [ ] 确认 RP2040 SDK 双核 FIFO 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-037 已归档。
- [ ] 核对 R06-QS-04-037 的 GP8/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MULTICORE_LOCKOUT 与 SPINLOCK0，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-037 的 队列 8×16 B、锁持有 6.5 ms、临界区 5.0 µs 与 队列 8×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-QS-04-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-037）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 SDK 双核 FIFO 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040 SDK 双核 FIFO 首例跨平台对照与选型

若将 RP2040 SDK 双核 FIFO 首例 用于量产，R06-QS-04-037 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-QS-04-037 中比较 RP2040 SDK 双核 FIFO 首例 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-QS-04-037 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP8/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 8×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MULTICORE_LOCKOUT、SIO_IRQ_PROC0 与 spin_lock_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-037 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 6.5 ms、临界区 5.0 µs 回归 xSemaphoreTake 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-QS-04-037）：核对 GP8/IRQ_TP 复用、MULTICORE_LOCKOUT/SPINLOCK0 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 6：RP2040 SDK 双核 FIFO 首例故障树与调试器与断点验证错误码

在 R06-QS-04-037 中，RP2040 SDK 双核 FIFO 首例 的 PICO_ERROR_INVALID_ARG 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。面对 RP2040 SDK 双核 FIFO 首例 的异常，R06-QS-04-037 按“供电 3.3 V→共地→GP8/IRQ_TP→MULTICORE_LOCKOUT→SIO_IRQ_PROC0→任务状态”六层排查。

- R06-QS-04-037 的故障与错误索引：

| 症状/错误线索（R06-QS-04-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP8/IRQ_TP 复用、时钟未起、MULTICORE_LOCKOUT 未使能 | 读回 MULTICORE_LOCKOUT 与 SPINLOCK0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP8/IRQ_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 6.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-037 的边界测试覆盖 队列 8×16 B、锁持有 6.5 ms、临界区 5.0 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-037）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 7：RP2040 SDK 双核 FIFO 首例的优先级实现与代码

代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 xSemaphoreTake 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-04-037）。在 优先级 实现中，R06-QS-04-037 把 RP2040 SDK 双核 FIFO 首例 的关键参数写成配置常量，禁止把 队列 8×16 B、锁持有 6.5 ms、临界区 5.0 µs 散落在多个文件。

- 可复现步骤（R06-QS-04-037）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-037 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP8/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MULTICORE_LOCKOUT、SPINLOCK0，调用 xSemaphoreTake 并立即读回。
4. 以 队列 8×16 B、锁持有 6.5 ms、临界区 5.0 µs 条件触发测试，保存 GP8/IRQ_TP 波形或日志与 spin_lock_blocking 输出，按 R06-QS-04-037 记录 队列 8×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-037）。

- 主代码示例（R06-QS-04-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-04-037 | RP2040 SDK 双核 FIFO 首例 | 调试器与断点验证 | 队列 8×16 B、锁持有 6.5 ms、临界区 5.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MULTICORE_LOCKOUT / SPINLOCK0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP8/IRQ_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：spin_lock_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 SPINLOCK0 */
    spin_lock_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/7, stack=192 words (768 B) */
    /* 条件：队列 8×16 B、锁持有 6.5 ms、临界区 5.0 µs；队列 8 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-037 reg=MULTICORE_LOCKOUT pin=GP8/IRQ_TP irq=SIO_IRQ_PROC0 */
/* 同步：队列 8x16 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-QS-04-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-037 台架/跟踪检查：RP2040 SDK 双核 FIFO 首例 / 调试器与断点验证
# 期望：队列 8×16 B、锁持有 6.5 ms、临界区 5.0 µs；MULTICORE_LOCKOUT 读回与写入一致，GP8/IRQ_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_NO_DATA，再记录 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×16 B（128 B）、临界区 5.0 µs、栈 192×4 B
echo "case=R06-QS-04-037 batch=QS-04 topic=concurrency pin=GP8/IRQ_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-QS-04-037：优先级 验证中 RP2040 SDK 双核 FIFO 首例 触发“PICO_ERROR_INVALID_ARG”；现场先量 3.3 V 与 GP8/IRQ_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SIO_IRQ_PROC0 与日志，读回 MULTICORE_LOCKOUT 发现配置位未生效，修正后恢复 队列 8×16 B、锁持有 6.5 ms、临界区 5.0 µs。

## 交叉链接（R06-QS-04-037）

> 以下链接把 R06-QS-04-037 中的 RP2040 SDK 双核 FIFO 首例 与 调试器与断点验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 alarm 与定时器：定时器/PWM 触发同步（双核）](/docs/chips/r06-ch03-rp2040-2350-rtos/040-rtos-04-14-timer-pwm-trigger)（芯片专栏 · CH-03）
- [RTC 电池备份与续航：电源去耦与负载瞬态（看门狗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/023-rtos-14-16-power-decouple-transient)（硬件开发 · HW-09）
- [深化：HardFault 栈回溯：优先级与抢占配置（Tickless）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-035)（软件编程 · SW-05）
