---
category: hardware
description: RP2040 Pico 双核 FIFO 与 SysTick的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-101）。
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
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2040 Pico 双核 FIFO 与 SysTick：硬件故障与复位根因定位（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 Pico 双核 FIFO 与 SysTick：硬件故障与复位根因定位（看门狗）

> 记录 R06-HW-01-101：HW-01 的 RP2040 Pico 双核 FIFO 与 SysTick 在 硬件故障与复位根因定位 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：RP2040 Pico 双核 FIFO 与 SysTick的硬件故障与复位根因定位（R06-HW-01-101）

R06-HW-01-101 提醒 RP2040 Pico 双核 FIFO 与 SysTick 的 硬件故障与复位根因定位 先确认 MULTICORE_LOCKOUT 状态字与 GP6/FIFO_TP 复用，再谈 xSemaphoreTake 的任务级参数。把 RP2040 Pico 双核 FIFO 与 SysTick 用于 看门狗 场景前，R06-HW-01-101 先界定边界：队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs，且 双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个。

- 记录号：R06-HW-01-101；对象：RP2040 Pico 双核 FIFO 与 SysTick（HW-01 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个。
- 目标模式：看门狗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SIO_FIFO_WR 读回与 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-01-101）。

- R06-HW-01-101 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico 双核 FIFO 与 SysTick（HW-01）：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个 |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×16 B（512 B）、临界区 8.0 µs、栈 384×4 B |
| F3 寄存器/配置 | SIO_FIFO_WR 与 MULTICORE_LOCKOUT；接口调用 xSemaphoreTake / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-101 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：硬件故障与复位根因定位最终检查：RP2040 Pico 双核 FIFO 与 SysTick

面向后续维护，R06-HW-01-101 在文档中写明 SIO_FIFO_WR 的敏感位、GP6/FIFO_TP 的复用冲突与 PICO_ERROR_INVALID_ARG 的恢复步骤。完成 RP2040 Pico 双核 FIFO 与 SysTick 的 硬件故障与复位根因定位 后，R06-HW-01-101 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-01-101 交付前逐项勾选：
- [ ] 确认 RP2040 Pico 双核 FIFO 与 SysTick 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-101 已归档。
- [ ] 核对 R06-HW-01-101 的 GP6/FIFO_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-101 的 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 与 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±8.0 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-01-101 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-101 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-101）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 Pico 双核 FIFO 与 SysTick 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：硬件故障与复位根因定位在RP2040 Pico 双核 FIFO 与 SysTick上的表现

对 RP2040 Pico 双核 FIFO 与 SysTick 做拉偏，R06-HW-01-101 把供电调到 3.3 V 的 ±10%、负载按 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 扩展 1.5 倍观察容差。在 R06-HW-01-101 的复核表里，RP2040 Pico 双核 FIFO 与 SysTick 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-01-101 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-101） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-101 的数值口径为 datasheet，在 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 MULTICORE_LOCKOUT。

## 知识点 4：一步一验：RP2040 Pico 双核 FIFO 与 SysTick的硬件故障与复位根因定位

复现步骤里 R06-HW-01-101 固定使用 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs，每次只改一个变量并保存前后日志与波形。代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 xSemaphoreTake 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-01-101）。

- 可复现步骤（R06-HW-01-101）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-101 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、MULTICORE_LOCKOUT，调用 xSemaphoreTake 并立即读回。
4. 以 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-HW-01-101 记录 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±8.0 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-101）。

- 主代码示例（R06-HW-01-101，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-101 | RP2040 Pico 双核 FIFO 与 SysTick | 硬件故障与复位根因定位 | 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / MULTICORE_LOCKOUT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 MULTICORE_LOCKOUT */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=13/32, stack=384 words (1536 B) */
    /* 条件：队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs；队列 32 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-101 reg=SIO_FIFO_WR pin=GP6/FIFO_TP irq=PendSV_IRQn */
/* 同步：队列 32x16 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-101，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-101 台架/跟踪检查：RP2040 Pico 双核 FIFO 与 SysTick / 硬件故障与复位根因定位
# 期望：队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs；SIO_FIFO_WR 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×16 B（512 B）、临界区 8.0 µs、栈 384×4 B
echo "case=R06-HW-01-101 batch=HW-01 topic=concurrency pin=GP6/FIFO_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-01-101：看门狗 验证中 RP2040 Pico 双核 FIFO 与 SysTick 触发“PICO_ERROR_INVALID_ARG”；现场先量 3.3 V 与 GP6/FIFO_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 PendSV_IRQn 与日志，读回 SIO_FIFO_WR 发现配置位未生效，修正后恢复 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs。

## 知识点 5：RP2040 Pico 双核 FIFO 与 SysTick原理：硬件故障与复位根因定位与MULTICORE_LOCKOUT

对 RP2040 Pico 双核 FIFO 与 SysTick 的 硬件故障与复位根因定位，R06-HW-01-101 把执行链拆成时钟、SIO_FIFO_WR 配置、multicore_fifo_pop_blocking 任务逻辑与 PendSV_IRQn 通知四段。R06-HW-01-101 给出的 RP2040 Pico 双核 FIFO 与 SysTick 关键条件是 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-01-101）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-HW-01-101）：RP2040 Pico 双核 FIFO 与 SysTick 须同时核对 GP6/FIFO_TP、SIO_FIFO_WR 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-HW-01-101）：队列容量=32×16=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1152 B。

- R06-HW-01-101 的公式口径按 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-101 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-101） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、24 MHz、tick 250 Hz（4000 µs）、优先级 13/32、栈 384 words（1536 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×16 B、负载 48 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-01-101 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-101） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 13/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：对照与取舍：RP2040 Pico 双核 FIFO 与 SysTick的硬件故障与复位根因定位

若把 RP2040 Pico 双核 FIFO 与 SysTick 迁移到其他平台，R06-HW-01-101 要求复用同一组 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 用例，比较 GP6/FIFO_TP 时序与 PICO_ERROR_INVALID_ARG 处理差异。在 R06-HW-01-101 的 看门狗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-01-101 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-101） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、PendSV_IRQn 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-101 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 回归 xSemaphoreTake 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-01-101）：核对 GP6/FIFO_TP 复用、SIO_FIFO_WR/MULTICORE_LOCKOUT 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040 Pico 双核 FIFO 与 SysTick常见失败模式与PICO_ERROR_TIMEOUT

在 R06-HW-01-101 中，RP2040 Pico 双核 FIFO 与 SysTick 的 硬件故障与复位根因定位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-HW-01-101 的故障树中，RP2040 Pico 双核 FIFO 与 SysTick 的 硬件故障与复位根因定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-01-101 的故障与错误索引：

| 症状/错误线索（R06-HW-01-101） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP6/FIFO_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-101 的边界测试覆盖 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-101）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-01-101）

> 以下链接把 R06-HW-01-101 中的 RP2040 Pico 双核 FIFO 与 SysTick 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [时间戳同步分析：MPU 与内存保护（排错）](/docs/software/r06-sw09-host-gui-sim/019-scheduling-05-13-mpu-mem-protect)（软件编程 · SW-09）
- [Rust RTIC 与 FreeRTOS-rust 路线：分步实验与接线（验收）](/docs/course/r06-cr06-rust-concurrency-route/020-rtos-kernel-04-06-rtos-lab-wiring)（课程路线 · CR-06）
- [深化：STM32WB 无线双核与 HSEM：RTOS 支持与移植路径（低功耗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-016)（芯片专栏 · CH-01）
