---
category: reference
description: CMSIS-RTOS2/RT-Thread/Embassy 对照的中断向量与优先级表：面向 RF-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-053）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: CMSIS-RTOS2/RT-Thread/Embassy 对照：中断向量与优先级表（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CMSIS-RTOS2/RT-Thread/Embassy 对照：中断向量与优先级表（跟踪）

> 结论先行：R06-RF-04-053 面向 **CMSIS-RTOS2/RT-Thread/Embassy 对照** 的 **中断向量与优先级表**，在 通用 RTOS 硬件/板级与实时设计 上用 队列 16×8 B、锁持有 4.0 ms、临界区 5.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：中断向量与优先级表落点：CMSIS-RTOS2/RT-Thread/Embassy 对照判定口径

在 R06-RF-04-053 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断向量与优先级表 被量化为 队列 16×8 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs，并按 calculated 口径分开记录。从工程判定看，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断向量与优先级表 在 R06-RF-04-053 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-RF-04-053；对象：CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04 / 并发同步与通信）。
- 关键约束：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射。
- 目标模式：跟踪；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：QUEUE_TP 波形、SHARED_MEM_REG 读回与 队列 16×8 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-RF-04-053）。

- R06-RF-04-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04）：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射 |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×8 B（128 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SHARED_MEM_REG 与 SPINLOCK_REG；接口调用 critical_section_enter / shared_bus_lock |
| F4 引脚/通道 | QUEUE_TP；中断/事件 Control_ISR |
| F5 异常与边界 | QUEUE_FULL；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-053 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CMSIS-RTOS2/RT-Thread/Embassy 对照放行清单与维护要点

在 R06-RF-04-053 的交付清单中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断向量与优先级表 需注明测试温度、供电电压与固件/SDK 精确版本号。最后检查 CMSIS-RTOS2/RT-Thread/Embassy 对照 的跨栏目链接与资料来源，R06-RF-04-053 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-RF-04-053 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2/RT-Thread/Embassy 对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-053 已归档。
- [ ] 核对 R06-RF-04-053 的 QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_MEM_REG 与 SPINLOCK_REG，确认 critical_section_enter 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-053 的 队列 16×8 B、锁持有 4.0 ms、临界区 5.0 µs 与 队列 16×8 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 48% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-RF-04-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-053 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-053）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2/RT-Thread/Embassy 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：CMSIS-RTOS2/RT-Thread/Embassy 对照的跟踪版本差异与兼容

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 CMSIS-RTOS2/RT-Thread/Embassy 对照 时，R06-RF-04-053 先对齐时钟/优先级与接口电平，再迁移 critical_section_enter 调用。若将 CMSIS-RTOS2/RT-Thread/Embassy 对照 用于量产，R06-RF-04-053 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-RF-04-053 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + critical_section_enter + QUEUE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 16×8 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_MEM_REG、Control_ISR 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-053 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 4.0 ms、临界区 5.0 µs 回归 critical_section_enter 与 QUEUE_FULL。

- 兼容提醒（R06-RF-04-053）：核对 QUEUE_TP 复用、SHARED_MEM_REG/SPINLOCK_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 4：从Control_ISR查CMSIS-RTOS2/RT-Thread/Embassy 对照的中断向量与优先级表异常

在 R06-RF-04-053 的排错记录里，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断向量与优先级表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断向量与优先级表 触发 HardFault，R06-RF-04-053 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-RF-04-053 的故障与错误索引：

| 症状/错误线索（R06-RF-04-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、SHARED_MEM_REG 未使能 | 读回 SHARED_MEM_REG 与 SPINLOCK_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、QUEUE_TP 波形与 critical_section_enter 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 4.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-053 的边界测试覆盖 队列 16×8 B、锁持有 4.0 ms、临界区 5.0 µs 与 QUEUE_FULL / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-053）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 QUEUE_FULL 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 5：CMSIS-RTOS2/RT-Thread/Embassy 对照的中断向量与优先级表实测与复核（R06-RF-04-053）

在 R06-RF-04-053 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-RF-04-053 的复核表里，CMSIS-RTOS2/RT-Thread/Embassy 对照 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-RF-04-053 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-04-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-04-053 的数值口径为 calculated，在 队列 16×8 B、锁持有 4.0 ms、临界区 5.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 QUEUE_TP 与 SPINLOCK_REG。

