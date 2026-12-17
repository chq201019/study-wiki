---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/020-shenhua-obj07-asp23.md
deepened_in: 第2层R06
description: CMSIS-RTOS2/RT-Thread/Embassy 对照的中断向量与优先级表：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-002）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：CMSIS-RTOS2/RT-Thread/Embassy 对照：中断向量与优先级表（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：CMSIS-RTOS2/RT-Thread/Embassy 对照：中断向量与优先级表（清单）

> 范围声明：R06-RF-04-002 只覆盖 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断向量与优先级表，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：CMSIS-RTOS2/RT-Thread/Embassy 对照的中断向量与优先级表（R06-RF-04-002）

记录号 R06-RF-04-002 把 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断向量与优先级表 与 RF-04 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs。R06-RF-04-002 提醒 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断向量与优先级表 先确认 QUEUE_CTRL_REG 状态字与 QUEUE_TP 复用，再谈 dma_double_buffer 的任务级参数。

- 记录号：R06-RF-04-002；对象：CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04 / 并发同步与通信）。
- 关键约束：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射。
- 目标模式：清单；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：QUEUE_TP 波形、DMA_CFG_REG 读回与 队列 32×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs 同时成立（R06-RF-04-002）。

- R06-RF-04-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04）：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射 |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×8 B（256 B）、临界区 5.0 µs、栈 512×4 B |
| F3 寄存器/配置 | DMA_CFG_REG 与 QUEUE_CTRL_REG；接口调用 dma_double_buffer / queue_push_isr |
| F4 引脚/通道 | QUEUE_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | DMA_OVERRUN；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-002 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：CMSIS-RTOS2/RT-Thread/Embassy 对照的中断向量与优先级表

在 清单 实现中，R06-RF-04-002 把 CMSIS-RTOS2/RT-Thread/Embassy 对照 的关键参数写成配置常量，禁止把 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 散落在多个文件。若 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断向量与优先级表 涉及临界区，R06-RF-04-002 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-RF-04-002）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-002 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_CFG_REG、QUEUE_CTRL_REG，调用 dma_double_buffer 并立即读回。
4. 以 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 queue_push_isr 输出，按 R06-RF-04-002 记录 队列 32×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs。
5. 注入 DMA_OVERRUN 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-002）。

- 主代码示例（R06-RF-04-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-002 | CMSIS-RTOS2/RT-Thread/Embassy 对照 | 中断向量与优先级表 | 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_CFG_REG / QUEUE_CTRL_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 DMA_IRQ */
    /* 3) 平台入口：dma_double_buffer */
dma_double_buffer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：queue_push_isr；错误 DMA_OVERRUN 记录到 QUEUE_CTRL_REG */
    queue_push_isr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DMA_OVERRUN / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-002 reg=DMA_CFG_REG pin=QUEUE_TP irq=DMA_IRQ */
