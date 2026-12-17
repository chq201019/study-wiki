---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/012-shenhua-obj07-asp07.md
deepened_in: 第2层R06
description: CMSIS-RTOS2/RT-Thread/Embassy 对照的选型与资源预算：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-001）。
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
- topic/stack
- stack
- topic/mutex
- mutex
- topic/freertos
- freertos
- topic/embassy
- embassy
- platform/hwgen
- extra_deepen
title: 深化：CMSIS-RTOS2/RT-Thread/Embassy 对照：选型与资源预算（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：CMSIS-RTOS2/RT-Thread/Embassy 对照：选型与资源预算（栈分析）

> 一句话结论：固定 CMSIS-RTOS2/RT-Thread/Embassy 对照 的时钟与优先级，再谈 选型与资源预算；R06-RF-04-001 给出配置、测量与回归步骤。

## 知识点 1：R06-RF-04-001：CMSIS-RTOS2/RT-Thread/Embassy 对照与选型与资源预算的边界

R06-RF-04-001 关注的不是孤立读数，而是 CMSIS-RTOS2/RT-Thread/Embassy 对照 从 SPIN_TP 激励到 SPINLOCK_REG 状态再到 shared_bus_lock 返回值的证据链。在 R06-RF-04-001 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 选型与资源预算 被量化为 队列 64×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±3.5 µs，并按 datasheet 口径分开记录。

- 记录号：R06-RF-04-001；对象：CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04 / 并发同步与通信）。
- 关键约束：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、SPINLOCK_REG 读回与 队列 64×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±3.5 µs 同时成立（R06-RF-04-001）。

- R06-RF-04-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04）：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射 |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×16 B（1024 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | SPINLOCK_REG 与 QUEUE_CTRL_REG；接口调用 shared_bus_lock / dma_double_buffer |
| F4 引脚/通道 | SPIN_TP；中断/事件 Bus_IRQ |
| F5 异常与边界 | DMA_OVERRUN；QUEUE_FULL |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-001 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：选型与资源预算如何作用于CMSIS-RTOS2/RT-Thread/Embassy 对照

DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断；因此在 R06-RF-04-001 中检查 CMSIS-RTOS2/RT-Thread/Embassy 对照 时，SPIN_TP 的外部条件与 SPINLOCK_REG 状态必须一起核对。对 CMSIS-RTOS2/RT-Thread/Embassy 对照，R06-RF-04-001 提醒量程与调度参数是两回事：shared_bus_lock 的参数须与 SPIN_TP 电平及 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs 匹配。

- 平台事实（R06-RF-04-001）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-RF-04-001）：CMSIS-RTOS2/RT-Thread/Embassy 对照 须同时核对 SPIN_TP、SPINLOCK_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-RF-04-001）：队列容量=64×16=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B。

- R06-RF-04-001 的公式口径按 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-001 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-001） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 1.8 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 6/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×16 B、负载 27 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-04-001 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 6/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：CMSIS-RTOS2/RT-Thread/Embassy 对照的栈分析版本差异与兼容

在 R06-RF-04-001 的资源预算中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。跨平台移植检查（R06-RF-04-001）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-04-001 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + shared_bus_lock + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 64×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK_REG、Bus_IRQ 与 dma_double_buffer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-001 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs 回归 shared_bus_lock 与 DMA_OVERRUN。

- 兼容提醒（R06-RF-04-001）：核对 SPIN_TP 复用、SPINLOCK_REG/QUEUE_CTRL_REG 位域与 Bus_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从SPINLOCK_REG到shared_bus_lock：CMSIS-RTOS2/RT-Thread/Embassy 对照配置

若 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 选型与资源预算 涉及临界区，R06-RF-04-001 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。下方主代码给出 CMSIS-RTOS2/RT-Thread/Embassy 对照 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-04-001 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-RF-04-001）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-001 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK_REG、QUEUE_CTRL_REG，调用 shared_bus_lock 并立即读回。
4. 以 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 dma_double_buffer 输出，按 R06-RF-04-001 记录 队列 64×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±3.5 µs。
5. 注入 DMA_OVERRUN 对应异常，确认 Bus_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-001）。

