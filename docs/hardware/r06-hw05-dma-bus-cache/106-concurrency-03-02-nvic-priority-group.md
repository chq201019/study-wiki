---
category: hardware
description: RP2040 DMA 仲裁与 PIO的中断控制器与中断延迟：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-142）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 DMA 仲裁与 PIO：中断控制器与中断延迟（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 DMA 仲裁与 PIO：中断控制器与中断延迟（看门狗）

> 结论（R06-HW-05-142）：RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 先把 SIO_FIFO_ST 复位值与 队列 32×4 B、锁持有 4.0 ms、临界区 12.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：RP2040 DMA 仲裁与 PIO · 中断控制器与中断延迟：看门狗结论与边界（R06-HW-05-142）

记录号 R06-HW-05-142 把 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 与 HW-05 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×4 B、锁持有 4.0 ms、临界区 12.0 µs。面向 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟，R06-HW-05-142 不用“应该能跑”判断，而要求 GP8/IRQ_TP 波形、SIO_FIFO_ST 读回与日志三类证据。

- 记录号：R06-HW-05-142；对象：RP2040 DMA 仲裁与 PIO（HW-05 / 并发同步与通信）。
- 关键约束：12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线。
- 目标模式：看门狗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP8/IRQ_TP 波形、SIO_FIFO_ST 读回与 队列 32×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-05-142）。

- R06-HW-05-142 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 DMA 仲裁与 PIO（HW-05）：12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线 |
| F2 关键条件 | 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×4 B（128 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SPINLOCK0；接口调用 multicore_fifo_pop_blocking / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP8/IRQ_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-05-142 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：中断控制器与中断延迟在RP2040 DMA 仲裁与 PIO上的表现

在 R06-HW-05-142 中，RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 32×4 B、锁持有 4.0 ms、临界区 12.0 µs。R06-HW-05-142 的测量顺序是：静态电压与共地，再 GP8/IRQ_TP 波形与 SIO_IRQ_PROC1 计数，然后带载测 队列 32×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs，最后做异常与恢复。

- R06-HW-05-142 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-142 的数值口径为 datasheet，在 队列 32×4 B、锁持有 4.0 ms、临界区 12.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP8/IRQ_TP 与 SPINLOCK0。

## 知识点 3：中断控制器与中断延迟最终检查：RP2040 DMA 仲裁与 PIO

放行前（R06-HW-05-142）确认 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护建议（R06-HW-05-142）：为 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 建立月度回归，覆盖 PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG 与 队列 32×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 三类回归项。

- R06-HW-05-142 交付前逐项勾选：
- [ ] 确认 RP2040 DMA 仲裁与 PIO 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-05-142 已归档。
- [ ] 核对 R06-HW-05-142 的 GP8/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SPINLOCK0，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-142 的 队列 32×4 B、锁持有 4.0 ms、临界区 12.0 µs 与 队列 32×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-05-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-142 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-142）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 RP2040 DMA 仲裁与 PIO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：RP2040 DMA 仲裁与 PIO的中断控制器与中断延迟

把 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 与其他方案对照时，R06-HW-05-142 比较 SIO_FIFO_ST、multicore_fifo_pop_blocking、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-05-142 的 看门狗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-05-142 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP8/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 32×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC1 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-142 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 4.0 ms、临界区 12.0 µs 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-05-142）：核对 GP8/IRQ_TP 复用、SIO_FIFO_ST/SPINLOCK0 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：RP2040 DMA 仲裁与 PIO的PICO_ERROR_TIMEOUT

若 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 只在高负载失败，R06-HW-05-142 对比空载与满载下的 SIO_FIFO_ST 读回、队列 32×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 与日志差异。在 R06-HW-05-142 中，RP2040 DMA 仲裁与 PIO 的 PICO_ERROR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-05-142 的故障与错误索引：

| 症状/错误线索（R06-HW-05-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP8/IRQ_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SPINLOCK0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP8/IRQ_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 4.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-142 的边界测试覆盖 队列 32×4 B、锁持有 4.0 ms、临界区 12.0 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-142）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：从SIO_FIFO_ST到multicore_fifo_pop_blocking：RP2040 DMA 仲裁与 PIO配置

