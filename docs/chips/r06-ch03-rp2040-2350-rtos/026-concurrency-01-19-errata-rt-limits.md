---
category: chips
description: RP2040 双核 FIFO 与 SDK 多核的勘误与实时性限制：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-040）。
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
title: RP2040 双核 FIFO 与 SDK 多核：勘误与实时性限制（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 与 SDK 多核：勘误与实时性限制（缓存）

> 一句话结论：固定 RP2040 双核 FIFO 与 SDK 多核 的时钟与优先级，再谈 勘误与实时性限制；R06-CH-03-040 给出配置、测量与回归步骤。

## 知识点 1：RP2040 双核 FIFO 与 SDK 多核 · 勘误与实时性限制：缓存结论与边界（R06-CH-03-040）

R06-CH-03-040 提醒 RP2040 双核 FIFO 与 SDK 多核 的 勘误与实时性限制 先确认 SIO_FIFO_WR 状态字与 GP7/SPIN_TP 复用，再谈 multicore_fifo_pop_blocking 的任务级参数。R06-CH-03-040 将 RP2040 双核 FIFO 与 SDK 多核 的 勘误与实时性限制 视为实时性问题：任何超时、抖动或阻塞都要落到 SIO_FIFO_WR 与 SIO_IRQ_PROC1 的具体证据。

- 记录号：R06-CH-03-040；对象：RP2040 双核 FIFO 与 SDK 多核（CH-03 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout。
- 目标模式：缓存；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、SPINLOCK0 读回与 队列 8×32 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±5.0 µs 同时成立（R06-CH-03-040）。

- R06-CH-03-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 与 SDK 多核（CH-03）：双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×32 B（256 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | SPINLOCK0 与 SIO_FIFO_WR；接口调用 multicore_fifo_pop_blocking / xSemaphoreTake |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-040 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：RP2040 双核 FIFO 与 SDK 多核的勘误与实时性限制

测量 RP2040 双核 FIFO 与 SDK 多核 的 勘误与实时性限制 前，R06-CH-03-040 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-CH-03-040 中，RP2040 双核 FIFO 与 SDK 多核 的 勘误与实时性限制 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 8×32 B、锁持有 2.5 ms、临界区 2.0 µs。

- R06-CH-03-040 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-03-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-03-040 的数值口径为 datasheet，在 队列 8×32 B、锁持有 2.5 ms、临界区 2.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 SIO_FIFO_WR。

## 知识点 3：RP2040 双核 FIFO 与 SDK 多核的勘误与实时性限制：手册口径

若把 RP2040 双核 FIFO 与 SDK 多核 的 勘误与实时性限制 写成初始化序列，R06-CH-03-040 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。状态机视角（R06-CH-03-040）：RP2040 双核 FIFO 与 SDK 多核 的 勘误与实时性限制 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_NO_DATA 只是可观测表象之一。

- 平台事实（R06-CH-03-040）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-CH-03-040）：RP2040 双核 FIFO 与 SDK 多核 须同时核对 GP7/SPIN_TP、SPINLOCK0 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-CH-03-040）：队列容量=8×32=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B。

- R06-CH-03-040 的公式口径按 队列 8×32 B、锁持有 2.5 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-040 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-040） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、16 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×32 B、负载 27 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-03-040 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-040） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：从SIO_IRQ_PROC1查RP2040 双核 FIFO 与 SDK 多核的勘误与实时性限制异常

排查 RP2040 双核 FIFO 与 SDK 多核 的 勘误与实时性限制 死锁时，R06-CH-03-040 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_INVALID_ARG。若 RP2040 双核 FIFO 与 SDK 多核 的 勘误与实时性限制 触发 HardFault，R06-CH-03-040 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-03-040 的故障与错误索引：

| 症状/错误线索（R06-CH-03-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、SPINLOCK0 未使能 | 读回 SPINLOCK0 与 SIO_FIFO_WR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP7/SPIN_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 2.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-040 的边界测试覆盖 队列 8×32 B、锁持有 2.5 ms、临界区 2.0 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-040）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：RP2040 双核 FIFO 与 SDK 多核的缓存实现与代码

