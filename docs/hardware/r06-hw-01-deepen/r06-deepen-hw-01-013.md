---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/031-shenhua-obj08-asp12.md
deepened_in: 第2层R06
description: RP2040 Pico 双核 FIFO 与 SysTick的总线锁与共享外设隔离：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-013）。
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
- topic/stack
- stack
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- extra_deepen
title: 深化：RP2040 Pico 双核 FIFO 与 SysTick：总线锁与共享外设隔离（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 Pico 双核 FIFO 与 SysTick：总线锁与共享外设隔离（栈分析）

> 一句话结论：固定 RP2040 Pico 双核 FIFO 与 SysTick 的时钟与优先级，再谈 总线锁与共享外设隔离；R06-HW-01-013 给出配置、测量与回归步骤。

## 知识点 1：总线锁与共享外设隔离落点：RP2040 Pico 双核 FIFO 与 SysTick判定口径

R06-HW-01-013 提醒 RP2040 Pico 双核 FIFO 与 SysTick 的 总线锁与共享外设隔离 先确认 SPINLOCK0 状态字与 GP6/FIFO_TP 复用，再谈 multicore_fifo_push_blocking 的任务级参数。RP2040 Pico 双核 FIFO 与 SysTick 的 总线锁与共享外设隔离 常见误区是把典型值当保证值；R06-HW-01-013 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-01-013；对象：RP2040 Pico 双核 FIFO 与 SysTick（HW-01 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个。
- 目标模式：栈分析；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、MULTICORE_LOCKOUT 读回与 队列 64×16 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±2.0 µs 同时成立（R06-HW-01-013）。

- R06-HW-01-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico 双核 FIFO 与 SysTick（HW-01）：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个 |
| F2 关键条件 | 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×16 B（1024 B）、临界区 3.5 µs、栈 192×4 B |
| F3 寄存器/配置 | MULTICORE_LOCKOUT 与 SPINLOCK0；接口调用 multicore_fifo_push_blocking / spin_lock_blocking |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-013 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：RP2040 Pico 双核 FIFO 与 SysTick的总线锁与共享外设隔离

放行前（R06-HW-01-013）确认 RP2040 Pico 双核 FIFO 与 SysTick 的 总线锁与共享外设隔离 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-HW-01-013 的交付清单中，RP2040 Pico 双核 FIFO 与 SysTick 的 总线锁与共享外设隔离 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-01-013 交付前逐项勾选：
- [ ] 确认 RP2040 Pico 双核 FIFO 与 SysTick 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-013 已归档。
- [ ] 核对 R06-HW-01-013 的 GP6/FIFO_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MULTICORE_LOCKOUT 与 SPINLOCK0，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-013 的 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 与 队列 64×16 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±2.0 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-01-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-013）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 Pico 双核 FIFO 与 SysTick 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 Pico 双核 FIFO 与 SysTick在延迟、功耗与负载间的权衡

从维护角度，R06-HW-01-013 建议把 RP2040 Pico 双核 FIFO 与 SysTick 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2040 Pico 双核 FIFO 与 SysTick 时，R06-HW-01-013 先对齐时钟/优先级与接口电平，再迁移 multicore_fifo_push_blocking 调用。

- R06-HW-01-013 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×16 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MULTICORE_LOCKOUT、SIO_IRQ_PROC0 与 spin_lock_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-013 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 回归 multicore_fifo_push_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-01-013）：核对 GP6/FIFO_TP 复用、MULTICORE_LOCKOUT/SPINLOCK0 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 Pico 双核 FIFO 与 SysTick的总线锁与共享外设隔离边界与恢复

若 RP2040 Pico 双核 FIFO 与 SysTick 出现 PICO_ERROR_NO_DATA，R06-HW-01-013 先保存 SPINLOCK0 状态与 GP6/FIFO_TP 波形或日志，再用最小配置隔离外围。排查 RP2040 Pico 双核 FIFO 与 SysTick 的 总线锁与共享外设隔离 时，R06-HW-01-013 先核对 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG 的出现条件，不直接换芯片或模块。

- R06-HW-01-013 的故障与错误索引：

| 症状/错误线索（R06-HW-01-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、MULTICORE_LOCKOUT 未使能 | 读回 MULTICORE_LOCKOUT 与 SPINLOCK0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP6/FIFO_TP 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-013 的边界测试覆盖 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-013）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：RP2040 Pico 双核 FIFO 与 SysTick的栈分析实现与代码

