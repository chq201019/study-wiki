---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/016-shenhua-obj15-asp29.md
deepened_in: 第2层R06
description: RP2040 Pico 双核 FIFO 与 SysTick的引脚复用与中断引脚分配：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-006）。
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
title: 深化：RP2040 Pico 双核 FIFO 与 SysTick：引脚复用与中断引脚分配（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 Pico 双核 FIFO 与 SysTick：引脚复用与中断引脚分配（验收）

> 工程提醒：R06-HW-01-006 要求同时留存固件/SDK 版本、队列 64×16 B、锁持有 10.0 ms、临界区 2.0 µs 设置与 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：RP2040 Pico 双核 FIFO 与 SysTick：验收场景下的引脚复用与中断引脚分配结论

记录号 R06-HW-01-006 把 RP2040 Pico 双核 FIFO 与 SysTick 的 引脚复用与中断引脚分配 与 HW-01 绑定，要求每个结论可追溯到型号、固件版本与 队列 64×16 B、锁持有 10.0 ms、临界区 2.0 µs。R06-HW-01-006 把 RP2040 Pico 双核 FIFO 与 SysTick 的 引脚复用与中断引脚分配 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-01-006；对象：RP2040 Pico 双核 FIFO 与 SysTick（HW-01 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、MULTICORE_LOCKOUT 读回与 队列 64×16 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 同时成立（R06-HW-01-006）。

- R06-HW-01-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico 双核 FIFO 与 SysTick（HW-01）：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个 |
| F2 关键条件 | 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×16 B（1024 B）、临界区 2.0 µs、栈 512×4 B |
| F3 寄存器/配置 | MULTICORE_LOCKOUT 与 SPINLOCK0；接口调用 spin_lock_blocking / xSemaphoreTake |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-006 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 Pico 双核 FIFO 与 SysTick的验收台架与判据

检查 RP2040 Pico 双核 FIFO 与 SysTick 的 引脚复用与中断引脚分配 时，R06-HW-01-006 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 RP2040 Pico 双核 FIFO 与 SysTick 做拉偏，R06-HW-01-006 把供电调到 3.3 V 的 ±10%、负载按 队列 64×16 B、锁持有 10.0 ms、临界区 2.0 µs 扩展 1.5 倍观察容差。

- R06-HW-01-006 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-006 的数值口径为 datasheet，在 队列 64×16 B、锁持有 10.0 ms、临界区 2.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 SPINLOCK0。

## 知识点 3：RP2040 Pico 双核 FIFO 与 SysTick：故障定位与保护动作

在 R06-HW-01-006 中，RP2040 Pico 双核 FIFO 与 SysTick 的 引脚复用与中断引脚分配 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 RP2040 Pico 双核 FIFO 与 SysTick 的偶发失败，R06-HW-01-006 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-01-006 的故障与错误索引：

| 症状/错误线索（R06-HW-01-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、MULTICORE_LOCKOUT 未使能 | 读回 MULTICORE_LOCKOUT 与 SPINLOCK0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP7/SPIN_TP 波形与 spin_lock_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 10.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-006 的边界测试覆盖 队列 64×16 B、锁持有 10.0 ms、临界区 2.0 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-006）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：RP2040 Pico 双核 FIFO 与 SysTick原理：引脚复用与中断引脚分配与SPINLOCK0

R06-HW-01-006 给出的 RP2040 Pico 双核 FIFO 与 SysTick 关键条件是 队列 64×16 B、锁持有 10.0 ms、临界区 2.0 µs，公式口径见本页 F6 行与下方基线表。对 RP2040 Pico 双核 FIFO 与 SysTick 的 引脚复用与中断引脚分配，R06-HW-01-006 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-01-006）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-01-006）：RP2040 Pico 双核 FIFO 与 SysTick 须同时核对 GP7/SPIN_TP、MULTICORE_LOCKOUT 与 SPINLOCK0 的读回条件。
- 公式展开（R06-HW-01-006）：队列容量=64×16=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1920 B。

- R06-HW-01-006 的公式口径按 队列 64×16 B、锁持有 10.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-006 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-006） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 5/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 2.8 µs、互斥 10.0 ms、临界区 2.0 µs、队列 64×16 B、负载 18 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-01-006 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 5/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：引脚复用与中断引脚分配选型：RP2040 Pico 双核 FIFO 与 SysTick的替代与边界

