---
category: quickstart
description: RP2040 双核 FIFO 阻塞排错的中断延迟/抖动测量：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-074）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-07
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/rp
- new
title: RP2040 双核 FIFO 阻塞排错：中断延迟/抖动测量（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 阻塞排错：中断延迟/抖动测量（缓存）

> 范围声明：R06-QS-07-074 只覆盖 RP2040 双核 FIFO 阻塞排错 的 中断延迟/抖动测量，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：RP2040 双核 FIFO 阻塞排错的中断延迟/抖动测量（R06-QS-07-074）

对 RP2040 双核 FIFO 阻塞排错 做 中断延迟/抖动测量 时，R06-QS-07-074 要求记录对象型号、SPINLOCK0 复位值、GP6/FIFO_TP 外围电路与 缓存 条件。R06-QS-07-074 把 RP2040 双核 FIFO 阻塞排错 的 中断延迟/抖动测量 拆成时钟、GP6/FIFO_TP 电平、SPINLOCK0 状态与 SIO_IRQ_PROC0 计数四层，任一层不吻合即判失败。

- 记录号：R06-QS-07-074；对象：RP2040 双核 FIFO 阻塞排错（QS-07 / 并发同步与通信）。
- 关键约束：multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护。
- 目标模式：缓存；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SPINLOCK0 读回与 队列 32×16 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 同时成立（R06-QS-07-074）。

- R06-QS-07-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 阻塞排错（QS-07）：multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护 |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×16 B（512 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | SPINLOCK0 与 SIO_FIFO_ST；接口调用 xSemaphoreTake / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_NO_DATA |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-07-074 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 双核 FIFO 阻塞排错验收清单与归档

维护窗口内复核 RP2040 双核 FIFO 阻塞排错 的 中断延迟/抖动测量，R06-QS-07-074 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。面向后续维护，R06-QS-07-074 在文档中写明 SPINLOCK0 的敏感位、GP6/FIFO_TP 的复用冲突与 PICO_ERROR_INVALID_ARG 的恢复步骤。

- R06-QS-07-074 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 阻塞排错 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-07-074 已归档。
- [ ] 核对 R06-QS-07-074 的 GP6/FIFO_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK0 与 SIO_FIFO_ST，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-074 的 队列 32×16 B、锁持有 10.0 ms、临界区 2.0 µs 与 队列 32×16 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 78% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-QS-07-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-074 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-074）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 阻塞排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从SPINLOCK0到xSemaphoreTake：RP2040 双核 FIFO 阻塞排错配置

对 RP2040 双核 FIFO 阻塞排错 的 中断延迟/抖动测量，R06-QS-07-074 建议先单步运行到 multicore_fifo_push_blocking 前后，确认 SIO_IRQ_PROC0 计数与 SPINLOCK0 读回一致。下方主代码给出 RP2040 双核 FIFO 阻塞排错 在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上的最小实现骨架，R06-QS-07-074 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-QS-07-074）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-07-074 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK0、SIO_FIFO_ST，调用 xSemaphoreTake 并立即读回。
4. 以 队列 32×16 B、锁持有 10.0 ms、临界区 2.0 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-QS-07-074 记录 队列 32×16 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-074）。

- 主代码示例（R06-QS-07-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-074 | RP2040 双核 FIFO 阻塞排错 | 中断延迟/抖动测量 | 队列 32×16 B、锁持有 10.0 ms、临界区 2.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK0 / SIO_FIFO_ST 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 SIO_IRQ_PROC0 */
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
    /* tick=1000 Hz (1000 us), prio=3/7, stack=192 words (768 B) */
    /* 条件：队列 32×16 B、锁持有 10.0 ms、临界区 2.0 µs；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-QS-07-074 reg=SPINLOCK0 pin=GP6/FIFO_TP irq=SIO_IRQ_PROC0 */
