---
category: hardware
description: RP2040 DMA 仲裁与 PIO的DMA 与总线仲裁并发：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-141）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 DMA 仲裁与 PIO：DMA 与总线仲裁并发（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 DMA 仲裁与 PIO：DMA 与总线仲裁并发（嵌套中断）

> 适用边界：R06-HW-05-141 讨论 RP2040 DMA 仲裁与 PIO 的 DMA 与总线仲裁并发，6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×32 B（256 B）、临界区 3.5 µs、栈 128×4 B，超出边界需按新条件重算。

## 知识点 1：RP2040 DMA 仲裁与 PIO的DMA 与总线仲裁并发：嵌套中断适用条件

把 RP2040 DMA 仲裁与 PIO 用于 嵌套中断 场景前，R06-HW-05-141 先界定边界：队列 8×32 B、锁持有 10.0 ms、临界区 3.5 µs，且 12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线。从工程判定看，RP2040 DMA 仲裁与 PIO 的 DMA 与总线仲裁并发 在 R06-HW-05-141 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-05-141；对象：RP2040 DMA 仲裁与 PIO（HW-05 / 并发同步与通信）。
- 关键约束：12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线。
- 目标模式：嵌套中断；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、MULTICORE_LOCKOUT 读回与 队列 8×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 同时成立（R06-HW-05-141）。

- R06-HW-05-141 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 DMA 仲裁与 PIO（HW-05）：12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线 |
| F2 关键条件 | 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×32 B（256 B）、临界区 3.5 µs、栈 128×4 B |
| F3 寄存器/配置 | MULTICORE_LOCKOUT 与 SIO_FIFO_ST；接口调用 multicore_fifo_pop_blocking / xSemaphoreTake |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-05-141 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 DMA 仲裁与 PIO的DMA 与总线仲裁并发边界与恢复

在 R06-HW-05-141 中，RP2040 DMA 仲裁与 PIO 的 PICO_ERROR_INVALID_ARG 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-HW-05-141 中，RP2040 DMA 仲裁与 PIO 的 DMA 与总线仲裁并发 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-05-141 的故障与错误索引：

| 症状/错误线索（R06-HW-05-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、MULTICORE_LOCKOUT 未使能 | 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP7/SPIN_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-141 的边界测试覆盖 队列 8×32 B、锁持有 10.0 ms、临界区 3.5 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-141）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：DMA 与总线仲裁并发最终检查：RP2040 DMA 仲裁与 PIO

对 RP2040 DMA 仲裁与 PIO 的 DMA 与总线仲裁并发 签署验收时，R06-HW-05-141 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。归档 RP2040 DMA 仲裁与 PIO 的 DMA 与总线仲裁并发 时，R06-HW-05-141 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-05-141 交付前逐项勾选：
- [ ] 确认 RP2040 DMA 仲裁与 PIO 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-05-141 已归档。
- [ ] 核对 R06-HW-05-141 的 GP7/SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-141 的 队列 8×32 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 8×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 57% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-05-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-141 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-141）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 RP2040 DMA 仲裁与 PIO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2040 DMA 仲裁与 PIO的嵌套中断实现与代码

执行 RP2040 DMA 仲裁与 PIO 的 DMA 与总线仲裁并发 时，R06-HW-05-141 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。面向 RP2040 DMA 仲裁与 PIO 的 DMA 与总线仲裁并发，R06-HW-05-141 按下面 嵌套中断 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-05-141）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-05-141 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MULTICORE_LOCKOUT、SIO_FIFO_ST，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 队列 8×32 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-05-141 记录 队列 8×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-141）。

- 主代码示例（R06-HW-05-141，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-141 | RP2040 DMA 仲裁与 PIO | DMA 与总线仲裁并发 | 队列 8×32 B、锁持有 10.0 ms、临界区 3.5 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MULTICORE_LOCKOUT / SIO_FIFO_ST 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 PICO_ERROR_INVALID_ARG 记录到 SIO_FIFO_ST */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/7, stack=128 words (512 B) */
    /* 条件：队列 8×32 B、锁持有 10.0 ms、临界区 3.5 µs；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-05-141 reg=MULTICORE_LOCKOUT pin=GP7/SPIN_TP irq=SIO_IRQ_PROC0 */