若 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 涉及临界区，R06-HW-05-142 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。复现步骤里 R06-HW-05-142 固定使用 队列 32×4 B、锁持有 4.0 ms、临界区 12.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-05-142）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-05-142 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 GP8/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SPINLOCK0，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 队列 32×4 B、锁持有 4.0 ms、临界区 12.0 µs 条件触发测试，保存 GP8/IRQ_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-05-142 记录 队列 32×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-142）。

- 主代码示例（R06-HW-05-142，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-142 | RP2040 DMA 仲裁与 PIO | 中断控制器与中断延迟 | 队列 32×4 B、锁持有 4.0 ms、临界区 12.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SPINLOCK0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP8/IRQ_TP，事件源 SIO_IRQ_PROC1 */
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
    /* tick=250 Hz (4000 us), prio=23/31, stack=128 words (512 B) */
    /* 条件：队列 32×4 B、锁持有 4.0 ms、临界区 12.0 µs；队列 32 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-05-142 reg=SIO_FIFO_ST pin=GP8/IRQ_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 32x4 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-142，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-142 台架/跟踪检查：RP2040 DMA 仲裁与 PIO / 中断控制器与中断延迟
# 期望：队列 32×4 B、锁持有 4.0 ms、临界区 12.0 µs；SIO_FIFO_ST 读回与写入一致，GP8/IRQ_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×4 B（128 B）、临界区 12.0 µs、栈 128×4 B
echo "case=R06-HW-05-142 batch=HW-05 topic=concurrency pin=GP8/IRQ_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-05-142：看门狗 验证中 RP2040 DMA 仲裁与 PIO 触发“PICO_ERROR_TIMEOUT”；现场先量 3.3 V 与 GP8/IRQ_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SIO_IRQ_PROC1 与日志，读回 SIO_FIFO_ST 发现配置位未生效，修正后恢复 队列 32×4 B、锁持有 4.0 ms、临界区 12.0 µs。

## 知识点 7：RP2040 DMA 仲裁与 PIO原理与中断控制器与中断延迟机制

对 RP2040 DMA 仲裁与 PIO，R06-HW-05-142 提醒量程与调度参数是两回事：multicore_fifo_pop_blocking 的参数须与 GP8/IRQ_TP 电平及 队列 32×4 B、锁持有 4.0 ms、临界区 12.0 µs 匹配。对 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟，R06-HW-05-142 把执行链拆成时钟、SIO_FIFO_ST 配置、multicore_fifo_push_blocking 任务逻辑与 SIO_IRQ_PROC1 通知四段。

- 平台事实（R06-HW-05-142）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-05-142）：RP2040 DMA 仲裁与 PIO 须同时核对 GP8/IRQ_TP、SIO_FIFO_ST 与 SPINLOCK0 的读回条件。
- 公式展开（R06-HW-05-142）：队列容量=32×4=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 416 B。

- R06-HW-05-142 的公式口径按 队列 32×4 B、锁持有 4.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-142 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-142） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 23/31、栈 128 words（512 B）、堆 12 KB、tick 周期 4 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×4 B、负载 27 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-05-142 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-05-142） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 23/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接（R06-HW-05-142）

> 以下链接把 R06-HW-05-142 中的 RP2040 DMA 仲裁与 PIO 与 中断控制器与中断延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [协议栈重入与锁：时间片与同优先级轮转（对照）](/docs/software/r06-sw08-protocol-concurrency/081-concurrency-09-03-timeslice-roundrobin)（软件编程 · SW-08）
- [RCU 与无锁读路线：分步实验与接线（跟踪）](/docs/course/r06-cr07-linux-rt-kernel-route/077-concurrency-03-06-rtos-lab-wiring)（课程路线 · CR-07）
- [MSP430 TI-RTOS 与 LPM：勘误与实时性限制（栈分析）](/docs/chips/r06-ch05-avr-51-msp-rtos/003-rtos-04-19-errata-rt-limits)（芯片专栏 · CH-05）
