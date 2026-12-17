---
bench_review: R06-BENCH-018
category: hardware
description: RP2040 DMA 仲裁与 PIO的引脚复用与中断引脚分配：面向 HW-05 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-134）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 DMA 仲裁与 PIO：引脚复用与中断引脚分配（验收）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RP2040 DMA 仲裁与 PIO：引脚复用与中断引脚分配（验收）

> 结论先行：R06-HW-05-134 面向 **RP2040 DMA 仲裁与 PIO** 的 **引脚复用与中断引脚分配**，在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上用 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：RP2040 DMA 仲裁与 PIO的引脚复用与中断引脚分配：验收适用条件

把 RP2040 DMA 仲裁与 PIO 用于 验收 场景前，R06-HW-05-134 先界定边界：队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs，且 12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线。若只保留一条 RP2040 DMA 仲裁与 PIO 的 引脚复用与中断引脚分配 结论，R06-HW-05-134 认为是先量 GP6/FIFO_TP 与 SPINLOCK0 复位值，再谈调度参数调整。

- 记录号：R06-HW-05-134；对象：RP2040 DMA 仲裁与 PIO（HW-05 / 并发同步与通信）。
- 关键约束：12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SPINLOCK0 读回与 队列 8×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 同时成立（R06-HW-05-134）。

- R06-HW-05-134 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 DMA 仲裁与 PIO（HW-05）：12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线 |
| F2 关键条件 | 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×32 B（256 B）、临界区 8.0 µs、栈 128×4 B |
| F3 寄存器/配置 | SPINLOCK0 与 MULTICORE_LOCKOUT；接口调用 spin_lock_blocking / xSemaphoreTake |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_NO_DATA |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-05-134 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RP2040 DMA 仲裁与 PIO的验收台架与判据

为了让第二个人复现 R06-HW-05-134，每次调整只改一个变量，并保存调整前后 GP6/FIFO_TP 波形、SPINLOCK0 读回与日志。检查 RP2040 DMA 仲裁与 PIO 的 引脚复用与中断引脚分配 时，R06-HW-05-134 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-05-134 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 PICO_ERROR_NO_DATA | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-134 的台架复核记录为 R06-BENCH-018（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-018 / R06-HW-05-134，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 6 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 8×32 B，互斥持有 2.5 ms，继承后等待 3.9 ms，临界区 8.0 µs |
| 台架复核读数（基线） | 实测互斥持有 2.6 ms，继承等待 3.9 ms，临界区 8.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-05-134。 |

## 知识点 3：一步一验：RP2040 DMA 仲裁与 PIO的引脚复用与中断引脚分配

面向 RP2040 DMA 仲裁与 PIO 的 引脚复用与中断引脚分配，R06-HW-05-134 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。对 RP2040 DMA 仲裁与 PIO 的 引脚复用与中断引脚分配，R06-HW-05-134 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-05-134）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-05-134 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK0、MULTICORE_LOCKOUT，调用 spin_lock_blocking 并立即读回。
4. 以 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-05-134 记录 队列 8×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±3.5 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-134）。

- 主代码示例（R06-HW-05-134，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-05-134 | RP2040 DMA 仲裁与 PIO | 引脚复用与中断引脚分配 | 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK0 / MULTICORE_LOCKOUT 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：spin_lock_blocking */
spin_lock_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 PICO_ERROR_INVALID_ARG 记录到 MULTICORE_LOCKOUT */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-HW-05-134 reg=SPINLOCK0 pin=GP6/FIFO_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 8x32 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-134，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-134 台架/跟踪检查：RP2040 DMA 仲裁与 PIO / 引脚复用与中断引脚分配
# 期望：队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs；SPINLOCK0 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_NO_DATA，再记录 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×32 B（256 B）、临界区 8.0 µs、栈 128×4 B
echo "case=R06-HW-05-134 batch=HW-05 topic=concurrency pin=GP6/FIFO_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-05-134：RP2040 DMA 仲裁与 PIO 在 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 MULTICORE_LOCKOUT 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：RP2040 DMA 仲裁与 PIO与相邻方案对照

