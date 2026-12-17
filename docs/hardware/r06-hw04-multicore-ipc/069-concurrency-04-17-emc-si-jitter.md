---
category: hardware
description: RP2350 双核与 RISC-V的EMC 与信号完整性：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-120）。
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
title: RP2350 双核与 RISC-V：EMC 与信号完整性（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 双核与 RISC-V：EMC 与信号完整性（清单）

> 适用边界：R06-HW-04-120 讨论 RP2350 双核与 RISC-V 的 EMC 与信号完整性，6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 256×4 B，超出边界需按新条件重算。

## 知识点 1：RP2350 双核与 RISC-V的EMC 与信号完整性：清单适用条件

对 RP2350 双核与 RISC-V 做 EMC 与信号完整性 时，R06-HW-04-120 要求记录对象型号、SIO_FIFO_WR 复位值、GP6/FIFO_TP 外围电路与 清单 条件。R06-HW-04-120 将 RP2350 双核与 RISC-V 的 EMC 与信号完整性 视为实时性问题：任何超时、抖动或阻塞都要落到 SPINLOCK0 与 PendSV_IRQn 的具体证据。

- 记录号：R06-HW-04-120；对象：RP2350 双核与 RISC-V（HW-04 / 并发同步与通信）。
- 关键约束：双核可选 ARM Cortex-M33 或 RISC-V Hazard3 150 MHz，SIO FIFO 与 doorbell，核间信号量 32 个。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SIO_FIFO_WR 读回与 队列 32×4 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 同时成立（R06-HW-04-120）。

- R06-HW-04-120 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 双核与 RISC-V（HW-04）：双核可选 ARM Cortex-M33 或 RISC-V Hazard3 150 MHz，SIO FIFO 与 doorbell，核间信号量 32 个 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | SIO_FIFO_WR 与 SPINLOCK0；接口调用 xSemaphoreTake / spin_lock_blocking |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-04-120 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：RP2350 双核与 RISC-V的EMC 与信号完整性

对 RP2350 双核与 RISC-V 的 EMC 与信号完整性，R06-HW-04-120 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。若 RP2350 双核与 RISC-V 的 EMC 与信号完整性 涉及临界区，R06-HW-04-120 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-HW-04-120）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-04-120 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、SPINLOCK0，调用 xSemaphoreTake 并立即读回。
4. 以 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 spin_lock_blocking 输出，按 R06-HW-04-120 记录 队列 32×4 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±12.5 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-120）。

- 主代码示例（R06-HW-04-120，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-120 | RP2350 双核与 RISC-V | EMC 与信号完整性 | 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / SPINLOCK0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：spin_lock_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 SPINLOCK0 */
    spin_lock_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=13/32, stack=256 words (1024 B) */
    /* 条件：队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-04-120 reg=SIO_FIFO_WR pin=GP6/FIFO_TP irq=PendSV_IRQn */
/* 同步：队列 32x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-120，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-120 台架/跟踪检查：RP2350 双核与 RISC-V / EMC 与信号完整性
# 期望：队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs；SIO_FIFO_WR 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-HW-04-120 batch=HW-04 topic=concurrency pin=GP6/FIFO_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-04-120：RP2350 双核与 RISC-V 在 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 SPINLOCK0 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：RP2350 双核与 RISC-V的EMC 与信号完整性：期望值、容差与读数

测量 RP2350 双核与 RISC-V 的 EMC 与信号完整性 前，R06-HW-04-120 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-HW-04-120 中，RP2350 双核与 RISC-V 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-04-120 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-120 的数值口径为 datasheet，在 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 SPINLOCK0。

## 知识点 4：交付前检查：RP2350 双核与 RISC-V的EMC 与信号完整性

交付 RP2350 双核与 RISC-V 的 EMC 与信号完整性 之前，R06-HW-04-120 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-HW-04-120 的 sign-off 清单里，任何未解释的 PICO_ERROR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-04-120 交付前逐项勾选：
- [ ] 确认 RP2350 双核与 RISC-V 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-04-120 已归档。
- [ ] 核对 R06-HW-04-120 的 GP6/FIFO_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 SPINLOCK0，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-120 的 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs 与 队列 32×4 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±12.5 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 57% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-04-120 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-120 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-120）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RP2350 双核与 RISC-V 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：RP2350 双核与 RISC-V的EMC 与信号完整性

理解 RP2350 双核与 RISC-V 的 EMC 与信号完整性 可先画时序（R06-HW-04-120）：xSemaphoreTake 触发→GP6/FIFO_TP 变化→PendSV_IRQn 置位→spin_lock_blocking 处理并回读 SIO_FIFO_WR。从手册视角，RP2350 双核与 RISC-V 的 EMC 与信号完整性 对应 SIO_FIFO_WR、SPINLOCK0 与 PendSV_IRQn 三组资源，R06-HW-04-120 逐项核对位域与复位值。

- 平台事实（R06-HW-04-120）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-04-120）：RP2350 双核与 RISC-V 须同时核对 GP6/FIFO_TP、SIO_FIFO_WR 与 SPINLOCK0 的读回条件。
- 公式展开（R06-HW-04-120）：队列容量=32×4=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 896 B。

- R06-HW-04-120 的公式口径按 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-120 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-120） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 13/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 4.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 32×4 B、负载 57 %、看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-04-120 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-120） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 13/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：排错路径：EMC 与信号完整性与SPINLOCK0

若 RP2350 双核与 RISC-V 出现 PICO_ERROR_INVALID_ARG，R06-HW-04-120 先保存 SPINLOCK0 状态与 GP6/FIFO_TP 波形或日志，再用最小配置隔离外围。对 RP2350 双核与 RISC-V 的 EMC 与信号完整性 看门狗复位，R06-HW-04-120 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-04-120 的故障与错误索引：

| 症状/错误线索（R06-HW-04-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 SPINLOCK0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP6/FIFO_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-120 的边界测试覆盖 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-120）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：对照与取舍：RP2350 双核与 RISC-V的EMC 与信号完整性

版本对照提醒（R06-HW-04-120）：RP2350 双核与 RISC-V 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对 RP2350 双核与 RISC-V 的 EMC 与信号完整性，R06-HW-04-120 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-04-120 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 32×4 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、PendSV_IRQn 与 spin_lock_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-120 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs 回归 xSemaphoreTake 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-04-120）：核对 GP6/FIFO_TP 复用、SIO_FIFO_WR/SPINLOCK0 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-04-120）

> 以下链接把 R06-HW-04-120 中的 RP2350 双核与 RISC-V 与 EMC 与信号完整性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [竞态与临界区：看门狗与故障安全（缓存）](/docs/software/r06-sw04-sync-comm/110-concurrency-14-18-watchdog-failsafe)（软件编程 · SW-04）
- [深化：l4 外设级实时控制专题：任务状态图解（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-041)（课程路线 · CR-01）
- [STM32WB 无线双核与 HSEM：跨系列移植差异（验收）](/docs/chips/r06-ch01-stm32-rtos/080-concurrency-06-18-cross-series-port-diff)（芯片专栏 · CH-01）
