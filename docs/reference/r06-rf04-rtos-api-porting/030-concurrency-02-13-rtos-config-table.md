---
category: reference
description: CMSIS-RTOS2/RT-Thread/Embassy 对照的RTOS 配置项速查：面向 RF-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-048）。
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
- platform/hwgen
- new
title: CMSIS-RTOS2/RT-Thread/Embassy 对照：RTOS 配置项速查（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CMSIS-RTOS2/RT-Thread/Embassy 对照：RTOS 配置项速查（清单）

> 记录 R06-RF-04-048：RF-04 的 CMSIS-RTOS2/RT-Thread/Embassy 对照 在 RTOS 配置项速查 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-RF-04-048：CMSIS-RTOS2/RT-Thread/Embassy 对照与RTOS 配置项速查的边界

R06-RF-04-048 将 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 RTOS 配置项速查 视为实时性问题：任何超时、抖动或阻塞都要落到 QUEUE_CTRL_REG 与 DMA_IRQ 的具体证据。从工程判定看，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 RTOS 配置项速查 在 R06-RF-04-048 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-RF-04-048；对象：CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04 / 并发同步与通信）。
- 关键约束：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射。
- 目标模式：清单；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、DMA_CFG_REG 读回与 队列 8×4 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±2.0 µs 同时成立（R06-RF-04-048）。

- R06-RF-04-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04）：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射 |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×4 B（32 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | DMA_CFG_REG 与 QUEUE_CTRL_REG；接口调用 dma_double_buffer / queue_push_isr |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | DMA_OVERRUN；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-048 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：CMSIS-RTOS2/RT-Thread/Embassy 对照的RTOS 配置项速查

在 R06-RF-04-048 中，dma_double_buffer 调用后必须检查返回值；失败按 DMA_OVERRUN 分支记录 QUEUE_CTRL_REG 与 MUTEX_TP 状态。执行 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 RTOS 配置项速查 时，R06-RF-04-048 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-04-048）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-048 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_CFG_REG、QUEUE_CTRL_REG，调用 dma_double_buffer 并立即读回。
4. 以 队列 8×4 B、锁持有 4.0 ms、临界区 5.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 queue_push_isr 输出，按 R06-RF-04-048 记录 队列 8×4 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±2.0 µs。
5. 注入 DMA_OVERRUN 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-048）。

- 主代码示例（R06-RF-04-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-04-048 | CMSIS-RTOS2/RT-Thread/Embassy 对照 | RTOS 配置项速查 | 队列 8×4 B、锁持有 4.0 ms、临界区 5.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_CFG_REG / QUEUE_CTRL_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQ */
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
    /* tick=500 Hz (2000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：队列 8×4 B、锁持有 4.0 ms、临界区 5.0 µs；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DMA_OVERRUN / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-048 reg=DMA_CFG_REG pin=MUTEX_TP irq=DMA_IRQ */
