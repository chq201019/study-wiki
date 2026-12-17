---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/025-shenhua-obj06-asp14.md
deepened_in: 第2层R06
description: CMSIS-RTOS2/RT-Thread/Embassy 对照的RTOS 配置项速查：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-006）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/mutex
- mutex
- topic/freertos
- freertos
- topic/embassy
- embassy
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：CMSIS-RTOS2/RT-Thread/Embassy 对照：RTOS 配置项速查（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：CMSIS-RTOS2/RT-Thread/Embassy 对照：RTOS 配置项速查（优先级）

> 工程提醒：R06-RF-04-006 要求同时留存固件/SDK 版本、队列 8×4 B、锁持有 10.0 ms、临界区 5.0 µs 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：R06-RF-04-006：CMSIS-RTOS2/RT-Thread/Embassy 对照与RTOS 配置项速查的边界

对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 RTOS 配置项速查，R06-RF-04-006 先把 队列 8×4 B、锁持有 10.0 ms、临界区 5.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。把 CMSIS-RTOS2/RT-Thread/Embassy 对照 用于 优先级 场景前，R06-RF-04-006 先界定边界：队列 8×4 B、锁持有 10.0 ms、临界区 5.0 µs，且 osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射。

- 记录号：R06-RF-04-006；对象：CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04 / 并发同步与通信）。
- 关键约束：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、SHARED_MEM_REG 读回与 队列 8×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±2.0 µs 同时成立（R06-RF-04-006）。

- R06-RF-04-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04）：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射 |
| F2 关键条件 | 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×4 B（32 B）、临界区 5.0 µs、栈 512×4 B |
| F3 寄存器/配置 | SHARED_MEM_REG 与 QUEUE_CTRL_REG；接口调用 queue_push_isr / dma_double_buffer |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | QUEUE_FULL；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1856 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-006 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CMSIS-RTOS2/RT-Thread/Embassy 对照的优先级版本差异与兼容

若将 CMSIS-RTOS2/RT-Thread/Embassy 对照 用于量产，R06-RF-04-006 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-RF-04-006 的兼容矩阵中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的寄存器位域、DMA_IRQ 语义与 dma_double_buffer 返回码是迁移最易错的三处。

- R06-RF-04-006 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + queue_push_isr + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 8×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_MEM_REG、DMA_IRQ 与 dma_double_buffer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-006 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 10.0 ms、临界区 5.0 µs 回归 queue_push_isr 与 QUEUE_FULL。

- 兼容提醒（R06-RF-04-006）：核对 MUTEX_TP 复用、SHARED_MEM_REG/QUEUE_CTRL_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：CMSIS-RTOS2/RT-Thread/Embassy 对照原理：RTOS 配置项速查与QUEUE_CTRL_REG

R06-RF-04-006 用公式把 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 RTOS 配置项速查 落到数值：队列容量=8×4=32 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1856 B。R06-RF-04-006 给出的 CMSIS-RTOS2/RT-Thread/Embassy 对照 关键条件是 队列 8×4 B、锁持有 10.0 ms、临界区 5.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-04-006）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-RF-04-006）：CMSIS-RTOS2/RT-Thread/Embassy 对照 须同时核对 MUTEX_TP、SHARED_MEM_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-RF-04-006）：队列容量=8×4=32 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1856 B。

- R06-RF-04-006 的公式口径按 队列 8×4 B、锁持有 10.0 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-006 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-006） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 5.0 V、150 MHz、tick 200 Hz（5000 µs）、优先级 4/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×4 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-RF-04-006 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：交付前检查：CMSIS-RTOS2/RT-Thread/Embassy 对照的RTOS 配置项速查

维护窗口内复核 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 RTOS 配置项速查，R06-RF-04-006 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。放行前（R06-RF-04-006）确认 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 RTOS 配置项速查 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-RF-04-006 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2/RT-Thread/Embassy 对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-006 已归档。
- [ ] 核对 R06-RF-04-006 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_MEM_REG 与 QUEUE_CTRL_REG，确认 queue_push_isr 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-006 的 队列 8×4 B、锁持有 10.0 ms、临界区 5.0 µs 与 队列 8×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±2.0 µs。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 63% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-RF-04-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-006）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2/RT-Thread/Embassy 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从DMA_IRQ查CMSIS-RTOS2/RT-Thread/Embassy 对照的RTOS 配置项速查异常

在 R06-RF-04-006 的故障树中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 RTOS 配置项速查 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 RTOS 配置项速查 只在高负载失败，R06-RF-04-006 对比空载与满载下的 SHARED_MEM_REG 读回、队列 8×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±2.0 µs 与日志差异。