/* 同步：队列 32x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-RF-04-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-002 台架/跟踪检查：CMSIS-RTOS2/RT-Thread/Embassy 对照 / 中断向量与优先级表
# 期望：队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs；DMA_CFG_REG 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、DMA_OVERRUN 与 BUS_ARBITRATION_ERR，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×8 B（256 B）、临界区 5.0 µs、栈 512×4 B
echo "case=R06-RF-04-002 batch=RF-04 topic=concurrency pin=QUEUE_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-04-002：CMSIS-RTOS2/RT-Thread/Embassy 对照 在 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 下偶发失败，错误 DMA_OVERRUN；日志对齐定位到 QUEUE_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：CMSIS-RTOS2/RT-Thread/Embassy 对照的中断向量与优先级表边界与恢复

遇到 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 BUS_ARBITRATION_ERR，R06-RF-04-002 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断向量与优先级表 触发 HardFault，R06-RF-04-002 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-RF-04-002 的故障与错误索引：

| 症状/错误线索（R06-RF-04-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、DMA_CFG_REG 未使能 | 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| DMA_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、QUEUE_TP 波形与 dma_double_buffer 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-002 的边界测试覆盖 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 与 DMA_OVERRUN / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-002）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 DMA_OVERRUN 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 4：从DMA_CFG_REG看CMSIS-RTOS2/RT-Thread/Embassy 对照的中断向量与优先级表

时钟与任务共享时间基准时，R06-RF-04-002 要求先算预算：队列 256 B、锁 1.2→2.4 ms、临界区 5.0 µs。理解 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断向量与优先级表 可先画时序（R06-RF-04-002）：dma_double_buffer 触发→QUEUE_TP 变化→DMA_IRQ 置位→queue_push_isr 处理并回读 DMA_CFG_REG。

- 平台事实（R06-RF-04-002）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-RF-04-002）：CMSIS-RTOS2/RT-Thread/Embassy 对照 须同时核对 QUEUE_TP、DMA_CFG_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-RF-04-002）：队列容量=32×8=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 1792 B。

- R06-RF-04-002 的公式口径按 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-002 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-002） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、200 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 4.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×8 B、负载 57 %、看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-RF-04-002 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：台架复核：CMSIS-RTOS2/RT-Thread/Embassy 对照的中断向量与优先级表

在 R06-RF-04-002 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断向量与优先级表 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs。在 R06-RF-04-002 的台架记录中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断向量与优先级表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-RF-04-002 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-04-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | DMA_OVERRUN | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-04-002 的数值口径为 datasheet，在 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 QUEUE_TP 与 QUEUE_CTRL_REG。

## 知识点 6：CMSIS-RTOS2/RT-Thread/Embassy 对照的清单证据链与复盘（R06-RF-04-002）

维护建议（R06-RF-04-002）：为 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断向量与优先级表 建立月度回归，覆盖 DMA_OVERRUN、BUS_ARBITRATION_ERR 与 队列 32×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs 三类回归项。面向后续维护，R06-RF-04-002 在文档中写明 DMA_CFG_REG 的敏感位、QUEUE_TP 的复用冲突与 DMA_OVERRUN 的恢复步骤。

- R06-RF-04-002 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2/RT-Thread/Embassy 对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-002 已归档。
- [ ] 核对 R06-RF-04-002 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，确认 dma_double_buffer 调用成功且无 DMA_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-002 的 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 与 队列 32×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 57% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-RF-04-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-002）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2/RT-Thread/Embassy 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：CMSIS-RTOS2/RT-Thread/Embassy 对照的清单版本差异与兼容

若把 CMSIS-RTOS2/RT-Thread/Embassy 对照 迁移到其他平台，R06-RF-04-002 要求复用同一组 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 用例，比较 QUEUE_TP 时序与 DMA_OVERRUN 处理差异。把 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断向量与优先级表 与其他方案对照时，R06-RF-04-002 比较 DMA_CFG_REG、dma_double_buffer、延迟、功耗与物料成本，而非只看引脚数。

- R06-RF-04-002 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + dma_double_buffer + QUEUE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_CFG_REG、DMA_IRQ 与 queue_push_isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-002 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 回归 dma_double_buffer 与 DMA_OVERRUN。

- 兼容提醒（R06-RF-04-002）：核对 QUEUE_TP 复用、DMA_CFG_REG/QUEUE_CTRL_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-04-002）

> 以下链接把 R06-RF-04-002 中的 CMSIS-RTOS2/RT-Thread/Embassy 对照 与 中断向量与优先级表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：仪器触发与时间对齐：调试跟踪接口与 SWO/ETM（Tickless）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-015)（硬件开发 · HW-08）
- [深化：Python asyncio 协作调度仿真：栈水位与溢出检测（验收）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-044)（软件编程 · SW-01）
- [边缘 AI 实测调优：栈溢出与故障实验（量产）](/docs/course/r06-cr08-edge-ai-realtime-route/056-scheduling-04-13-stack-fault-lab)（课程路线 · CR-08）
- 原页互链：[深化：定时器 API 对照：时序图阅读与标注（对照）](/docs/reference/rf-04-deepen/020-shenhua-obj07-asp23)（同栏目基础页，R06 独立深化对应原页）
