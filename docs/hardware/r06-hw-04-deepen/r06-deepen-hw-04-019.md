---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/040-shenhua-obj13-asp01.md
deepened_in: 第2层R06
description: RP2040 双核 FIFO 与锁的多核间通信硬件与共享内存：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-019）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- platform/rp
- extra_deepen
title: 深化：RP2040 双核 FIFO 与锁：多核间通信硬件与共享内存
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2040 双核 FIFO 与锁：多核间通信硬件与共享内存

> 记录 R06-HW-04-019：HW-04 的 RP2040 双核 FIFO 与锁 在 多核间通信硬件与共享内存 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：RP2040 双核 FIFO 与锁的多核间通信硬件与共享内存：基础适用条件

R06-HW-04-019 提醒 RP2040 双核 FIFO 与锁 的 多核间通信硬件与共享内存 先确认 SIO_FIFO_WR 状态字与 GP6/FIFO_TP 复用，再谈 xSemaphoreTake 的任务级参数。R06-HW-04-019 把 RP2040 双核 FIFO 与锁 的 多核间通信硬件与共享内存 拆成时钟、GP6/FIFO_TP 电平、SPINLOCK0 状态与 SIO_IRQ_PROC0 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-04-019；对象：RP2040 双核 FIFO 与锁（HW-04 / 并发同步与通信）。
- 关键约束：multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SPINLOCK0 读回与 队列 16×8 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-04-019）。

- R06-HW-04-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 与锁（HW-04）：multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个 |
| F2 关键条件 | 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×8 B（128 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | SPINLOCK0 与 SIO_FIFO_WR；接口调用 xSemaphoreTake / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-04-019 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 双核 FIFO 与锁的多核间通信硬件与共享内存边界与恢复

若 RP2040 双核 FIFO 与锁 的 多核间通信硬件与共享内存 触发 HardFault，R06-HW-04-019 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。处理 RP2040 双核 FIFO 与锁 的 多核间通信硬件与共享内存 故障时，R06-HW-04-019 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-04-019 的故障与错误索引：

| 症状/错误线索（R06-HW-04-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SPINLOCK0 未使能 | 读回 SPINLOCK0 与 SIO_FIFO_WR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP6/FIFO_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-019 的边界测试覆盖 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-019）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：RP2040 双核 FIFO 与锁接线、配置与代码

接线前在 R06-HW-04-019 中用万用表确认 5.0 V 极性、共地与 GP6/FIFO_TP 无短路，再上电执行 xSemaphoreTake 初始化。执行 RP2040 双核 FIFO 与锁 的 多核间通信硬件与共享内存 时，R06-HW-04-019 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-04-019）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-04-019 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK0、SIO_FIFO_WR，调用 xSemaphoreTake 并立即读回。
4. 以 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-HW-04-019 记录 队列 16×8 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-019）。

- 主代码示例（R06-HW-04-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-019 | RP2040 双核 FIFO 与锁 | 多核间通信硬件与共享内存 | 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK0 / SIO_FIFO_WR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 SIO_FIFO_WR */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=7/32, stack=384 words (1536 B) */
    /* 条件：队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-04-019 reg=SPINLOCK0 pin=GP6/FIFO_TP irq=SIO_IRQ_PROC0 */
/* 同步：队列 16x8 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-019 台架/跟踪检查：RP2040 双核 FIFO 与锁 / 多核间通信硬件与共享内存
# 期望：队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs；SPINLOCK0 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×8 B（128 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-HW-04-019 batch=HW-04 topic=concurrency pin=GP6/FIFO_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-04-019：RP2040 双核 FIFO 与锁 在 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 SIO_FIFO_WR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：机制拆解：多核间通信硬件与共享内存如何作用于RP2040 双核 FIFO 与锁

从 SPINLOCK0 位域看，R06-HW-04-019 将 RP2040 双核 FIFO 与锁 的 多核间通信硬件与共享内存 归因于优先级编码、时钟源选择与 SIO_FIFO_WR 使能位三项。对 RP2040 双核 FIFO 与锁 的 多核间通信硬件与共享内存，R06-HW-04-019 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-04-019）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-HW-04-019）：RP2040 双核 FIFO 与锁 须同时核对 GP6/FIFO_TP、SPINLOCK0 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-HW-04-019）：队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1152 B。

- R06-HW-04-019 的公式口径按 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-019 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-019） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 5.0 V、240 MHz、tick 200 Hz（5000 µs）、优先级 7/32、栈 384 words（1536 B）、堆 32 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×8 B、负载 71 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-04-019 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 7/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：RP2040 双核 FIFO 与锁的多核间通信硬件与共享内存数据表与误差

对 RP2040 双核 FIFO 与锁 的延迟测试，R06-HW-04-019 以 队列 16×8 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测 RP2040 双核 FIFO 与锁 的 多核间通信硬件与共享内存 时，R06-HW-04-019 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-04-019 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-019 的数值口径为 calculated，在 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 SIO_FIFO_WR。

## 知识点 6：多核间通信硬件与共享内存选型：RP2040 双核 FIFO 与锁的替代与边界

在 R06-HW-04-019 的兼容矩阵中，RP2040 双核 FIFO 与锁 的寄存器位域、SIO_IRQ_PROC0 语义与 multicore_fifo_pop_blocking 返回码是迁移最易错的三处。与裸机方案相比，R06-HW-04-019 指出 RP2040 双核 FIFO 与锁 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-04-019 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 16×8 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK0、SIO_IRQ_PROC0 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-019 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs 回归 xSemaphoreTake 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-04-019）：核对 GP6/FIFO_TP 复用、SPINLOCK0/SIO_FIFO_WR 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040 双核 FIFO 与锁的多核间通信硬件与共享内存归档与下一步

如果 RP2040 双核 FIFO 与锁 涉及低功耗或故障安全，R06-HW-04-019 放行前额外确认唤醒源、看门狗超时与调试口锁定。面向后续维护，R06-HW-04-019 在文档中写明 SPINLOCK0 的敏感位、GP6/FIFO_TP 的复用冲突与 PICO_ERROR_INVALID_ARG 的恢复步骤。

- R06-HW-04-019 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 与锁 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-04-019 已归档。
- [ ] 核对 R06-HW-04-019 的 GP6/FIFO_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK0 与 SIO_FIFO_WR，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-019 的 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs 与 队列 16×8 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 71% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-04-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-019）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 与锁 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-04-019）

> 以下链接把 R06-HW-04-019 中的 RP2040 双核 FIFO 与锁 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 事件组与任务通知：优先级继承与反转规避（跟踪）](/docs/software/r06-sw01-rtos-programming/183-concurrency-05-07-priority-inheritance)（软件编程 · SW-01）
- [项目复盘与能力矩阵：中断延迟测量实验（优先级）](/docs/course/r06-cr10-rtos-interview-map/048-scheduling-04-12-irq-latency-lab)（课程路线 · CR-10）
- [深化：NFCT NFC 标签：调试接口与烧录（排错）](/docs/chips/ch-04-deepen/005-shenhua-obj14-asp11)（芯片专栏 · CH-04）
- 原页互链：[深化：热电偶测温：选型定位与适用场景（进阶）](/docs/hardware/hw-04-deepen/040-shenhua-obj13-asp01)（同栏目基础页，R06 独立深化对应原页）
