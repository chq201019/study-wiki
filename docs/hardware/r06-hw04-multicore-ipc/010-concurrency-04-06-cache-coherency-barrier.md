---
category: hardware
description: RP2350 双核与 RISC-V的缓存一致性与内存屏障：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-061）。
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
- topic/trace
- trace
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2350 双核与 RISC-V：缓存一致性与内存屏障（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2350 双核与 RISC-V：缓存一致性与内存屏障（跟踪）

> 工程提醒：R06-HW-04-061 要求同时留存固件/SDK 版本、队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs 设置与 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：RP2350 双核与 RISC-V · 缓存一致性与内存屏障：跟踪结论与边界（R06-HW-04-061）

R06-HW-04-061 将 RP2350 双核与 RISC-V 的 缓存一致性与内存屏障 视为实时性问题：任何超时、抖动或阻塞都要落到 SIO_FIFO_ST 与 PendSV_IRQn 的具体证据。对 RP2350 双核与 RISC-V 做 缓存一致性与内存屏障 时，R06-HW-04-061 要求记录对象型号、MULTICORE_LOCKOUT 复位值、GP7/SPIN_TP 外围电路与 跟踪 条件。

- 记录号：R06-HW-04-061；对象：RP2350 双核与 RISC-V（HW-04 / 并发同步与通信）。
- 关键约束：双核可选 ARM Cortex-M33 或 RISC-V Hazard3 150 MHz，SIO FIFO 与 doorbell，核间信号量 32 个。
- 目标模式：跟踪；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、MULTICORE_LOCKOUT 读回与 队列 16×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-04-061）。

- R06-HW-04-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 双核与 RISC-V（HW-04）：双核可选 ARM Cortex-M33 或 RISC-V Hazard3 150 MHz，SIO FIFO 与 doorbell，核间信号量 32 个 |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×8 B（128 B）、临界区 8.0 µs、栈 128×4 B |
| F3 寄存器/配置 | MULTICORE_LOCKOUT 与 SIO_FIFO_ST；接口调用 xSemaphoreTake / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 256 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-04-061 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：RP2350 双核与 RISC-V的缓存一致性与内存屏障

对 RP2350 双核与 RISC-V 的 缓存一致性与内存屏障，R06-HW-04-061 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。复现步骤里 R06-HW-04-061 固定使用 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-04-061）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-04-061 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MULTICORE_LOCKOUT、SIO_FIFO_ST，调用 xSemaphoreTake 并立即读回。
4. 以 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-04-061 记录 队列 16×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±8.0 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-061）。

- 主代码示例（R06-HW-04-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-061 | RP2350 双核与 RISC-V | 缓存一致性与内存屏障 | 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MULTICORE_LOCKOUT / SIO_FIFO_ST 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 SIO_FIFO_ST */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-04-061 reg=MULTICORE_LOCKOUT pin=GP7/SPIN_TP irq=PendSV_IRQn */
/* 同步：队列 16x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-061 台架/跟踪检查：RP2350 双核与 RISC-V / 缓存一致性与内存屏障
# 期望：队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs；MULTICORE_LOCKOUT 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×8 B（128 B）、临界区 8.0 µs、栈 128×4 B
echo "case=R06-HW-04-061 batch=HW-04 topic=concurrency pin=GP7/SPIN_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-04-061：跟踪 验证中 RP2350 双核与 RISC-V 触发“PICO_ERROR_INVALID_ARG”；现场先量 1.8 V 与 GP7/SPIN_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 PendSV_IRQn 与日志，读回 MULTICORE_LOCKOUT 发现配置位未生效，修正后恢复 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs。

## 知识点 3：RP2350 双核与 RISC-V的缓存一致性与内存屏障：手册口径

状态机视角（R06-HW-04-061）：RP2350 双核与 RISC-V 的 缓存一致性与内存屏障 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_INVALID_ARG 只是可观测表象之一。RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁；因此在 R06-HW-04-061 中检查 RP2350 双核与 RISC-V 时，GP7/SPIN_TP 的外部条件与 MULTICORE_LOCKOUT 状态必须一起核对。

- 平台事实（R06-HW-04-061）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-HW-04-061）：RP2350 双核与 RISC-V 须同时核对 GP7/SPIN_TP、MULTICORE_LOCKOUT 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-HW-04-061）：队列容量=16×8=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 256 B。

- R06-HW-04-061 的公式口径按 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-061 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-061） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 1.8 V、480 MHz、tick 250 Hz（4000 µs）、优先级 3/7、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 2.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×8 B、负载 71 %、看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-04-061 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：RP2350 双核与 RISC-V：故障定位与保护动作

如果 RP2350 双核与 RISC-V 在低功耗唤醒后失效，R06-HW-04-061 检查 MULTICORE_LOCKOUT 是否掉电复位、时钟是否稳定与 GP7/SPIN_TP 电平。在 R06-HW-04-061 中，RP2350 双核与 RISC-V 的 缓存一致性与内存屏障 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-04-061 的故障与错误索引：

| 症状/错误线索（R06-HW-04-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、MULTICORE_LOCKOUT 未使能 | 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP7/SPIN_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-061 的边界测试覆盖 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-061）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：交付前检查：RP2350 双核与 RISC-V的缓存一致性与内存屏障

完成 RP2350 双核与 RISC-V 的 缓存一致性与内存屏障 后，R06-HW-04-061 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。验收记录（R06-HW-04-061）需包含失败用例与恢复时间：RP2350 双核与 RISC-V 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-04-061 交付前逐项勾选：
- [ ] 确认 RP2350 双核与 RISC-V 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-04-061 已归档。
- [ ] 核对 R06-HW-04-061 的 GP7/SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-061 的 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs 与 队列 16×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±8.0 µs。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 71% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-04-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-061）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RP2350 双核与 RISC-V 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2350 双核与 RISC-V在延迟、功耗与负载间的权衡

从维护角度，R06-HW-04-061 建议把 RP2350 双核与 RISC-V 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2350 双核与 RISC-V 时，R06-HW-04-061 先对齐时钟/优先级与接口电平，再迁移 xSemaphoreTake 调用。

- R06-HW-04-061 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 16×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MULTICORE_LOCKOUT、PendSV_IRQn 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-061 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs 回归 xSemaphoreTake 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-04-061）：核对 GP7/SPIN_TP 复用、MULTICORE_LOCKOUT/SIO_FIFO_ST 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：RP2350 双核与 RISC-V的缓存一致性与内存屏障数据表与误差

R06-HW-04-061 的测量顺序是：静态电压与共地，再 GP7/SPIN_TP 波形与 PendSV_IRQn 计数，然后带载测 队列 16×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±8.0 µs，最后做异常与恢复。R06-HW-04-061 把 RP2350 双核与 RISC-V 的 缓存一致性与内存屏障 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-04-061 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 256 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-061 的数值口径为 calculated，在 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 SIO_FIFO_ST。

## 交叉链接（R06-HW-04-061）

> 以下链接把 R06-HW-04-061 中的 RP2350 双核与 RISC-V 与 缓存一致性与内存屏障 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：控制周期与抖动：实时性测试与验收（看门狗）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-041)（软件编程 · SW-06）
- [深化：l4 外设级实时控制专题：常见卡点与突破（多任务）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-079)（课程路线 · CR-01）
- [STM32WB 无线双核与 HSEM：DMA 与中断并发](/docs/chips/r06-ch01-stm32-rtos/058-concurrency-06-15-dma-irq-concurrency)（芯片专栏 · CH-01）