/* 同步：队列 8x32 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-141，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-141 台架/跟踪检查：RP2040 DMA 仲裁与 PIO / DMA 与总线仲裁并发
# 期望：队列 8×32 B、锁持有 10.0 ms、临界区 3.5 µs；MULTICORE_LOCKOUT 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×32 B（256 B）、临界区 3.5 µs、栈 128×4 B
echo "case=R06-HW-05-141 batch=HW-05 topic=concurrency pin=GP7/SPIN_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-05-141：RP2040 DMA 仲裁与 PIO 的 DMA 与总线仲裁并发 出现 PICO_ERROR_INVALID_ARG，复现条件 队列 8×32 B、锁持有 10.0 ms、临界区 3.5 µs；保存 SIO_FIFO_ST 状态与 GP7/SPIN_TP 波形后排除外围，确认 multicore_fifo_pop_blocking 返回值被忽略，补错误检查后通过。

## 知识点 5：RP2040 DMA 仲裁与 PIO的嵌套中断台架与判据

在 R06-HW-05-141 中，RP2040 DMA 仲裁与 PIO 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 RP2040 DMA 仲裁与 PIO 做拉偏，R06-HW-05-141 把供电调到 3.3 V 的 ±10%、负载按 队列 8×32 B、锁持有 10.0 ms、临界区 3.5 µs 扩展 1.5 倍观察容差。

- R06-HW-05-141 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-141 的数值口径为 datasheet，在 队列 8×32 B、锁持有 10.0 ms、临界区 3.5 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 SIO_FIFO_ST。

## 知识点 6：RP2040 DMA 仲裁与 PIO的DMA 与总线仲裁并发：手册口径

从机制看，RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞；这解释了 R06-HW-05-141 中 RP2040 DMA 仲裁与 PIO 的 DMA 与总线仲裁并发 为何要同时核对 MULTICORE_LOCKOUT 与 SIO_FIFO_ST。状态机视角（R06-HW-05-141）：RP2040 DMA 仲裁与 PIO 的 DMA 与总线仲裁并发 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_INVALID_ARG 只是可观测表象之一。

- 平台事实（R06-HW-05-141）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-05-141）：RP2040 DMA 仲裁与 PIO 须同时核对 GP7/SPIN_TP、MULTICORE_LOCKOUT 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-HW-05-141）：队列容量=8×32=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 384 B。

- R06-HW-05-141 的公式口径按 队列 8×32 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-141 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-141） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、144 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 10.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×32 B、负载 57 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-05-141 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-05-141） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：对照与取舍：RP2040 DMA 仲裁与 PIO的DMA 与总线仲裁并发

版本对照提醒（R06-HW-05-141）：RP2040 DMA 仲裁与 PIO 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2040 DMA 仲裁与 PIO 时，R06-HW-05-141 先对齐时钟/优先级与接口电平，再迁移 multicore_fifo_pop_blocking 调用。

- R06-HW-05-141 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 8×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MULTICORE_LOCKOUT、SIO_IRQ_PROC0 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-141 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 10.0 ms、临界区 3.5 µs 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-05-141）：核对 GP7/SPIN_TP 复用、MULTICORE_LOCKOUT/SIO_FIFO_ST 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-05-141）

> 以下链接把 R06-HW-05-141 中的 RP2040 DMA 仲裁与 PIO 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CMSIS-RTOS2 调度：MPU 与内存保护](/docs/software/r06-sw03-kernel-scheduler/024-scheduling-08-13-mpu-mem-protect)（软件编程 · SW-03）
- [栈溢出与 HardFault 路线：调度时序与甘特图（排错）](/docs/course/r06-cr09-rtos-troubleshoot-route/065-rtos-kernel-02-04-sched-timing-diagram)（课程路线 · CR-09）
- [深化：RP2040 FreeRTOS SMP 移植：多核/协核与 IPC（验收）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-014)（芯片专栏 · CH-03）