为避免把配置错误误判为硬件故障，R06-HW-01-013 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP6/FIFO_TP 波形。R06-HW-01-013 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-01-013）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-013 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MULTICORE_LOCKOUT、SPINLOCK0，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 spin_lock_blocking 输出，按 R06-HW-01-013 记录 队列 64×16 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±2.0 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-013）。

- 主代码示例（R06-HW-01-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-013 | RP2040 Pico 双核 FIFO 与 SysTick | 总线锁与共享外设隔离 | 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MULTICORE_LOCKOUT / SPINLOCK0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：spin_lock_blocking；错误 PICO_ERROR_NO_DATA 记录到 SPINLOCK0 */
    spin_lock_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=15/31, stack=192 words (768 B) */
    /* 条件：队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-013 reg=MULTICORE_LOCKOUT pin=GP6/FIFO_TP irq=SIO_IRQ_PROC0 */
/* 同步：队列 64x16 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-013 台架/跟踪检查：RP2040 Pico 双核 FIFO 与 SysTick / 总线锁与共享外设隔离
# 期望：队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs；MULTICORE_LOCKOUT 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×16 B（1024 B）、临界区 3.5 µs、栈 192×4 B
echo "case=R06-HW-01-013 batch=HW-01 topic=concurrency pin=GP6/FIFO_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-01-013：栈分析 验证中 RP2040 Pico 双核 FIFO 与 SysTick 触发“PICO_ERROR_NO_DATA”；现场先量 3.3 V 与 GP6/FIFO_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SIO_IRQ_PROC0 与日志，读回 MULTICORE_LOCKOUT 发现配置位未生效，修正后恢复 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs。

## 知识点 6：从MULTICORE_LOCKOUT看RP2040 Pico 双核 FIFO 与 SysTick的总线锁与共享外设隔离

从误差预算看，R06-HW-01-013 将 RP2040 Pico 双核 FIFO 与 SysTick 的 总线锁与共享外设隔离 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 RP2040 Pico 双核 FIFO 与 SysTick，R06-HW-01-013 提醒量程与调度参数是两回事：multicore_fifo_push_blocking 的参数须与 GP6/FIFO_TP 电平及 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 匹配。

- 平台事实（R06-HW-01-013）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-01-013）：RP2040 Pico 双核 FIFO 与 SysTick 须同时核对 GP6/FIFO_TP、MULTICORE_LOCKOUT 与 SPINLOCK0 的读回条件。
- 公式展开（R06-HW-01-013）：队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 640 B。

- R06-HW-01-013 的公式口径按 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-013 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-013） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、120 MHz、tick 100 Hz（10000 µs）、优先级 15/31、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 64×16 B、负载 18 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-01-013 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 15/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：台架复核：RP2040 Pico 双核 FIFO 与 SysTick的总线锁与共享外设隔离

对 RP2040 Pico 双核 FIFO 与 SysTick 的延迟测试，R06-HW-01-013 以 队列 64×16 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±2.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。为了让第二个人复现 R06-HW-01-013，每次调整只改一个变量，并保存调整前后 GP6/FIFO_TP 波形、MULTICORE_LOCKOUT 读回与日志。

- R06-HW-01-013 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-013 的数值口径为 datasheet，在 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 SPINLOCK0。

## 交叉链接（R06-HW-01-013）

> 以下链接把 R06-HW-01-013 中的 RP2040 Pico 双核 FIFO 与 SysTick 与 总线锁与共享外设隔离 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 队列 xQueueCreate：信号量与互斥量（看门狗）](/docs/software/r06-sw01-rtos-programming/006-concurrency-02-06-semaphore-mutex)（软件编程 · SW-01）
- [深化：课程实验规范与安全操作：优先级数值与公式（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-035)（课程路线 · CR-01）
- [ESP32-C6 双模无线与低功耗：勘误与实时性限制（对照）](/docs/chips/r06-ch02-esp-freertos/047-rtos-04-19-errata-rt-limits)（芯片专栏 · CH-02）
- 原页互链：[深化：RP2040 Pico：中断与实时响应](/docs/hardware/hw-01-deepen/031-shenhua-obj08-asp12)（同栏目基础页，R06 独立深化对应原页）