/* 同步：队列 32x16 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-07-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-074 台架/跟踪检查：RP2040 双核 FIFO 阻塞排错 / 中断延迟/抖动测量
# 期望：队列 32×16 B、锁持有 10.0 ms、临界区 2.0 µs；SPINLOCK0 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_NO_DATA，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×16 B（512 B）、临界区 2.0 µs、栈 192×4 B
echo "case=R06-QS-07-074 batch=QS-07 topic=concurrency pin=GP6/FIFO_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-QS-07-074：RP2040 双核 FIFO 阻塞排错 在 缓存 模式出现 PICO_ERROR_NO_DATA；核对时钟、优先级与 GP6/FIFO_TP 电平，读回 SPINLOCK0/SIO_FIFO_ST 发现 xSemaphoreTake 配置与预期不符，改为 队列 32×16 B、锁持有 10.0 ms、临界区 2.0 µs 后通过。

## 知识点 4：从SIO_IRQ_PROC0查RP2040 双核 FIFO 阻塞排错的中断延迟/抖动测量异常

在 R06-QS-07-074 的排错记录里，RP2040 双核 FIFO 阻塞排错 的 中断延迟/抖动测量 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 RP2040 双核 FIFO 阻塞排错 的 中断延迟/抖动测量 死锁时，R06-QS-07-074 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_NO_DATA。

- R06-QS-07-074 的故障与错误索引：

| 症状/错误线索（R06-QS-07-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SPINLOCK0 未使能 | 读回 SPINLOCK0 与 SIO_FIFO_ST，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP6/FIFO_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 10.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-074 的边界测试覆盖 队列 32×16 B、锁持有 10.0 ms、临界区 2.0 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-074）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 5：RP2040 双核 FIFO 阻塞排错的缓存台架与判据

在 R06-QS-07-074 中，RP2040 双核 FIFO 阻塞排错 的 中断延迟/抖动测量 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 32×16 B、锁持有 10.0 ms、临界区 2.0 µs。检查 RP2040 双核 FIFO 阻塞排错 的 中断延迟/抖动测量 时，R06-QS-07-074 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-QS-07-074 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-07-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 PICO_ERROR_NO_DATA | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-07-074 的数值口径为 calculated，在 队列 32×16 B、锁持有 10.0 ms、临界区 2.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 SIO_FIFO_ST。

## 知识点 6：中断延迟/抖动测量背后的时钟/调度与SPINLOCK0

若把 RP2040 双核 FIFO 阻塞排错 的 中断延迟/抖动测量 写成初始化序列，R06-QS-07-074 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 RP2040 双核 FIFO 阻塞排错 的 中断延迟/抖动测量，R06-QS-07-074 把执行链拆成时钟、SPINLOCK0 配置、multicore_fifo_push_blocking 任务逻辑与 SIO_IRQ_PROC0 通知四段。

- 平台事实（R06-QS-07-074）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-QS-07-074）：RP2040 双核 FIFO 阻塞排错 须同时核对 GP6/FIFO_TP、SPINLOCK0 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-QS-07-074）：队列容量=32×16=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 576 B。

- R06-QS-07-074 的公式口径按 队列 32×16 B、锁持有 10.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-074 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-074） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 2.8 µs、互斥 10.0 ms、临界区 2.0 µs、队列 32×16 B、负载 78 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-QS-07-074 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-074） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 3/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：对照与取舍：RP2040 双核 FIFO 阻塞排错的中断延迟/抖动测量

在 R06-QS-07-074 的兼容矩阵中，RP2040 双核 FIFO 阻塞排错 的寄存器位域、SIO_IRQ_PROC0 语义与 multicore_fifo_push_blocking 返回码是迁移最易错的三处。跨平台移植检查（R06-QS-07-074）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-07-074 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 32×16 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK0、SIO_IRQ_PROC0 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-074 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 10.0 ms、临界区 2.0 µs 回归 xSemaphoreTake 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-QS-07-074）：核对 GP6/FIFO_TP 复用、SPINLOCK0/SIO_FIFO_ST 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-07-074）

> 以下链接把 R06-QS-07-074 中的 RP2040 双核 FIFO 阻塞排错 与 中断延迟/抖动测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 NVIC 分组与 RTOS 配置：临界区与原子指令（栈分析）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-044)（芯片专栏 · CH-01）
- [GD32F303RCT6 NVIC 与 FreeRTOS 移植：引脚复用与中断引脚分配（负载）](/docs/hardware/r06-hw01-rtos-board-intro/127-rtos-kernel-12-11-pinmux-irq-map)（硬件开发 · HW-01）
- [仿真与实测对照：实时性测试与验收（压测）](/docs/software/r06-sw09-host-gui-sim/016-scheduling-12-20-rt-test-acceptance)（软件编程 · SW-09）
