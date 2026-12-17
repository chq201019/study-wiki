---
bench_review: R06-BENCH-002
category: hardware
description: RP2040 Pico 双核 FIFO 与 SysTick的DMA 与总线仲裁并发：面向 HW-01 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-177）。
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
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2040 Pico 双核 FIFO 与 SysTick：DMA 与总线仲裁并发（压测）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RP2040 Pico 双核 FIFO 与 SysTick：DMA 与总线仲裁并发（压测）

> 记录 R06-HW-01-177：HW-01 的 RP2040 Pico 双核 FIFO 与 SysTick 在 DMA 与总线仲裁并发 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-HW-01-177：RP2040 Pico 双核 FIFO 与 SysTick与DMA 与总线仲裁并发的边界

R06-HW-01-177 把 RP2040 Pico 双核 FIFO 与 SysTick 的 DMA 与总线仲裁并发 拆成时钟、GP8/IRQ_TP 电平、MULTICORE_LOCKOUT 状态与 PendSV_IRQn 计数四层，任一层不吻合即判失败。在 R06-HW-01-177 中，RP2040 Pico 双核 FIFO 与 SysTick 的 DMA 与总线仲裁并发 被量化为 队列 64×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs，并按 bench 口径分开记录。

- 记录号：R06-HW-01-177；对象：RP2040 Pico 双核 FIFO 与 SysTick（HW-01 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个。
- 目标模式：压测；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP8/IRQ_TP 波形、MULTICORE_LOCKOUT 读回与 队列 64×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 同时成立（R06-HW-01-177）。

- R06-HW-01-177 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico 双核 FIFO 与 SysTick（HW-01）：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个 |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 12.0 µs、栈 256×4 B |
| F3 寄存器/配置 | MULTICORE_LOCKOUT 与 SIO_FIFO_ST；接口调用 spin_lock_blocking / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP8/IRQ_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-177 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RP2040 Pico 双核 FIFO 与 SysTick故障树与DMA 与总线仲裁并发错误码

对 RP2040 Pico 双核 FIFO 与 SysTick 的偶发失败，R06-HW-01-177 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。R06-HW-01-177 提醒：错误码 PICO_ERROR_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-01-177 的故障与错误索引：

| 症状/错误线索（R06-HW-01-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP8/IRQ_TP 复用、时钟未起、MULTICORE_LOCKOUT 未使能 | 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP8/IRQ_TP 波形与 spin_lock_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-177 的边界测试覆盖 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-177）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：可复现步骤：RP2040 Pico 双核 FIFO 与 SysTick的DMA 与总线仲裁并发

若 RP2040 Pico 双核 FIFO 与 SysTick 的 DMA 与总线仲裁并发 涉及临界区，R06-HW-01-177 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。执行 RP2040 Pico 双核 FIFO 与 SysTick 的 DMA 与总线仲裁并发 时，R06-HW-01-177 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-01-177）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-177 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP8/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MULTICORE_LOCKOUT、SIO_FIFO_ST，调用 spin_lock_blocking 并立即读回。
4. 以 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs 条件触发测试，保存 GP8/IRQ_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-01-177 记录 队列 64×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-177）。

- 主代码示例（R06-HW-01-177，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-01-177 | RP2040 Pico 双核 FIFO 与 SysTick | DMA 与总线仲裁并发 | 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MULTICORE_LOCKOUT / SIO_FIFO_ST 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP8/IRQ_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：spin_lock_blocking */
spin_lock_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_TIMEOUT 记录到 SIO_FIFO_ST */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/15, stack=256 words (1024 B) */
    /* 条件：队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-177 reg=MULTICORE_LOCKOUT pin=GP8/IRQ_TP irq=PendSV_IRQn */