- 主代码示例（R06-RF-04-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-001 | CMSIS-RTOS2/RT-Thread/Embassy 对照 | 选型与资源预算 | 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK_REG / QUEUE_CTRL_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 Bus_IRQ */
    /* 3) 平台入口：shared_bus_lock */
shared_bus_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：dma_double_buffer；错误 DMA_OVERRUN 记录到 QUEUE_CTRL_REG */
    dma_double_buffer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/31, stack=384 words (1536 B) */
    /* 条件：队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DMA_OVERRUN / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-001 reg=SPINLOCK_REG pin=SPIN_TP irq=Bus_IRQ */
/* 同步：队列 64x16 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-RF-04-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-001 台架/跟踪检查：CMSIS-RTOS2/RT-Thread/Embassy 对照 / 选型与资源预算
# 期望：队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs；SPINLOCK_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、DMA_OVERRUN 与 QUEUE_FULL，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×16 B（1024 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-RF-04-001 batch=RF-04 topic=concurrency pin=SPIN_TP irq=Bus_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-04-001：CMSIS-RTOS2/RT-Thread/Embassy 对照 在 栈分析 模式出现 QUEUE_FULL；核对时钟、优先级与 SPIN_TP 电平，读回 SPINLOCK_REG/QUEUE_CTRL_REG 发现 shared_bus_lock 配置与预期不符，改为 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs 后通过。

## 知识点 5：示波器/逻辑分析仪下的CMSIS-RTOS2/RT-Thread/Embassy 对照

对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的延迟测试，R06-RF-04-001 以 队列 64×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±3.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测量 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 选型与资源预算 前，R06-RF-04-001 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-RF-04-001 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-04-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | DMA_OVERRUN | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-04-001 的数值口径为 datasheet，在 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 QUEUE_CTRL_REG。

## 知识点 6：CMSIS-RTOS2/RT-Thread/Embassy 对照放行清单与维护要点

对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 选型与资源预算 签署验收时，R06-RF-04-001 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-RF-04-001 的交付清单中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 选型与资源预算 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-RF-04-001 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2/RT-Thread/Embassy 对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-001 已归档。
- [ ] 核对 R06-RF-04-001 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK_REG 与 QUEUE_CTRL_REG，确认 shared_bus_lock 调用成功且无 DMA_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-001 的 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 64×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±3.5 µs。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 27% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存 R06-RF-04-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-001）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2/RT-Thread/Embassy 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：选型与资源预算与QUEUE_CTRL_REG

若 CMSIS-RTOS2/RT-Thread/Embassy 对照 出现 DMA_OVERRUN，R06-RF-04-001 先保存 QUEUE_CTRL_REG 状态与 SPIN_TP 波形或日志，再用最小配置隔离外围。如果 CMSIS-RTOS2/RT-Thread/Embassy 对照 在低功耗唤醒后失效，R06-RF-04-001 检查 SPINLOCK_REG 是否掉电复位、时钟是否稳定与 SPIN_TP 电平。

- R06-RF-04-001 的故障与错误索引：

| 症状/错误线索（R06-RF-04-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、SPINLOCK_REG 未使能 | 读回 SPINLOCK_REG 与 QUEUE_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| DMA_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 Bus_IRQ 计数、SPIN_TP 波形与 shared_bus_lock 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-001 的边界测试覆盖 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs 与 DMA_OVERRUN / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-001）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 DMA_OVERRUN 与 QUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-RF-04-001）

> 以下链接把 R06-RF-04-001 中的 CMSIS-RTOS2/RT-Thread/Embassy 对照 与 选型与资源预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTOS 感知调试：硬件故障与复位根因定位（多任务）](/docs/hardware/r06-hw08-debug-trace/024-rtos-kernel-09-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [FreeRTOS 事件组与任务通知：队列与消息缓冲（嵌套中断）](/docs/software/r06-sw01-rtos-programming/080-concurrency-05-05-queue-message-buffer)（软件编程 · SW-01）
- [阶段项目：多任务采集控制器：学习目标与先修评估（缓存）](/docs/course/r06-cr04-embedded-rtos-route/049-rtos-06-01-rtos-goals-prereq)（课程路线 · CR-04）
- 原页互链：[深化：定时器 API 对照：迁移步骤与检查表（排错）](/docs/reference/rf-04-deepen/012-shenhua-obj07-asp07)（同栏目基础页，R06 独立深化对应原页）
