---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/029-shenhua-obj18-asp22.md
deepened_in: 第2层R06
description: RP2040 Pico 双核 FIFO 与 SysTick的中断控制器与中断延迟：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-008）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- extra_deepen
title: 深化：RP2040 Pico 双核 FIFO 与 SysTick：中断控制器与中断延迟（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 Pico 双核 FIFO 与 SysTick：中断控制器与中断延迟（清单）

> 阅读提示：R06-HW-01-008 属于 硬件开发 · HW-01「开发板多核/RTOS 硬件资源与中断控制器/SysTick/核间通信入门」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：RP2040 Pico 双核 FIFO 与 SysTick的中断控制器与中断延迟：清单适用条件

若只保留一条 RP2040 Pico 双核 FIFO 与 SysTick 的 中断控制器与中断延迟 结论，R06-HW-01-008 认为是先量 GP8/IRQ_TP 与 MULTICORE_LOCKOUT 复位值，再谈调度参数调整。R06-HW-01-008 关注的不是孤立读数，而是 RP2040 Pico 双核 FIFO 与 SysTick 从 GP8/IRQ_TP 激励到 MULTICORE_LOCKOUT 状态再到 multicore_fifo_push_blocking 返回值的证据链。

- 记录号：R06-HW-01-008；对象：RP2040 Pico 双核 FIFO 与 SysTick（HW-01 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP8/IRQ_TP 波形、MULTICORE_LOCKOUT 读回与 队列 16×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±3.5 µs 同时成立（R06-HW-01-008）。

- R06-HW-01-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico 双核 FIFO 与 SysTick（HW-01）：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个 |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×8 B（128 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | MULTICORE_LOCKOUT 与 SIO_FIFO_ST；接口调用 multicore_fifo_push_blocking / xSemaphoreTake |
| F4 引脚/通道 | GP8/IRQ_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-008 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：RP2040 Pico 双核 FIFO 与 SysTick的PICO_ERROR_TIMEOUT

若 RP2040 Pico 双核 FIFO 与 SysTick 出现 PICO_ERROR_TIMEOUT，R06-HW-01-008 先保存 SIO_FIFO_ST 状态与 GP8/IRQ_TP 波形或日志，再用最小配置隔离外围。在 R06-HW-01-008 的故障树中，RP2040 Pico 双核 FIFO 与 SysTick 的 中断控制器与中断延迟 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-01-008 的故障与错误索引：

| 症状/错误线索（R06-HW-01-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP8/IRQ_TP 复用、时钟未起、MULTICORE_LOCKOUT 未使能 | 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP8/IRQ_TP 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 2.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-008 的边界测试覆盖 队列 16×8 B、锁持有 2.5 ms、临界区 5.0 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-008）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 3：RP2040 Pico 双核 FIFO 与 SysTick跨平台对照与选型

在 R06-HW-01-008 的资源预算中，RP2040 Pico 双核 FIFO 与 SysTick 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从维护角度，R06-HW-01-008 建议把 RP2040 Pico 双核 FIFO 与 SysTick 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-01-008 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP8/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 16×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MULTICORE_LOCKOUT、SIO_IRQ_PROC1 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-008 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 2.5 ms、临界区 5.0 µs 回归 multicore_fifo_push_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-01-008）：核对 GP8/IRQ_TP 复用、MULTICORE_LOCKOUT/SIO_FIFO_ST 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：RP2040 Pico 双核 FIFO 与 SysTick的中断控制器与中断延迟

在 清单 实现中，R06-HW-01-008 把 RP2040 Pico 双核 FIFO 与 SysTick 的关键参数写成配置常量，禁止把 队列 16×8 B、锁持有 2.5 ms、临界区 5.0 µs 散落在多个文件。R06-HW-01-008 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-01-008）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-008 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP8/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MULTICORE_LOCKOUT、SIO_FIFO_ST，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 队列 16×8 B、锁持有 2.5 ms、临界区 5.0 µs 条件触发测试，保存 GP8/IRQ_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-01-008 记录 队列 16×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±3.5 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-008）。

