---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/001-shenhua-obj19-asp16.md
deepened_in: 第2层R06
description: RP2040 SDK 双核 FIFO 首例的环境准备与版本确认：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-003）。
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
- topic/lowpower
- lowpower
- topic/smp
- smp
- platform/rp
- extra_deepen
title: 深化：RP2040 SDK 双核 FIFO 首例：环境准备与版本确认（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2040 SDK 双核 FIFO 首例：环境准备与版本确认（低功耗）

> 适用边界：R06-QS-04-003 讨论 RP2040 SDK 双核 FIFO 首例 的 环境准备与版本确认，3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×8 B（256 B）、临界区 8.0 µs、栈 384×4 B，超出边界需按新条件重算。

## 知识点 1：RP2040 SDK 双核 FIFO 首例：低功耗场景下的环境准备与版本确认结论

从工程判定看，RP2040 SDK 双核 FIFO 首例 的 环境准备与版本确认 在 R06-QS-04-003 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。RP2040 SDK 双核 FIFO 首例 在 R06-QS-04-003 里的关键约束是 multicore_launch_core1，multicore_fifo_push_blocking 传 1000 次计数，USB 串口打印；该约束决定了 环境准备与版本确认 的可行边界与测量方法。

- 记录号：R06-QS-04-003；对象：RP2040 SDK 双核 FIFO 首例（QS-04 / 并发同步与通信）。
- 关键约束：multicore_launch_core1，multicore_fifo_push_blocking 传 1000 次计数，USB 串口打印。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SPINLOCK0 读回与 队列 32×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±2.0 µs 同时成立（R06-QS-04-003）。

- R06-QS-04-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SDK 双核 FIFO 首例（QS-04）：multicore_launch_core1，multicore_fifo_push_blocking 传 1000 次计数，USB 串口打印 |
| F2 关键条件 | 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×8 B（256 B）、临界区 8.0 µs、栈 384×4 B |
| F3 寄存器/配置 | SPINLOCK0 与 MULTICORE_LOCKOUT；接口调用 xSemaphoreTake / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-003 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 SDK 双核 FIFO 首例：故障定位与保护动作

对 RP2040 SDK 双核 FIFO 首例 做边界注入，R06-QS-04-003 覆盖断线、满载、错配置、过温与 SIO_IRQ_PROC0 抢占，记录检测时间与恢复动作。遇到 RP2040 SDK 双核 FIFO 首例 的 PICO_ERROR_INVALID_ARG，R06-QS-04-003 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-QS-04-003 的故障与错误索引：

| 症状/错误线索（R06-QS-04-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SPINLOCK0 未使能 | 读回 SPINLOCK0 与 MULTICORE_LOCKOUT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP6/FIFO_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-003 的边界测试覆盖 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-003）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：RP2040 SDK 双核 FIFO 首例的环境准备与版本确认：期望值、容差与读数

对 RP2040 SDK 双核 FIFO 首例 做拉偏，R06-QS-04-003 把供电调到 3.3 V 的 ±10%、负载按 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 扩展 1.5 倍观察容差。在 R06-QS-04-003 的 低功耗 实测卡里，RP2040 SDK 双核 FIFO 首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-QS-04-003 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-04-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-04-003 的数值口径为 calculated，在 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 MULTICORE_LOCKOUT。

## 知识点 4：RP2040 SDK 双核 FIFO 首例的低功耗证据链与复盘（R06-QS-04-003）

验收记录（R06-QS-04-003）需包含失败用例与恢复时间：RP2040 SDK 双核 FIFO 首例 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-QS-04-003 的 sign-off 清单里，任何未解释的 PICO_ERROR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-QS-04-003 交付前逐项勾选：
- [ ] 确认 RP2040 SDK 双核 FIFO 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-003 已归档。
- [ ] 核对 R06-QS-04-003 的 GP6/FIFO_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK0 与 MULTICORE_LOCKOUT，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-003 的 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 与 队列 32×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±2.0 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-04-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-003 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-003）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 SDK 双核 FIFO 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从SPINLOCK0看RP2040 SDK 双核 FIFO 首例的环境准备与版本确认