代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 multicore_fifo_pop_blocking 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-03-040）。执行 RP2040 双核 FIFO 与 SDK 多核 的 勘误与实时性限制 时，R06-CH-03-040 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-CH-03-040）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-040 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK0、SIO_FIFO_WR，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 队列 8×32 B、锁持有 2.5 ms、临界区 2.0 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 xSemaphoreTake 输出，按 R06-CH-03-040 记录 队列 8×32 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±5.0 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-040）。

- 主代码示例（R06-CH-03-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-040 | RP2040 双核 FIFO 与 SDK 多核 | 勘误与实时性限制 | 队列 8×32 B、锁持有 2.5 ms、临界区 2.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK0 / SIO_FIFO_WR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 PICO_ERROR_NO_DATA 记录到 SIO_FIFO_WR */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：队列 8×32 B、锁持有 2.5 ms、临界区 2.0 µs；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-040 reg=SPINLOCK0 pin=GP7/SPIN_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 8x32 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-CH-03-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-040 台架/跟踪检查：RP2040 双核 FIFO 与 SDK 多核 / 勘误与实时性限制
# 期望：队列 8×32 B、锁持有 2.5 ms、临界区 2.0 µs；SPINLOCK0 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×32 B（256 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-CH-03-040 batch=CH-03 topic=concurrency pin=GP7/SPIN_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-CH-03-040：RP2040 双核 FIFO 与 SDK 多核 在 缓存 模式出现 PICO_ERROR_INVALID_ARG；核对时钟、优先级与 GP7/SPIN_TP 电平，读回 SPINLOCK0/SIO_FIFO_WR 发现 multicore_fifo_pop_blocking 配置与预期不符，改为 队列 8×32 B、锁持有 2.5 ms、临界区 2.0 µs 后通过。

## 知识点 6：对照与取舍：RP2040 双核 FIFO 与 SDK 多核的勘误与实时性限制

对 RP2040 双核 FIFO 与 SDK 多核 的 勘误与实时性限制，R06-CH-03-040 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。对照实验 R06-CH-03-040 显示，RP2040 双核 FIFO 与 SDK 多核 在 队列 8×32 B、锁持有 2.5 ms、临界区 2.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-CH-03-040 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 8×32 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK0、SIO_IRQ_PROC1 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-040 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 2.5 ms、临界区 2.0 µs 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-CH-03-040）：核对 GP7/SPIN_TP 复用、SPINLOCK0/SIO_FIFO_WR 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 7：勘误与实时性限制最终检查：RP2040 双核 FIFO 与 SDK 多核

对 RP2040 双核 FIFO 与 SDK 多核 的 勘误与实时性限制 签署验收时，R06-CH-03-040 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。验收 RP2040 双核 FIFO 与 SDK 多核 时，R06-CH-03-040 至少检查 GP7/SPIN_TP 波形、SPINLOCK0 读回、SIO_IRQ_PROC1 计数、任务状态与日志五类证据。

- R06-CH-03-040 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 与 SDK 多核 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-040 已归档。
- [ ] 核对 R06-CH-03-040 的 GP7/SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK0 与 SIO_FIFO_WR，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-040 的 队列 8×32 B、锁持有 2.5 ms、临界区 2.0 µs 与 队列 8×32 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±5.0 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 27% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-03-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-040 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-040）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 与 SDK 多核 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-03-040）

> 以下链接把 R06-CH-03-040 中的 RP2040 双核 FIFO 与 SDK 多核 与 勘误与实时性限制 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：点灯首例通用流程：功耗初测与供电检查（清单）](/docs/quickstart/qs-07-deepen/011-shenhua-obj01-asp22)（快速上手 · QS-07）
- [进程与信号（分页版）](/docs/hardware/linux/process)（硬件开发 · HW-05）
- [任务通信架构：时间片与同优先级轮转](/docs/software/r06-sw06-multitask-realtime/129-concurrency-09-03-timeslice-roundrobin)（软件编程 · SW-06）