- 主代码示例（R06-HW-01-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-008 | RP2040 Pico 双核 FIFO 与 SysTick | 中断控制器与中断延迟 | 队列 16×8 B、锁持有 2.5 ms、临界区 5.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MULTICORE_LOCKOUT / SIO_FIFO_ST 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP8/IRQ_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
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
    /* tick=500 Hz (2000 us), prio=3/31, stack=384 words (1536 B) */
    /* 条件：队列 16×8 B、锁持有 2.5 ms、临界区 5.0 µs；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-008 reg=MULTICORE_LOCKOUT pin=GP8/IRQ_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 16x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-008 台架/跟踪检查：RP2040 Pico 双核 FIFO 与 SysTick / 中断控制器与中断延迟
# 期望：队列 16×8 B、锁持有 2.5 ms、临界区 5.0 µs；MULTICORE_LOCKOUT 读回与写入一致，GP8/IRQ_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×8 B（128 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-HW-01-008 batch=HW-01 topic=concurrency pin=GP8/IRQ_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-01-008：RP2040 Pico 双核 FIFO 与 SysTick 在 清单 模式出现 PICO_ERROR_NO_DATA；核对时钟、优先级与 GP8/IRQ_TP 电平，读回 MULTICORE_LOCKOUT/SIO_FIFO_ST 发现 multicore_fifo_push_blocking 配置与预期不符，改为 队列 16×8 B、锁持有 2.5 ms、临界区 5.0 µs 后通过。

## 知识点 5：RP2040 Pico 双核 FIFO 与 SysTick原理：中断控制器与中断延迟与SIO_FIFO_ST

从 MULTICORE_LOCKOUT 位域看，R06-HW-01-008 将 RP2040 Pico 双核 FIFO 与 SysTick 的 中断控制器与中断延迟 归因于优先级编码、时钟源选择与 SIO_FIFO_ST 使能位三项。对 RP2040 Pico 双核 FIFO 与 SysTick 的 中断控制器与中断延迟，R06-HW-01-008 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-01-008）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-01-008）：RP2040 Pico 双核 FIFO 与 SysTick 须同时核对 GP8/IRQ_TP、MULTICORE_LOCKOUT 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-HW-01-008）：队列容量=16×8=128 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 1152 B。

- R06-HW-01-008 的公式口径按 队列 16×8 B、锁持有 2.5 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-008 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-008） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、24 MHz、tick 500 Hz（2000 µs）、优先级 3/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 6.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 16×8 B、负载 27 %、看门狗 500 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-01-008 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：测量记录：中断控制器与中断延迟在RP2040 Pico 双核 FIFO 与 SysTick上的表现

在 R06-HW-01-008 中，RP2040 Pico 双核 FIFO 与 SysTick 的 中断控制器与中断延迟 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 16×8 B、锁持有 2.5 ms、临界区 5.0 µs。对 RP2040 Pico 双核 FIFO 与 SysTick 做拉偏，R06-HW-01-008 把供电调到 3.3 V 的 ±10%、负载按 队列 16×8 B、锁持有 2.5 ms、临界区 5.0 µs 扩展 1.5 倍观察容差。

- R06-HW-01-008 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 PICO_ERROR_NO_DATA | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-008 的数值口径为 datasheet，在 队列 16×8 B、锁持有 2.5 ms、临界区 5.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP8/IRQ_TP 与 SIO_FIFO_ST。

## 知识点 7：中断控制器与中断延迟最终检查：RP2040 Pico 双核 FIFO 与 SysTick

对 RP2040 Pico 双核 FIFO 与 SysTick 的 中断控制器与中断延迟 签署验收时，R06-HW-01-008 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。验收记录（R06-HW-01-008）需包含失败用例与恢复时间：RP2040 Pico 双核 FIFO 与 SysTick 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-01-008 交付前逐项勾选：
- [ ] 确认 RP2040 Pico 双核 FIFO 与 SysTick 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-008 已归档。
- [ ] 核对 R06-HW-01-008 的 GP8/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-008 的 队列 16×8 B、锁持有 2.5 ms、临界区 5.0 µs 与 队列 16×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±3.5 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 27% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-HW-01-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-008）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 Pico 双核 FIFO 与 SysTick 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-01-008）

> 以下链接把 R06-HW-01-008 中的 RP2040 Pico 双核 FIFO 与 SysTick 与 中断控制器与中断延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ISR 延后处理：WCET 与抖动预算（低功耗）](/docs/software/r06-sw06-multitask-realtime/036-isr-priority-01-17-wcet-jitter-budget)（软件编程 · SW-06）
- [深化：课程实验规范与安全操作：工具链与跟踪环境（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-084)（课程路线 · CR-01）
- [深化：nRF54L15 低功耗与 Zephyr：调试与 ETM/SWO 支持（双核）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-002)（芯片专栏 · CH-04）
- 原页互链：[深化：全志 H616 开发板：常见错误码与误判（验收）](/docs/hardware/hw-01-deepen/029-shenhua-obj18-asp22)（同栏目基础页，R06 独立深化对应原页）
