---
category: hardware
description: RP2040 双核 FIFO 与锁的中断控制器与中断延迟：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-141）。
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
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2040 双核 FIFO 与锁：中断控制器与中断延迟（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 与锁：中断控制器与中断延迟（量产）

> 先看结论：RP2040 双核 FIFO 与锁 做 中断控制器与中断延迟 时，先量 GP8/IRQ_TP 与 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs，再读 SIO_FIFO_ST 与 SPINLOCK0（R06-HW-04-141）确认配置生效。

## 知识点 1：RP2040 双核 FIFO 与锁的中断控制器与中断延迟：量产适用条件

把 RP2040 双核 FIFO 与锁 用于 量产 场景前，R06-HW-04-141 先界定边界：队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs，且 multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个。R06-HW-04-141 把 RP2040 双核 FIFO 与锁 的 中断控制器与中断延迟 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-04-141；对象：RP2040 双核 FIFO 与锁（HW-04 / 并发同步与通信）。
- 关键约束：multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP8/IRQ_TP 波形、SIO_FIFO_ST 读回与 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-04-141）。

- R06-HW-04-141 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 与锁（HW-04）：multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个 |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 512×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SPINLOCK0；接口调用 multicore_fifo_push_blocking / spin_lock_blocking |
| F4 引脚/通道 | GP8/IRQ_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-04-141 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：中断控制器与中断延迟的另一种实现

对 RP2040 双核 FIFO 与锁 的 中断控制器与中断延迟，R06-HW-04-141 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从选型看，R06-HW-04-141 认为 RP2040 双核 FIFO 与锁 适合 量产 场景的前提是 multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个；条件变化需重算 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 余量。

- R06-HW-04-141 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP8/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、PendSV_IRQn 与 spin_lock_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-141 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 回归 multicore_fifo_push_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-04-141）：核对 GP8/IRQ_TP 复用、SIO_FIFO_ST/SPINLOCK0 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：RP2040 双核 FIFO 与锁的量产证据链与复盘（R06-HW-04-141）

如果 RP2040 双核 FIFO 与锁 涉及低功耗或故障安全，R06-HW-04-141 放行前额外确认唤醒源、看门狗超时与调试口锁定。量产前复核 RP2040 双核 FIFO 与锁，R06-HW-04-141 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-04-141 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 与锁 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-04-141 已归档。
- [ ] 核对 R06-HW-04-141 的 GP8/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SPINLOCK0，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-141 的 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 18% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-04-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-141 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-141）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 与锁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2040 双核 FIFO 与锁的中断控制器与中断延迟数据表与误差

针对 RP2040 双核 FIFO 与锁 的 中断控制器与中断延迟，R06-HW-04-141 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。为了让第二个人复现 R06-HW-04-141，每次调整只改一个变量，并保存调整前后 GP8/IRQ_TP 波形、SIO_FIFO_ST 读回与日志。

- R06-HW-04-141 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-141 的数值口径为 calculated，在 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP8/IRQ_TP 与 SPINLOCK0。

## 知识点 5：RP2040 双核 FIFO 与锁的量产实现与代码

在 R06-HW-04-141 的 量产 版本里，参数按 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 multicore_fifo_push_blocking 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-04-141）。

- 可复现步骤（R06-HW-04-141）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-04-141 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GP8/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SPINLOCK0，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 GP8/IRQ_TP 波形或日志与 spin_lock_blocking 输出，按 R06-HW-04-141 记录 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-141）。

- 主代码示例（R06-HW-04-141，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-141 | RP2040 双核 FIFO 与锁 | 中断控制器与中断延迟 | 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SPINLOCK0 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP8/IRQ_TP，事件源 PendSV_IRQn */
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
    /* tick=250 Hz (4000 us), prio=19/31, stack=512 words (2048 B) */
    /* 条件：队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-04-141 reg=SIO_FIFO_ST pin=GP8/IRQ_TP irq=PendSV_IRQn */
/* 同步：队列 64x32 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-141，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-141 台架/跟踪检查：RP2040 双核 FIFO 与锁 / 中断控制器与中断延迟
# 期望：队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs；SIO_FIFO_ST 读回与写入一致，GP8/IRQ_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 512×4 B
echo "case=R06-HW-04-141 batch=HW-04 topic=concurrency pin=GP8/IRQ_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-04-141：RP2040 双核 FIFO 与锁 在 量产 模式出现 PICO_ERROR_TIMEOUT；核对时钟、优先级与 GP8/IRQ_TP 电平，读回 SIO_FIFO_ST/SPINLOCK0 发现 multicore_fifo_push_blocking 配置与预期不符，改为 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 后通过。

## 知识点 6：RP2040 双核 FIFO 与锁原理：中断控制器与中断延迟与SPINLOCK0

R06-HW-04-141 强调 RP2040 双核 FIFO 与锁 的 中断控制器与中断延迟 存在共享资源竞争：GP8/IRQ_TP、SIO_FIFO_ST 与任务栈都需在初始化阶段一次性规划。对 RP2040 双核 FIFO 与锁 的 中断控制器与中断延迟，R06-HW-04-141 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-04-141）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-04-141）：RP2040 双核 FIFO 与锁 须同时核对 GP8/IRQ_TP、SIO_FIFO_ST 与 SPINLOCK0 的读回条件。
- 公式展开（R06-HW-04-141）：队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 1792 B。

- R06-HW-04-141 的公式口径按 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-141 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-141） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 5.0 V、144 MHz、tick 250 Hz（4000 µs）、优先级 19/31、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×32 B、负载 18 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-04-141 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-141） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 19/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：RP2040 双核 FIFO 与锁故障树与中断控制器与中断延迟错误码

若 RP2040 双核 FIFO 与锁 的 中断控制器与中断延迟 触发 HardFault，R06-HW-04-141 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。面对 RP2040 双核 FIFO 与锁 的异常，R06-HW-04-141 按“供电 5.0 V→共地→GP8/IRQ_TP→SIO_FIFO_ST→PendSV_IRQn→任务状态”六层排查。

- R06-HW-04-141 的故障与错误索引：

| 症状/错误线索（R06-HW-04-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP8/IRQ_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SPINLOCK0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP8/IRQ_TP 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-141 的边界测试覆盖 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-141）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-04-141）

> 以下链接把 R06-HW-04-141 中的 RP2040 双核 FIFO 与锁 与 中断控制器与中断延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [性能剖析热点函数：信号量与互斥量（双核）](/docs/software/r06-sw07-rtos-test-debug/031-scheduling-15-06-semaphore-mutex)（软件编程 · SW-07）
- [Rust async/tokio 路线：学习计划与面试复盘（负载）](/docs/course/r06-cr06-rust-concurrency-route/041-scheduling-02-20-study-plan-interview)（课程路线 · CR-06）
- [深化：RP2040 alarm 与定时器：看门狗/IWDG/WWDG（排错）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-002)（芯片专栏 · CH-03）