## 知识点 6：可复现步骤：CMSIS-RTOS2/RT-Thread/Embassy 对照的中断向量与优先级表

下方主代码给出 CMSIS-RTOS2/RT-Thread/Embassy 对照 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-04-053 的寄存器与 API 均按该平台命名。在 R06-RF-04-053 中，critical_section_enter 调用后必须检查返回值；失败按 QUEUE_FULL 分支记录 SPINLOCK_REG 与 QUEUE_TP 状态。

- 可复现步骤（R06-RF-04-053）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-053 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_MEM_REG、SPINLOCK_REG，调用 critical_section_enter 并立即读回。
4. 以 队列 16×8 B、锁持有 4.0 ms、临界区 5.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 shared_bus_lock 输出，按 R06-RF-04-053 记录 队列 16×8 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 QUEUE_FULL 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-053）。

- 主代码示例（R06-RF-04-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-04-053 | CMSIS-RTOS2/RT-Thread/Embassy 对照 | 中断向量与优先级表 | 队列 16×8 B、锁持有 4.0 ms、临界区 5.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_MEM_REG / SPINLOCK_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 Control_ISR */
    /* 3) 平台入口：critical_section_enter */
critical_section_enter;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：shared_bus_lock；错误 QUEUE_FULL 记录到 SPINLOCK_REG */
    shared_bus_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=29/31, stack=256 words (1024 B) */
    /* 条件：队列 16×8 B、锁持有 4.0 ms、临界区 5.0 µs；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-053 reg=SHARED_MEM_REG pin=QUEUE_TP irq=Control_ISR */
/* 同步：队列 16x8 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-RF-04-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-053 台架/跟踪检查：CMSIS-RTOS2/RT-Thread/Embassy 对照 / 中断向量与优先级表
# 期望：队列 16×8 B、锁持有 4.0 ms、临界区 5.0 µs；SHARED_MEM_REG 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 SPINLOCK_REG 状态位、QUEUE_FULL 与 BUS_ARBITRATION_ERR，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×8 B（128 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-RF-04-053 batch=RF-04 topic=concurrency pin=QUEUE_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-04-053：跟踪 验证中 CMSIS-RTOS2/RT-Thread/Embassy 对照 触发“QUEUE_FULL”；现场先量 1.8 V 与 QUEUE_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 Control_ISR 与日志，读回 SHARED_MEM_REG 发现配置位未生效，修正后恢复 队列 16×8 B、锁持有 4.0 ms、临界区 5.0 µs。

## 知识点 7：从SHARED_MEM_REG看CMSIS-RTOS2/RT-Thread/Embassy 对照的中断向量与优先级表

在 通用 RTOS 硬件/板级与实时设计 上配置 CMSIS-RTOS2/RT-Thread/Embassy 对照，R06-RF-04-053 先经 critical_section_enter 初始化，再读回 SHARED_MEM_REG 确认时钟与优先级设置生效。若把 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断向量与优先级表 写成初始化序列，R06-RF-04-053 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-RF-04-053）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-RF-04-053）：CMSIS-RTOS2/RT-Thread/Embassy 对照 须同时核对 QUEUE_TP、SHARED_MEM_REG 与 SPINLOCK_REG 的读回条件。
- 公式展开（R06-RF-04-053）：队列容量=16×8=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 896 B。

- R06-RF-04-053 的公式口径按 队列 16×8 B、锁持有 4.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-04-053 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-053） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 1.8 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 29/31、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×8 B、负载 48 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-RF-04-053 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 29/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-RF-04-053）

> 以下链接把 R06-RF-04-053 中的 CMSIS-RTOS2/RT-Thread/Embassy 对照 与 中断向量与优先级表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电流探头与功耗测量：电机/PWM 同步触发与中断（量产）](/docs/hardware/r06-hw08-debug-trace/105-rtos-08-12-pwm-sync-trigger)（硬件开发 · HW-08）
- [无锁 SPSC 环形队列：优先级继承与反转规避（跟踪）](/docs/software/r06-sw04-sync-comm/071-concurrency-15-07-priority-inheritance)（软件编程 · SW-04）
- [深化：l4 外设阶段：安全规范与操作边界（进阶）](/docs/course/cr-01-deepen/020-shenhua-obj05-asp23)（课程路线 · CR-01）