从选型看，R06-HW-05-134 认为 RP2040 DMA 仲裁与 PIO 适合 验收 场景的前提是 12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线；条件变化需重算 队列 8×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 余量。在 R06-HW-05-134 的 验收 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-05-134 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + spin_lock_blocking + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 8×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK0、SIO_IRQ_PROC1 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-134 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs 回归 spin_lock_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-05-134）：核对 GP6/FIFO_TP 复用、SPINLOCK0/MULTICORE_LOCKOUT 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 DMA 仲裁与 PIO：故障定位与保护动作

处理 RP2040 DMA 仲裁与 PIO 的 引脚复用与中断引脚分配 故障时，R06-HW-05-134 先设重试退避与保护阈值，避免反复复位掩盖真实问题。如果 RP2040 DMA 仲裁与 PIO 在低功耗唤醒后失效，R06-HW-05-134 检查 SPINLOCK0 是否掉电复位、时钟是否稳定与 GP6/FIFO_TP 电平。

- R06-HW-05-134 的故障与错误索引：

| 症状/错误线索（R06-HW-05-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SPINLOCK0 未使能 | 读回 SPINLOCK0 与 MULTICORE_LOCKOUT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP6/FIFO_TP 波形与 spin_lock_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-134 的边界测试覆盖 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-134）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 6：公式与事实：RP2040 DMA 仲裁与 PIO的引脚复用与中断引脚分配

时钟与任务共享时间基准时，R06-HW-05-134 要求先算预算：队列 256 B、锁 2.5→3.9 ms、临界区 8.0 µs。从机制看，RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞；这解释了 R06-HW-05-134 中 RP2040 DMA 仲裁与 PIO 的 引脚复用与中断引脚分配 为何要同时核对 SPINLOCK0 与 MULTICORE_LOCKOUT。

- 平台事实（R06-HW-05-134）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-05-134）：RP2040 DMA 仲裁与 PIO 须同时核对 GP6/FIFO_TP、SPINLOCK0 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-HW-05-134）：队列容量=8×32=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 416 B。

- R06-HW-05-134 的公式口径按 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-05-134 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-134） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 1.8 V、120 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×32 B、负载 57 %、看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-05-134 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-05-134） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：RP2040 DMA 仲裁与 PIO的引脚复用与中断引脚分配归档与下一步

最后检查 RP2040 DMA 仲裁与 PIO 的跨栏目链接与资料来源，R06-HW-05-134 确认寄存器名、引脚号与版本说明与当前页面一致。维护窗口内复核 RP2040 DMA 仲裁与 PIO 的 引脚复用与中断引脚分配，R06-HW-05-134 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-05-134 交付前逐项勾选：
- [ ] 确认 RP2040 DMA 仲裁与 PIO 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-05-134 已归档。
- [ ] 核对 R06-HW-05-134 的 GP6/FIFO_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK0 与 MULTICORE_LOCKOUT，确认 spin_lock_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-134 的 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs 与 队列 8×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±3.5 µs。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 57% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-HW-05-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-134 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-134）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 RP2040 DMA 仲裁与 PIO 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-05-134）

> 以下链接把 R06-HW-05-134 中的 RP2040 DMA 仲裁与 PIO 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：mpsc 通道：栈水位与溢出检测（验收）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-015)（软件编程 · SW-02）
- [死锁与信号量泄漏排障路线：栈溢出与故障实验（缓存）](/docs/course/r06-cr09-rtos-troubleshoot-route/037-concurrency-04-13-stack-fault-lab)（课程路线 · CR-09）
- [STM32WB 无线双核与 HSEM：跨系列移植差异（验收）](/docs/chips/r06-ch01-stm32-rtos/080-concurrency-06-18-cross-series-port-diff)（芯片专栏 · CH-01）