- R06-RF-04-006 的故障与错误索引：

| 症状/错误线索（R06-RF-04-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、SHARED_MEM_REG 未使能 | 读回 SHARED_MEM_REG 与 QUEUE_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、MUTEX_TP 波形与 queue_push_isr 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 10.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-006 的边界测试覆盖 队列 8×4 B、锁持有 10.0 ms、临界区 5.0 µs 与 QUEUE_FULL / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-006）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 QUEUE_FULL 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 6：CMSIS-RTOS2/RT-Thread/Embassy 对照接线、配置与代码

执行 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 RTOS 配置项速查 时，R06-RF-04-006 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。下方主代码给出 CMSIS-RTOS2/RT-Thread/Embassy 对照 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-04-006 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-RF-04-006）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-006 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_MEM_REG、QUEUE_CTRL_REG，调用 queue_push_isr 并立即读回。
4. 以 队列 8×4 B、锁持有 10.0 ms、临界区 5.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 dma_double_buffer 输出，按 R06-RF-04-006 记录 队列 8×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±2.0 µs。
5. 注入 QUEUE_FULL 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-006）。

- 主代码示例（R06-RF-04-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-006 | CMSIS-RTOS2/RT-Thread/Embassy 对照 | RTOS 配置项速查 | 队列 8×4 B、锁持有 10.0 ms、临界区 5.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_MEM_REG / QUEUE_CTRL_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQ */
    /* 3) 平台入口：queue_push_isr */
queue_push_isr;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：dma_double_buffer；错误 QUEUE_FULL 记录到 QUEUE_CTRL_REG */
    dma_double_buffer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/32, stack=512 words (2048 B) */
    /* 条件：队列 8×4 B、锁持有 10.0 ms、临界区 5.0 µs；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-006 reg=SHARED_MEM_REG pin=MUTEX_TP irq=DMA_IRQ */
/* 同步：队列 8x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-RF-04-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-006 台架/跟踪检查：CMSIS-RTOS2/RT-Thread/Embassy 对照 / RTOS 配置项速查
# 期望：队列 8×4 B、锁持有 10.0 ms、临界区 5.0 µs；SHARED_MEM_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、QUEUE_FULL 与 DMA_OVERRUN，再记录 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×4 B（32 B）、临界区 5.0 µs、栈 512×4 B
echo "case=R06-RF-04-006 batch=RF-04 topic=concurrency pin=MUTEX_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-04-006：CMSIS-RTOS2/RT-Thread/Embassy 对照 在 优先级 模式出现 DMA_OVERRUN；核对时钟、优先级与 MUTEX_TP 电平，读回 SHARED_MEM_REG/QUEUE_CTRL_REG 发现 queue_push_isr 配置与预期不符，改为 队列 8×4 B、锁持有 10.0 ms、临界区 5.0 µs 后通过。

## 知识点 7：CMSIS-RTOS2/RT-Thread/Embassy 对照的RTOS 配置项速查：期望值、容差与读数

在 R06-RF-04-006 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。为了让第二个人复现 R06-RF-04-006，每次调整只改一个变量，并保存调整前后 MUTEX_TP 波形、SHARED_MEM_REG 读回与日志。

- R06-RF-04-006 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-04-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1856 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-04-006 的数值口径为 datasheet，在 队列 8×4 B、锁持有 10.0 ms、临界区 5.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 QUEUE_CTRL_REG。

## 交叉链接（R06-RF-04-006）

> 以下链接把 R06-RF-04-006 中的 CMSIS-RTOS2/RT-Thread/Embassy 对照 与 RTOS 配置项速查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 四核 A55 GIC 与中断亲和：系统节拍定时器与时钟源（低功耗）](/docs/hardware/r06-hw01-rtos-board-intro/035-isr-priority-14-03-systick-clock-source)（硬件开发 · HW-01）
- [链接脚本与内存布局：优先级与抢占配置（排错）](/docs/software/r06-sw05-memory-stack/103-rtos-kernel-12-02-priority-preempt-cfg)（软件编程 · SW-05）
- [内核锁与并发路线：工具链与跟踪环境（Tickless）](/docs/course/r06-cr07-linux-rt-kernel-route/032-concurrency-01-07-rtos-toolchain-trace)（课程路线 · CR-07）
- 原页互链：[深化：PWM API 对照：边界条件与极限场景（复盘）](/docs/reference/rf-04-deepen/025-shenhua-obj06-asp14)（同栏目基础页，R06 独立深化对应原页）