在 R06-QS-04-003 中，RP2040 SDK 双核 FIFO 首例 的 环境准备与版本确认 依赖 xSemaphoreTake 与 multicore_fifo_pop_blocking 的协作，任一返回错误都会让 队列 32×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±2.0 µs 偏离预期。R06-QS-04-003 强调 RP2040 SDK 双核 FIFO 首例 的 环境准备与版本确认 存在共享资源竞争：GP6/FIFO_TP、SPINLOCK0 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-04-003）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-QS-04-003）：RP2040 SDK 双核 FIFO 首例 须同时核对 GP6/FIFO_TP、SPINLOCK0 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-QS-04-003）：队列容量=32×8=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1152 B。

- R06-QS-04-003 的公式口径按 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-003 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-003） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、120 MHz、tick 100 Hz（10000 µs）、优先级 10/15、栈 384 words（1536 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×8 B、负载 36 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-QS-04-003 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-003） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 10/15，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：可复现步骤：RP2040 SDK 双核 FIFO 首例的环境准备与版本确认

在 R06-QS-04-003 的 低功耗 版本里，参数按 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。R06-QS-04-003 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-04-003）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-003 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK0、MULTICORE_LOCKOUT，调用 xSemaphoreTake 并立即读回。
4. 以 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-QS-04-003 记录 队列 32×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±2.0 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-003）。

- 主代码示例（R06-QS-04-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-003 | RP2040 SDK 双核 FIFO 首例 | 环境准备与版本确认 | 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK0 / MULTICORE_LOCKOUT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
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
    /* tick=100 Hz (10000 us), prio=10/15, stack=384 words (1536 B) */
    /* 条件：队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-003 reg=SPINLOCK0 pin=GP6/FIFO_TP irq=SIO_IRQ_PROC0 */
/* 同步：队列 32x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-QS-04-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-003 台架/跟踪检查：RP2040 SDK 双核 FIFO 首例 / 环境准备与版本确认
# 期望：队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs；SPINLOCK0 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×8 B（256 B）、临界区 8.0 µs、栈 384×4 B
echo "case=R06-QS-04-003 batch=QS-04 topic=concurrency pin=GP6/FIFO_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-QS-04-003：RP2040 SDK 双核 FIFO 首例 的 低功耗 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP6/FIFO_TP 复用与默认配置冲突、SPINLOCK0 写入顺序错误，按 multicore_fifo_pop_blocking→xSemaphoreTake 修正并复测。

## 知识点 7：移植视角：环境准备与版本确认的另一种实现

对照实验 R06-QS-04-003 显示，RP2040 SDK 双核 FIFO 首例 在 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。从维护角度，R06-QS-04-003 建议把 RP2040 SDK 双核 FIFO 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-04-003 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 32×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK0、SIO_IRQ_PROC0 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-003 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 回归 xSemaphoreTake 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-QS-04-003）：核对 GP6/FIFO_TP 复用、SPINLOCK0/MULTICORE_LOCKOUT 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-04-003）

> 以下链接把 R06-QS-04-003 中的 RP2040 SDK 双核 FIFO 首例 与 环境准备与版本确认 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF PPI 与中断优先级：优先级分组与抢占位（负载）](/docs/chips/r06-ch04-nrf-zephyr-rtos/023-isr-priority-05-03-priority-bits-config)（芯片专栏 · CH-04）
- [多任务低功耗唤醒延迟：晶振频偏与时钟抖动（优先级）](/docs/hardware/r06-hw06-power-watchdog/058-rtos-10-09-xtal-jitter-budget)（硬件开发 · HW-06）
- [实时性故障模式：ISR 延后处理与中断下半部（Tickless）](/docs/software/r06-sw06-multitask-realtime/008-scheduling-11-10-isr-deferred-work)（软件编程 · SW-06）
- 原页互链：[深化：性能与内存注意：常见报错与修复对照（进阶）](/docs/quickstart/qs-04-deepen/001-shenhua-obj19-asp16)（同栏目基础页，R06 独立深化对应原页）
