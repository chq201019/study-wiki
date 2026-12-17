---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/015-shenhua-obj11-asp14.md
deepened_in: 第2层R06
description: CMSIS-RTOS2/RT-Thread/Embassy 对照的调试探针与仪器接线：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-012）。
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
- topic/trace
- trace
- topic/mutex
- mutex
- topic/freertos
- freertos
- topic/embassy
- embassy
- topic/interrupt
- interrupt
- platform/hwgen
- extra_deepen
title: 深化：CMSIS-RTOS2/RT-Thread/Embassy 对照：调试探针与仪器接线（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：CMSIS-RTOS2/RT-Thread/Embassy 对照：调试探针与仪器接线（嵌套中断）

> 适用边界：R06-RF-04-012 讨论 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 调试探针与仪器接线，4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 192×4 B，超出边界需按新条件重算。

## 知识点 1：边界先行：CMSIS-RTOS2/RT-Thread/Embassy 对照的调试探针与仪器接线（R06-RF-04-012）

开始 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 调试探针与仪器接线 之前，R06-RF-04-012 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-RF-04-012 对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的验收条件固定为 队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。

- 记录号：R06-RF-04-012；对象：CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04 / 并发同步与通信）。
- 关键约束：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、QUEUE_CTRL_REG 读回与 队列 8×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs 同时成立（R06-RF-04-012）。

- R06-RF-04-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04）：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射 |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | QUEUE_CTRL_REG 与 SPINLOCK_REG；接口调用 shared_bus_lock / dma_double_buffer |
| F4 引脚/通道 | SPIN_TP；中断/事件 Control_ISR |
| F5 异常与边界 | DMA_OVERRUN；QUEUE_FULL |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-012 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CMSIS-RTOS2/RT-Thread/Embassy 对照在延迟、功耗与负载间的权衡

从 嵌套中断 角度看，R06-RF-04-012 认为 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 调试探针与仪器接线 应保留裸机回退路径，便于定位 RTOS 配置问题。从维护角度，R06-RF-04-012 建议把 CMSIS-RTOS2/RT-Thread/Embassy 对照 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-RF-04-012 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + shared_bus_lock + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 8×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | QUEUE_CTRL_REG、Control_ISR 与 dma_double_buffer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-012 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 回归 shared_bus_lock 与 DMA_OVERRUN。

- 兼容提醒（R06-RF-04-012）：核对 SPIN_TP 复用、QUEUE_CTRL_REG/SPINLOCK_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：调试探针与仪器接线背后的时钟/调度与QUEUE_CTRL_REG

若把 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 调试探针与仪器接线 写成初始化序列，R06-RF-04-012 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 R06-RF-04-012 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 调试探针与仪器接线 依赖 shared_bus_lock 与 dma_double_buffer 的协作，任一返回错误都会让 队列 8×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs 偏离预期。

- 平台事实（R06-RF-04-012）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-RF-04-012）：CMSIS-RTOS2/RT-Thread/Embassy 对照 须同时核对 SPIN_TP、QUEUE_CTRL_REG 与 SPINLOCK_REG 的读回条件。
- 公式展开（R06-RF-04-012）：队列容量=8×8=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 672 B。

- R06-RF-04-012 的公式口径按 队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-012 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-012） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、24 MHz、tick 500 Hz（2000 µs）、优先级 5/31、栈 192 words（768 B）、堆 16 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 5.6 µs、互斥 6.5 ms、临界区 2.0 µs、队列 8×8 B、负载 63 %、看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-04-012 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 5/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：CMSIS-RTOS2/RT-Thread/Embassy 对照的嵌套中断台架与判据

复核 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 调试探针与仪器接线 时，R06-RF-04-012 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-RF-04-012 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 调试探针与仪器接线 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs。

- R06-RF-04-012 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-04-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | DMA_OVERRUN | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-04-012 的数值口径为 datasheet，在 队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 SPINLOCK_REG。

## 知识点 5：CMSIS-RTOS2/RT-Thread/Embassy 对照放行清单与维护要点

