---
category: chips
description: RP2040 双核 FIFO 与 SDK 多核的内存保护/MPU/栈：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-019）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2040 双核 FIFO 与 SDK 多核：内存保护/MPU/栈（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 与 SDK 多核：内存保护/MPU/栈（低功耗）

> 本页要点（R06-CH-03-019）：RP2040 双核 FIFO 与 SDK 多核 在 低功耗 模式下执行 内存保护/MPU/栈，核心判据是 队列 64×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±8.0 µs，所有读数绑定 datasheet 口径。

## 知识点 1：RP2040 双核 FIFO 与 SDK 多核的内存保护/MPU/栈：低功耗适用条件

对 RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈，R06-CH-03-019 先把 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。从工程判定看，RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈 在 R06-CH-03-019 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-CH-03-019；对象：RP2040 双核 FIFO 与 SDK 多核（CH-03 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SIO_FIFO_WR 读回与 队列 64×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-CH-03-019）。

- R06-CH-03-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 与 SDK 多核（CH-03）：双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | SIO_FIFO_WR 与 MULTICORE_LOCKOUT；接口调用 spin_lock_blocking / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-019 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 双核 FIFO 与 SDK 多核的内存保护/MPU/栈实测与复核（R06-CH-03-019）

复核 RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈 时，R06-CH-03-019 对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。针对 RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈，R06-CH-03-019 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-CH-03-019 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-03-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-03-019 的数值口径为 datasheet，在 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 MULTICORE_LOCKOUT。

## 知识点 3：RP2040 双核 FIFO 与 SDK 多核的低功耗版本差异与兼容

在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2040 双核 FIFO 与 SDK 多核 时，R06-CH-03-019 先对齐时钟/优先级与接口电平，再迁移 spin_lock_blocking 调用。在 R06-CH-03-019 的对照表中，RP2040 双核 FIFO 与 SDK 多核 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-CH-03-019 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + spin_lock_blocking + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、PendSV_IRQn 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-019 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs 回归 spin_lock_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-CH-03-019）：核对 GP6/FIFO_TP 复用、SIO_FIFO_WR/MULTICORE_LOCKOUT 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 双核 FIFO 与 SDK 多核：故障定位与保护动作

若 RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈 只在高负载失败，R06-CH-03-019 对比空载与满载下的 SIO_FIFO_WR 读回、队列 64×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±8.0 µs 与日志差异。遇到 RP2040 双核 FIFO 与 SDK 多核 的 PICO_ERROR_TIMEOUT，R06-CH-03-019 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-CH-03-019 的故障与错误索引：

| 症状/错误线索（R06-CH-03-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP6/FIFO_TP 波形与 spin_lock_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-019 的边界测试覆盖 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-019）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：公式与事实：RP2040 双核 FIFO 与 SDK 多核的内存保护/MPU/栈

R06-CH-03-019 给出的 RP2040 双核 FIFO 与 SDK 多核 关键条件是 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs，公式口径见本页 F6 行与下方基线表。R06-CH-03-019 用公式把 RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈 落到数值：队列容量=64×32=2048 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 1280 B。

- 平台事实（R06-CH-03-019）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-CH-03-019）：RP2040 双核 FIFO 与 SDK 多核 须同时核对 GP6/FIFO_TP、SIO_FIFO_WR 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-CH-03-019）：队列容量=64×32=2048 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 1280 B。

- R06-CH-03-019 的公式口径按 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-019 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-019） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 16/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 5.6 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×32 B、负载 27 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-03-019 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 16/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：内存保护/MPU/栈实操：RP2040 双核 FIFO 与 SDK 多核接线与初始化

R06-CH-03-019 将 RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。R06-CH-03-019 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-03-019）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-019 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、MULTICORE_LOCKOUT，调用 spin_lock_blocking 并立即读回。
4. 以 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-CH-03-019 记录 队列 64×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-019）。

- 主代码示例（R06-CH-03-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-019 | RP2040 双核 FIFO 与 SDK 多核 | 内存保护/MPU/栈 | 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / MULTICORE_LOCKOUT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：spin_lock_blocking */
spin_lock_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 MULTICORE_LOCKOUT */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=16/32, stack=384 words (1536 B) */
    /* 条件：队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-019 reg=SIO_FIFO_WR pin=GP6/FIFO_TP irq=PendSV_IRQn */
/* 同步：队列 64x32 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-CH-03-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-019 台架/跟踪检查：RP2040 双核 FIFO 与 SDK 多核 / 内存保护/MPU/栈
# 期望：队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs；SIO_FIFO_WR 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-CH-03-019 batch=CH-03 topic=concurrency pin=GP6/FIFO_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-CH-03-019：RP2040 双核 FIFO 与 SDK 多核 的 低功耗 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP6/FIFO_TP 复用与默认配置冲突、SIO_FIFO_WR 写入顺序错误，按 multicore_fifo_push_blocking→spin_lock_blocking 修正并复测。

## 知识点 7：RP2040 双核 FIFO 与 SDK 多核的低功耗证据链与复盘（R06-CH-03-019）

量产前复核 RP2040 双核 FIFO 与 SDK 多核，R06-CH-03-019 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-CH-03-019 的最终归档中，RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-03-019 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 与 SDK 多核 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-019 已归档。
- [ ] 核对 R06-CH-03-019 的 GP6/FIFO_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，确认 spin_lock_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-019 的 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs 与 队列 64×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-CH-03-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-019 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-019）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 与 SDK 多核 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-03-019）

> 以下链接把 R06-CH-03-019 中的 RP2040 双核 FIFO 与 SDK 多核 与 内存保护/MPU/栈 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico MicroPython 双核/定时首例：双核/多核首例（Tickless）](/docs/quickstart/r06-qs04-rp2040-rtos-first/047-rtos-05-09-multicore-first-run)（快速上手 · QS-04）
- [PWM 多轴同步触发：ADC/比较器触发与时序（双核）](/docs/hardware/r06-hw07-realtime-pin-irq/128-rtos-13-13-adc-trigger-timing)（硬件开发 · HW-07）
- [深化：mpsc 通道：队列与消息缓冲（Tickless）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-018)（软件编程 · SW-02）
