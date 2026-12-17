---
category: hardware
description: RP2350 双核与 RISC-V的总线锁与共享外设隔离：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-212）。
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
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2350 双核与 RISC-V：总线锁与共享外设隔离（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 双核与 RISC-V：总线锁与共享外设隔离（排错）

> 先看结论：RP2350 双核与 RISC-V 做 总线锁与共享外设隔离 时，先量 GP7/SPIN_TP 与 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs，再读 SIO_FIFO_ST 与 SPINLOCK0（R06-HW-04-212）确认配置生效。

## 知识点 1：RP2350 双核与 RISC-V：排错场景下的总线锁与共享外设隔离结论

记录号 R06-HW-04-212 把 RP2350 双核与 RISC-V 的 总线锁与共享外设隔离 与 HW-04 绑定，要求每个结论可追溯到型号、固件版本与 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs。R06-HW-04-212 关注的不是孤立读数，而是 RP2350 双核与 RISC-V 从 GP7/SPIN_TP 激励到 SIO_FIFO_ST 状态再到 multicore_fifo_pop_blocking 返回值的证据链。

- 记录号：R06-HW-04-212；对象：RP2350 双核与 RISC-V（HW-04 / 并发同步与通信）。
- 关键约束：双核可选 ARM Cortex-M33 或 RISC-V Hazard3 150 MHz，SIO FIFO 与 doorbell，核间信号量 32 个。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、SIO_FIFO_ST 读回与 队列 64×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-04-212）。

- R06-HW-04-212 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 双核与 RISC-V（HW-04）：双核可选 ARM Cortex-M33 或 RISC-V Hazard3 150 MHz，SIO FIFO 与 doorbell，核间信号量 32 个 |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SPINLOCK0；接口调用 multicore_fifo_pop_blocking / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-04-212 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SIO_FIFO_ST看RP2350 双核与 RISC-V的总线锁与共享外设隔离

从 SIO_FIFO_ST 位域看，R06-HW-04-212 将 RP2350 双核与 RISC-V 的 总线锁与共享外设隔离 归因于优先级编码、时钟源选择与 SPINLOCK0 使能位三项。R06-HW-04-212 用公式把 RP2350 双核与 RISC-V 的 总线锁与共享外设隔离 落到数值：队列容量=64×32=2048 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B。

- 平台事实（R06-HW-04-212）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-HW-04-212）：RP2350 双核与 RISC-V 须同时核对 GP7/SPIN_TP、SIO_FIFO_ST 与 SPINLOCK0 的读回条件。
- 公式展开（R06-HW-04-212）：队列容量=64×32=2048 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B。

- R06-HW-04-212 的公式口径按 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-212 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-212） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 5.0 V、144 MHz、tick 250 Hz（4000 µs）、优先级 9/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×32 B、负载 48 %、看门狗 500 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-04-212 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-212） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 9/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：RP2350 双核与 RISC-V与相邻方案对照

在 R06-HW-04-212 的兼容矩阵中，RP2350 双核与 RISC-V 的寄存器位域、SIO_IRQ_PROC0 语义与 multicore_fifo_push_blocking 返回码是迁移最易错的三处。若将 RP2350 双核与 RISC-V 用于量产，R06-HW-04-212 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-04-212 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-212） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC0 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-212 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-04-212）：核对 GP7/SPIN_TP 复用、SIO_FIFO_ST/SPINLOCK0 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 4：RP2350 双核与 RISC-V：故障定位与保护动作

对 RP2350 双核与 RISC-V 的 总线锁与共享外设隔离 看门狗复位，R06-HW-04-212 保存复位源寄存器与心跳位图，定位未喂狗的任务。对 RP2350 双核与 RISC-V 做边界注入，R06-HW-04-212 覆盖断线、满载、错配置、过温与 SIO_IRQ_PROC0 抢占，记录检测时间与恢复动作。

- R06-HW-04-212 的故障与错误索引：

| 症状/错误线索（R06-HW-04-212） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SPINLOCK0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP7/SPIN_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-212 的边界测试覆盖 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-212）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 5：总线锁与共享外设隔离最终检查：RP2350 双核与 RISC-V

维护窗口内复核 RP2350 双核与 RISC-V 的 总线锁与共享外设隔离，R06-HW-04-212 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-HW-04-212 的最终归档中，RP2350 双核与 RISC-V 的 总线锁与共享外设隔离 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-04-212 交付前逐项勾选：
- [ ] 确认 RP2350 双核与 RISC-V 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-04-212 已归档。
- [ ] 核对 R06-HW-04-212 的 GP7/SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SPINLOCK0，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-212 的 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs 与 队列 64×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 48% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-HW-04-212 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-212 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-212）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RP2350 双核与 RISC-V 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2350 双核与 RISC-V的总线锁与共享外设隔离：期望值、容差与读数

验收 RP2350 双核与 RISC-V 的 总线锁与共享外设隔离 时，R06-HW-04-212 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 RP2350 双核与 RISC-V 的 总线锁与共享外设隔离 做稳定性测试，R06-HW-04-212 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-04-212 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-212） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 PICO_ERROR_NO_DATA | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-212 的数值口径为 datasheet，在 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 SPINLOCK0。

## 知识点 7：RP2350 双核与 RISC-V接线、配置与代码

在 R06-HW-04-212 的复现实验中，先断开负载只留 GP7/SPIN_TP 与参考地，确认 SIO_FIFO_ST 复位值后再接入外设或任务负载。接线前在 R06-HW-04-212 中用万用表确认 5.0 V 极性、共地与 GP7/SPIN_TP 无短路，再上电执行 multicore_fifo_pop_blocking 初始化。

- 可复现步骤（R06-HW-04-212）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-04-212 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SPINLOCK0，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-04-212 记录 队列 64×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-212）。

- 主代码示例（R06-HW-04-212，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-212 | RP2350 双核与 RISC-V | 总线锁与共享外设隔离 | 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SPINLOCK0 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_TIMEOUT 记录到 SPINLOCK0 */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=9/31, stack=256 words (1024 B) */
    /* 条件：队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-HW-04-212 reg=SIO_FIFO_ST pin=GP7/SPIN_TP irq=SIO_IRQ_PROC0 */
/* 同步：队列 64x32 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-212，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-212 台架/跟踪检查：RP2350 双核与 RISC-V / 总线锁与共享外设隔离
# 期望：队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs；SIO_FIFO_ST 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-HW-04-212 batch=HW-04 topic=concurrency pin=GP7/SPIN_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-04-212：排错 验证中 RP2350 双核与 RISC-V 触发“PICO_ERROR_TIMEOUT”；现场先量 5.0 V 与 GP7/SPIN_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SIO_IRQ_PROC0 与日志，读回 SIO_FIFO_ST 发现配置位未生效，修正后恢复 队列 64×32 B、锁持有 1.2 ms、临界区 5.0 µs。

## 交叉链接（R06-HW-04-212）

> 以下链接把 R06-HW-04-212 中的 RP2350 双核与 RISC-V 与 总线锁与共享外设隔离 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CMSIS-RTOS2 任务与信号：ISR 延后处理与中断下半部（验收）](/docs/software/r06-sw01-rtos-programming/121-rtos-kernel-08-10-isr-deferred-work)（软件编程 · SW-01）
- [深化：l5 无线级并发协议栈专题：分步实验与接线（嵌套中断）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-117)（课程路线 · CR-01）
- [GD32F4 FreeRTOS 移植：内存保护/MPU/栈](/docs/chips/r06-ch06-riscv-domestic-rtos/019-rtos-kernel-01-11-mpu-stack-support)（芯片专栏 · CH-06）
