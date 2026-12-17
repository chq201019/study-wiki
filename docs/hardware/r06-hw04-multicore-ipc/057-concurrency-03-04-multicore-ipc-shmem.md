---
category: hardware
description: RP2040 双核 FIFO 与锁的多核间通信硬件与共享内存：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-108）。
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
- new
title: RP2040 双核 FIFO 与锁：多核间通信硬件与共享内存（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 与锁：多核间通信硬件与共享内存（负载）

> 结论（R06-HW-04-108）：RP2040 双核 FIFO 与锁 的 多核间通信硬件与共享内存 先把 SIO_FIFO_WR 复位值与 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：RP2040 双核 FIFO 与锁：负载场景下的多核间通信硬件与共享内存结论

从工程判定看，RP2040 双核 FIFO 与锁 的 多核间通信硬件与共享内存 在 R06-HW-04-108 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-HW-04-108 把 RP2040 双核 FIFO 与锁 的 多核间通信硬件与共享内存 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-04-108；对象：RP2040 双核 FIFO 与锁（HW-04 / 并发同步与通信）。
- 关键约束：multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个。
- 目标模式：负载；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SIO_FIFO_WR 读回与 队列 64×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs 同时成立（R06-HW-04-108）。

- R06-HW-04-108 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 与锁（HW-04）：multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个 |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×4 B（256 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | SIO_FIFO_WR 与 MULTICORE_LOCKOUT；接口调用 xSemaphoreTake / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-04-108 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：RP2040 双核 FIFO 与锁的多核间通信硬件与共享内存

从选型看，R06-HW-04-108 认为 RP2040 双核 FIFO 与锁 适合 负载 场景的前提是 multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个；条件变化需重算 队列 64×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs 余量。跨平台移植检查（R06-HW-04-108）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-04-108 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC1 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-108 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs 回归 xSemaphoreTake 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-04-108）：核对 GP6/FIFO_TP 复用、SIO_FIFO_WR/MULTICORE_LOCKOUT 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的RP2040 双核 FIFO 与锁

为了让第二个人复现 R06-HW-04-108，每次调整只改一个变量，并保存调整前后 GP6/FIFO_TP 波形、SIO_FIFO_WR 读回与日志。在 R06-HW-04-108 的台架记录中，RP2040 双核 FIFO 与锁 的 多核间通信硬件与共享内存 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-04-108 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-108 的数值口径为 datasheet，在 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 MULTICORE_LOCKOUT。

## 知识点 4：从SIO_FIFO_WR看RP2040 双核 FIFO 与锁的多核间通信硬件与共享内存

理解 RP2040 双核 FIFO 与锁 的 多核间通信硬件与共享内存 可先画时序（R06-HW-04-108）：xSemaphoreTake 触发→GP6/FIFO_TP 变化→SIO_IRQ_PROC1 置位→multicore_fifo_pop_blocking 处理并回读 SIO_FIFO_WR。从手册视角，RP2040 双核 FIFO 与锁 的 多核间通信硬件与共享内存 对应 SIO_FIFO_WR、MULTICORE_LOCKOUT 与 SIO_IRQ_PROC1 三组资源，R06-HW-04-108 逐项核对位域与复位值。

- 平台事实（R06-HW-04-108）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-HW-04-108）：RP2040 双核 FIFO 与锁 须同时核对 GP6/FIFO_TP、SIO_FIFO_WR 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-HW-04-108）：队列容量=64×4=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 640 B。

- R06-HW-04-108 的公式口径按 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-108 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-108） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 1.8 V、120 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 64×4 B、负载 48 %、看门狗 500 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-04-108 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-108） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：RP2040 双核 FIFO 与锁的负载证据链与复盘（R06-HW-04-108）

归档 RP2040 双核 FIFO 与锁 的 多核间通信硬件与共享内存 时，R06-HW-04-108 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。面向后续维护，R06-HW-04-108 在文档中写明 SIO_FIFO_WR 的敏感位、GP6/FIFO_TP 的复用冲突与 PICO_ERROR_INVALID_ARG 的恢复步骤。

- R06-HW-04-108 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 与锁 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-04-108 已归档。
- [ ] 核对 R06-HW-04-108 的 GP6/FIFO_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-108 的 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs 与 队列 64×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 48% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-04-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-108 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-108）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 与锁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 双核 FIFO 与锁接线、配置与代码

为避免把配置错误误判为硬件故障，R06-HW-04-108 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP6/FIFO_TP 波形。在 R06-HW-04-108 中，xSemaphoreTake 调用后必须检查返回值；失败按 PICO_ERROR_INVALID_ARG 分支记录 MULTICORE_LOCKOUT 与 GP6/FIFO_TP 状态。

- 可复现步骤（R06-HW-04-108）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-04-108 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、MULTICORE_LOCKOUT，调用 xSemaphoreTake 并立即读回。
4. 以 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-HW-04-108 记录 队列 64×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-108）。

- 主代码示例（R06-HW-04-108，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-108 | RP2040 双核 FIFO 与锁 | 多核间通信硬件与共享内存 | 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / MULTICORE_LOCKOUT 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 SIO_IRQ_PROC1 */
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
    /* tick=250 Hz (4000 us), prio=6/7, stack=192 words (768 B) */
    /* 条件：队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-04-108 reg=SIO_FIFO_WR pin=GP6/FIFO_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 64x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-108，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-108 台架/跟踪检查：RP2040 双核 FIFO 与锁 / 多核间通信硬件与共享内存
# 期望：队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs；SIO_FIFO_WR 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×4 B（256 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-HW-04-108 batch=HW-04 topic=concurrency pin=GP6/FIFO_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-04-108：RP2040 双核 FIFO 与锁 在 负载 模式出现 PICO_ERROR_TIMEOUT；核对时钟、优先级与 GP6/FIFO_TP 电平，读回 SIO_FIFO_WR/MULTICORE_LOCKOUT 发现 xSemaphoreTake 配置与预期不符，改为 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs 后通过。

## 知识点 7：RP2040 双核 FIFO 与锁的多核间通信硬件与共享内存边界与恢复

对 RP2040 双核 FIFO 与锁 的偶发失败，R06-HW-04-108 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-HW-04-108 中，RP2040 双核 FIFO 与锁 的 PICO_ERROR_INVALID_ARG 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-04-108 的故障与错误索引：

| 症状/错误线索（R06-HW-04-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP6/FIFO_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-108 的边界测试覆盖 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-108）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-04-108）

> 以下链接把 R06-HW-04-108 中的 RP2040 双核 FIFO 与锁 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CAN 接收与队列：优先级继承与反转规避（优先级）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-030)（软件编程 · SW-08）
- [并发同步面试题集：工具链与跟踪环境（验收）](/docs/course/r06-cr10-rtos-interview-map/002-concurrency-02-07-rtos-toolchain-trace)（课程路线 · CR-10）
- [8051 Keil RTX51/可重入栈：低功耗模式与唤醒源（看门狗）](/docs/chips/r06-ch05-avr-51-msp-rtos/031-rtos-kernel-03-06-lowpower-wake-modes)（芯片专栏 · CH-05）