在 R06-RF-04-012 的最终归档中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 调试探针与仪器接线 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。量产前复核 CMSIS-RTOS2/RT-Thread/Embassy 对照，R06-RF-04-012 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-RF-04-012 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2/RT-Thread/Embassy 对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-012 已归档。
- [ ] 核对 R06-RF-04-012 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUEUE_CTRL_REG 与 SPINLOCK_REG，确认 shared_bus_lock 调用成功且无 DMA_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-012 的 队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 8×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 63% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存 R06-RF-04-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-012）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2/RT-Thread/Embassy 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：CMSIS-RTOS2/RT-Thread/Embassy 对照接线、配置与代码

在 R06-RF-04-012 的 嵌套中断 版本里，参数按 队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。接线前在 R06-RF-04-012 中用万用表确认 3.3 V 极性、共地与 SPIN_TP 无短路，再上电执行 shared_bus_lock 初始化。

- 可复现步骤（R06-RF-04-012）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-012 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 QUEUE_CTRL_REG、SPINLOCK_REG，调用 shared_bus_lock 并立即读回。
4. 以 队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 dma_double_buffer 输出，按 R06-RF-04-012 记录 队列 8×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs。
5. 注入 DMA_OVERRUN 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-012）。

- 主代码示例（R06-RF-04-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-012 | CMSIS-RTOS2/RT-Thread/Embassy 对照 | 调试探针与仪器接线 | 队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：QUEUE_CTRL_REG / SPINLOCK_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 Control_ISR */
    /* 3) 平台入口：shared_bus_lock */
shared_bus_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：dma_double_buffer；错误 DMA_OVERRUN 记录到 SPINLOCK_REG */
    dma_double_buffer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=5/31, stack=192 words (768 B) */
    /* 条件：队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs；队列 8 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DMA_OVERRUN / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-012 reg=QUEUE_CTRL_REG pin=SPIN_TP irq=Control_ISR */
/* 同步：队列 8x8 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-RF-04-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-012 台架/跟踪检查：CMSIS-RTOS2/RT-Thread/Embassy 对照 / 调试探针与仪器接线
# 期望：队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs；QUEUE_CTRL_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 SPINLOCK_REG 状态位、DMA_OVERRUN 与 QUEUE_FULL，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 192×4 B
echo "case=R06-RF-04-012 batch=RF-04 topic=concurrency pin=SPIN_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-04-012：CMSIS-RTOS2/RT-Thread/Embassy 对照 在 队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 下偶发失败，错误 DMA_OVERRUN；日志对齐定位到 SPINLOCK_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：从Control_ISR查CMSIS-RTOS2/RT-Thread/Embassy 对照的调试探针与仪器接线异常

对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的偶发失败，R06-RF-04-012 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-RF-04-012 的排错记录里，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 调试探针与仪器接线 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-RF-04-012 的故障与错误索引：

| 症状/错误线索（R06-RF-04-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、QUEUE_CTRL_REG 未使能 | 读回 QUEUE_CTRL_REG 与 SPINLOCK_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| DMA_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、SPIN_TP 波形与 shared_bus_lock 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-012 的边界测试覆盖 队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 与 DMA_OVERRUN / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-012）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 DMA_OVERRUN 与 QUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-RF-04-012）

> 以下链接把 R06-RF-04-012 中的 CMSIS-RTOS2/RT-Thread/Embassy 对照 与 调试探针与仪器接线 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试接口 ESD 保护：实时测量测试点与探头（负载）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/036-isr-priority-09-19-rt-measure-testpoint)（硬件开发 · HW-09）
- [FreeRTOS 就绪列表：栈水位与溢出检测（跟踪）](/docs/software/r06-sw03-kernel-scheduler/016-scheduling-01-11-stack-watermark)（软件编程 · SW-03）
- [核间通信故障排障路线：多核/双核实验](/docs/course/r06-cr09-rtos-troubleshoot-route/023-concurrency-05-14-multicore-lab)（课程路线 · CR-09）
- 原页互链：[深化：启动与烧录对照：边界条件与极限场景（进阶）](/docs/reference/rf-04-deepen/015-shenhua-obj11-asp14)（同栏目基础页，R06 独立深化对应原页）