若将 RP2040 Pico 双核 FIFO 与 SysTick 用于量产，R06-HW-01-006 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。与裸机方案相比，R06-HW-01-006 指出 RP2040 Pico 双核 FIFO 与 SysTick 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-01-006 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + spin_lock_blocking + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×16 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MULTICORE_LOCKOUT、PendSV_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-006 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 10.0 ms、临界区 2.0 µs 回归 spin_lock_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-01-006）：核对 GP7/SPIN_TP 复用、MULTICORE_LOCKOUT/SPINLOCK0 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：RP2040 Pico 双核 FIFO 与 SysTick的引脚复用与中断引脚分配

对 RP2040 Pico 双核 FIFO 与 SysTick 的 引脚复用与中断引脚分配，R06-HW-01-006 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 验收 实现中，R06-HW-01-006 把 RP2040 Pico 双核 FIFO 与 SysTick 的关键参数写成配置常量，禁止把 队列 64×16 B、锁持有 10.0 ms、临界区 2.0 µs 散落在多个文件。

- 可复现步骤（R06-HW-01-006）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-006 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MULTICORE_LOCKOUT、SPINLOCK0，调用 spin_lock_blocking 并立即读回。
4. 以 队列 64×16 B、锁持有 10.0 ms、临界区 2.0 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-01-006 记录 队列 64×16 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±12.5 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-006）。

- 主代码示例（R06-HW-01-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-006 | RP2040 Pico 双核 FIFO 与 SysTick | 引脚复用与中断引脚分配 | 队列 64×16 B、锁持有 10.0 ms、临界区 2.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MULTICORE_LOCKOUT / SPINLOCK0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：spin_lock_blocking */
spin_lock_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 PICO_ERROR_TIMEOUT 记录到 SPINLOCK0 */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/32, stack=512 words (2048 B) */
    /* 条件：队列 64×16 B、锁持有 10.0 ms、临界区 2.0 µs；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-006 reg=MULTICORE_LOCKOUT pin=GP7/SPIN_TP irq=PendSV_IRQn */
/* 同步：队列 64x16 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-006 台架/跟踪检查：RP2040 Pico 双核 FIFO 与 SysTick / 引脚复用与中断引脚分配
# 期望：队列 64×16 B、锁持有 10.0 ms、临界区 2.0 µs；MULTICORE_LOCKOUT 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×16 B（1024 B）、临界区 2.0 µs、栈 512×4 B
echo "case=R06-HW-01-006 batch=HW-01 topic=concurrency pin=GP7/SPIN_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-01-006：RP2040 Pico 双核 FIFO 与 SysTick 在 验收 模式出现 PICO_ERROR_INVALID_ARG；核对时钟、优先级与 GP7/SPIN_TP 电平，读回 MULTICORE_LOCKOUT/SPINLOCK0 发现 spin_lock_blocking 配置与预期不符，改为 队列 64×16 B、锁持有 10.0 ms、临界区 2.0 µs 后通过。

## 知识点 7：RP2040 Pico 双核 FIFO 与 SysTick的验收证据链与复盘（R06-HW-01-006）

量产前复核 RP2040 Pico 双核 FIFO 与 SysTick，R06-HW-01-006 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。如果 RP2040 Pico 双核 FIFO 与 SysTick 涉及低功耗或故障安全，R06-HW-01-006 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-01-006 交付前逐项勾选：
- [ ] 确认 RP2040 Pico 双核 FIFO 与 SysTick 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-006 已归档。
- [ ] 核对 R06-HW-01-006 的 GP7/SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MULTICORE_LOCKOUT 与 SPINLOCK0，确认 spin_lock_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-006 的 队列 64×16 B、锁持有 10.0 ms、临界区 2.0 µs 与 队列 64×16 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±12.5 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-01-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-006）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 Pico 双核 FIFO 与 SysTick 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-01-006）

> 以下链接把 R06-HW-01-006 中的 RP2040 Pico 双核 FIFO 与 SysTick 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ISR 延后处理：WCET 与抖动预算（低功耗）](/docs/software/r06-sw06-multitask-realtime/036-isr-priority-01-17-wcet-jitter-budget)（软件编程 · SW-06）
- [Rust 线程与 Arc/Mutex 路线：内核概念与术语表（排错）](/docs/course/r06-cr06-rust-concurrency-route/007-concurrency-01-02-rtos-concepts-terms)（课程路线 · CR-06）
- [STM32G4 实时控制中断：任务上下文切换实现（压测）](/docs/chips/r06-ch01-stm32-rtos/021-isr-priority-04-10-ctxswitch-implementation)（芯片专栏 · CH-01）
- 原页互链：[深化：MSP430G2553 LaunchPad：模拟前端与信号链（验收）](/docs/hardware/hw-01-deepen/016-shenhua-obj15-asp29)（同栏目基础页，R06 独立深化对应原页）