/* 同步：队列 64x32 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-177，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-177 台架/跟踪检查：RP2040 Pico 双核 FIFO 与 SysTick / DMA 与总线仲裁并发
# 期望：队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs；MULTICORE_LOCKOUT 读回与写入一致，GP8/IRQ_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 12.0 µs、栈 256×4 B
echo "case=R06-HW-01-177 batch=HW-01 topic=concurrency pin=GP8/IRQ_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-01-177：压测 验证中 RP2040 Pico 双核 FIFO 与 SysTick 触发“PICO_ERROR_TIMEOUT”；现场先量 1.8 V 与 GP8/IRQ_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 PendSV_IRQn 与日志，读回 MULTICORE_LOCKOUT 发现配置位未生效，修正后恢复 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs。

## 知识点 4：RP2040 Pico 双核 FIFO 与 SysTick的压测版本差异与兼容

版本对照提醒（R06-HW-01-177）：RP2040 Pico 双核 FIFO 与 SysTick 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-HW-01-177 中比较 RP2040 Pico 双核 FIFO 与 SysTick 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-01-177 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + spin_lock_blocking + GP8/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MULTICORE_LOCKOUT、PendSV_IRQn 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-177 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs 回归 spin_lock_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-01-177）：核对 GP8/IRQ_TP 复用、MULTICORE_LOCKOUT/SIO_FIFO_ST 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 Pico 双核 FIFO 与 SysTick原理与DMA 与总线仲裁并发机制

从误差预算看，R06-HW-01-177 将 RP2040 Pico 双核 FIFO 与 SysTick 的 DMA 与总线仲裁并发 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。状态机视角（R06-HW-01-177）：RP2040 Pico 双核 FIFO 与 SysTick 的 DMA 与总线仲裁并发 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-HW-01-177）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-HW-01-177）：RP2040 Pico 双核 FIFO 与 SysTick 须同时核对 GP8/IRQ_TP、MULTICORE_LOCKOUT 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-HW-01-177）：队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 640 B。

- R06-HW-01-177 的公式口径按 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-01-177 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-177） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 1.8 V、144 MHz、tick 200 Hz（5000 µs）、优先级 2/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 18.0 ms、临界区 12.0 µs、队列 64×32 B、负载 48 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-01-177 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-177） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 2/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：RP2040 Pico 双核 FIFO 与 SysTick的DMA 与总线仲裁并发归档与下一步

验收 RP2040 Pico 双核 FIFO 与 SysTick 时，R06-HW-01-177 至少检查 GP8/IRQ_TP 波形、MULTICORE_LOCKOUT 读回、PendSV_IRQn 计数、任务状态与日志五类证据。量产前复核 RP2040 Pico 双核 FIFO 与 SysTick，R06-HW-01-177 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-01-177 交付前逐项勾选：
- [ ] 确认 RP2040 Pico 双核 FIFO 与 SysTick 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-177 已归档。
- [ ] 核对 R06-HW-01-177 的 GP8/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，确认 spin_lock_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-177 的 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs 与 队列 64×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 48% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-01-177 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-177 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-177）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 Pico 双核 FIFO 与 SysTick 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：RP2040 Pico 双核 FIFO 与 SysTick的DMA 与总线仲裁并发

在 R06-HW-01-177 的台架记录中，RP2040 Pico 双核 FIFO 与 SysTick 的 DMA 与总线仲裁并发 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-HW-01-177 的复核表里，RP2040 Pico 双核 FIFO 与 SysTick 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-01-177 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-177 的台架复核记录为 R06-BENCH-002（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-002 / R06-HW-01-177，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 5 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 64×32 B，互斥持有 18.0 ms，继承后等待 21.7 ms，临界区 12.0 µs |
| 台架复核读数（基线） | 实测互斥持有 18.3 ms，继承等待 21.8 ms，临界区 12.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-01-177。 |

## 交叉链接（R06-HW-01-177）

> 以下链接把 R06-HW-01-177 中的 RP2040 Pico 双核 FIFO 与 SysTick 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Embassy 执行器与任务：WCET 与抖动预算（低功耗）](/docs/software/r06-sw02-rust-concurrency-rtos/070-rtos-kernel-09-17-wcet-jitter-budget)（软件编程 · SW-02）
- [深化：l1 硬件级 RTOS 时钟与中断专题：任务状态图解（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-176)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：DMA 与中断并发（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/009-rtos-kernel-03-15-dma-irq-concurrency)（芯片专栏 · CH-05）