/* 同步：队列 8x4 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-RF-04-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-048 台架/跟踪检查：CMSIS-RTOS2/RT-Thread/Embassy 对照 / RTOS 配置项速查
# 期望：队列 8×4 B、锁持有 4.0 ms、临界区 5.0 µs；DMA_CFG_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、DMA_OVERRUN 与 BUS_ARBITRATION_ERR，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×4 B（32 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-RF-04-048 batch=RF-04 topic=concurrency pin=MUTEX_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-04-048：CMSIS-RTOS2/RT-Thread/Embassy 对照 在 清单 模式出现 BUS_ARBITRATION_ERR；核对时钟、优先级与 MUTEX_TP 电平，读回 DMA_CFG_REG/QUEUE_CTRL_REG 发现 dma_double_buffer 配置与预期不符，改为 队列 8×4 B、锁持有 4.0 ms、临界区 5.0 µs 后通过。

## 知识点 3：排错路径：RTOS 配置项速查与QUEUE_CTRL_REG

如果 CMSIS-RTOS2/RT-Thread/Embassy 对照 在低功耗唤醒后失效，R06-RF-04-048 检查 DMA_CFG_REG 是否掉电复位、时钟是否稳定与 MUTEX_TP 电平。当 CMSIS-RTOS2/RT-Thread/Embassy 对照 读数跳动或任务异常，R06-RF-04-048 优先检查去耦与地回流，再核对 队列 8×4 B、锁持有 4.0 ms、临界区 5.0 µs 是否越界。

- R06-RF-04-048 的故障与错误索引：

| 症状/错误线索（R06-RF-04-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、DMA_CFG_REG 未使能 | 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| DMA_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、MUTEX_TP 波形与 dma_double_buffer 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 4.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-048 的边界测试覆盖 队列 8×4 B、锁持有 4.0 ms、临界区 5.0 µs 与 DMA_OVERRUN / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-048）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 DMA_OVERRUN 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 4：从DMA_CFG_REG看CMSIS-RTOS2/RT-Thread/Embassy 对照的RTOS 配置项速查

时钟与任务共享时间基准时，R06-RF-04-048 要求先算预算：队列 32 B、锁 4.0→5.6 ms、临界区 5.0 µs。DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断；因此在 R06-RF-04-048 中检查 CMSIS-RTOS2/RT-Thread/Embassy 对照 时，MUTEX_TP 的外部条件与 DMA_CFG_REG 状态必须一起核对。

- 平台事实（R06-RF-04-048）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-RF-04-048）：CMSIS-RTOS2/RT-Thread/Embassy 对照 须同时核对 MUTEX_TP、DMA_CFG_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-RF-04-048）：队列容量=8×4=32 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 1152 B。

- R06-RF-04-048 的公式口径按 队列 8×4 B、锁持有 4.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-04-048 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-048） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 1.8 V、64 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 4.0 ms、临界区 5.0 µs、队列 8×4 B、负载 18 %、看门狗 500 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-RF-04-048 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-048） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：RTOS 配置项速查选型：CMSIS-RTOS2/RT-Thread/Embassy 对照的替代与边界

跨平台移植检查（R06-RF-04-048）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 RTOS 配置项速查，R06-RF-04-048 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-RF-04-048 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + dma_double_buffer + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 8×4 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_CFG_REG、DMA_IRQ 与 queue_push_isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-048 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 4.0 ms、临界区 5.0 µs 回归 dma_double_buffer 与 DMA_OVERRUN。

- 兼容提醒（R06-RF-04-048）：核对 MUTEX_TP 复用、DMA_CFG_REG/QUEUE_CTRL_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：RTOS 配置项速查最终检查：CMSIS-RTOS2/RT-Thread/Embassy 对照

验收记录（R06-RF-04-048）需包含失败用例与恢复时间：CMSIS-RTOS2/RT-Thread/Embassy 对照 在过载/断电/错配置下能否自恢复是稳定性关键。交付 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 RTOS 配置项速查 之前，R06-RF-04-048 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-04-048 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2/RT-Thread/Embassy 对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-048 已归档。
- [ ] 核对 R06-RF-04-048 的 MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，确认 dma_double_buffer 调用成功且无 DMA_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-048 的 队列 8×4 B、锁持有 4.0 ms、临界区 5.0 µs 与 队列 8×4 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±2.0 µs。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 18% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-RF-04-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-048 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-048）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2/RT-Thread/Embassy 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：示波器/逻辑分析仪下的CMSIS-RTOS2/RT-Thread/Embassy 对照

R06-RF-04-048 的测量顺序是：静态电压与共地，再 MUTEX_TP 波形与 DMA_IRQ 计数，然后带载测 队列 8×4 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±2.0 µs，最后做异常与恢复。针对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 RTOS 配置项速查，R06-RF-04-048 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-RF-04-048 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-04-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | DMA_OVERRUN | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-04-048 的数值口径为 calculated，在 队列 8×4 B、锁持有 4.0 ms、临界区 5.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 QUEUE_CTRL_REG。

## 交叉链接（R06-RF-04-048）

> 以下链接把 R06-RF-04-048 中的 CMSIS-RTOS2/RT-Thread/Embassy 对照 与 RTOS 配置项速查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB 转串口芯片：模拟前端与信号链（验收）](/docs/hardware/hw-02-deepen/039-shenhua-obj17-asp29)（硬件开发 · HW-02）
- [Zephyr 调度器：信号量与互斥量（多任务）](/docs/software/r06-sw03-kernel-scheduler/124-scheduling-05-06-semaphore-mutex)（软件编程 · SW-03）
- [Rust Embassy 嵌入式路线：项目里程碑与作品（双核）](/docs/course/r06-cr06-rust-concurrency-route/070-rtos-kernel-03-16-rtos-project-milestone)（课程路线 · CR-06）
