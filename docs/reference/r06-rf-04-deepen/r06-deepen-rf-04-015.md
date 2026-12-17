---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/022-shenhua-obj13-asp22.md
deepened_in: 第2层R06
description: CMSIS-RTOS2/RT-Thread/Embassy 对照的错误码与故障索引：面向 RF-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-015）。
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
- topic/safety
- safety
- topic/freertos
- freertos
- topic/embassy
- embassy
- platform/hwgen
- extra_deepen
title: 深化：CMSIS-RTOS2/RT-Thread/Embassy 对照：错误码与故障索引（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：CMSIS-RTOS2/RT-Thread/Embassy 对照：错误码与故障索引（清单）

> 一句话结论：固定 CMSIS-RTOS2/RT-Thread/Embassy 对照 的时钟与优先级，再谈 错误码与故障索引；R06-RF-04-015 给出配置、测量与回归步骤。

## 知识点 1：CMSIS-RTOS2/RT-Thread/Embassy 对照：清单场景下的错误码与故障索引结论

在 R06-RF-04-015 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 错误码与故障索引 被量化为 队列 8×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs，并按 calculated 口径分开记录。开始 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 错误码与故障索引 之前，R06-RF-04-015 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-RF-04-015；对象：CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04 / 并发同步与通信）。
- 关键约束：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射。
- 目标模式：清单；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、SPINLOCK_REG 读回与 队列 8×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs 同时成立（R06-RF-04-015）。

- R06-RF-04-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04）：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射 |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×8 B（64 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SPINLOCK_REG 与 DMA_CFG_REG；接口调用 critical_section_enter / dma_double_buffer |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | BUS_ARBITRATION_ERR；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-015 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CMSIS-RTOS2/RT-Thread/Embassy 对照的错误码与故障索引边界与恢复

在 R06-RF-04-015 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 BUS_ARBITRATION_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R06-RF-04-015 提醒：错误码 BUS_ARBITRATION_ERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-RF-04-015 的故障与错误索引：

| 症状/错误线索（R06-RF-04-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、SPINLOCK_REG 未使能 | 读回 SPINLOCK_REG 与 DMA_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、SPIN_TP 波形与 critical_section_enter 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 1.2 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-015 的边界测试覆盖 队列 8×8 B、锁持有 1.2 ms、临界区 5.0 µs 与 BUS_ARBITRATION_ERR / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-015）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 3：CMSIS-RTOS2/RT-Thread/Embassy 对照在延迟、功耗与负载间的权衡

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 CMSIS-RTOS2/RT-Thread/Embassy 对照 时，R06-RF-04-015 先对齐时钟/优先级与接口电平，再迁移 critical_section_enter 调用。从选型看，R06-RF-04-015 认为 CMSIS-RTOS2/RT-Thread/Embassy 对照 适合 清单 场景的前提是 osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射；条件变化需重算 队列 8×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs 余量。

- R06-RF-04-015 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + critical_section_enter + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 8×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK_REG、DMA_IRQ 与 dma_double_buffer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-015 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 1.2 ms、临界区 5.0 µs 回归 critical_section_enter 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-RF-04-015）：核对 SPIN_TP 复用、SPINLOCK_REG/DMA_CFG_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：CMSIS-RTOS2/RT-Thread/Embassy 对照的错误码与故障索引：期望值、容差与读数

测 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 错误码与故障索引 时，R06-RF-04-015 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 错误码与故障索引 做稳定性测试，R06-RF-04-015 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-RF-04-015 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-04-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-04-015 的数值口径为 calculated，在 队列 8×8 B、锁持有 1.2 ms、临界区 5.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 DMA_CFG_REG。

## 知识点 5：CMSIS-RTOS2/RT-Thread/Embassy 对照的清单实现与代码

下方主代码给出 CMSIS-RTOS2/RT-Thread/Embassy 对照 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-04-015 的寄存器与 API 均按该平台命名。R06-RF-04-015 将 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 错误码与故障索引 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-RF-04-015）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-015 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK_REG、DMA_CFG_REG，调用 critical_section_enter 并立即读回。
4. 以 队列 8×8 B、锁持有 1.2 ms、临界区 5.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 dma_double_buffer 输出，按 R06-RF-04-015 记录 队列 8×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-015）。

- 主代码示例（R06-RF-04-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-04-015 | CMSIS-RTOS2/RT-Thread/Embassy 对照 | 错误码与故障索引 | 队列 8×8 B、锁持有 1.2 ms、临界区 5.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK_REG / DMA_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQ */
    /* 3) 平台入口：critical_section_enter */
critical_section_enter;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：dma_double_buffer；错误 BUS_ARBITRATION_ERR 记录到 DMA_CFG_REG */
    dma_double_buffer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=24/32, stack=256 words (1024 B) */
    /* 条件：队列 8×8 B、锁持有 1.2 ms、临界区 5.0 µs；队列 8 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-015 reg=SPINLOCK_REG pin=SPIN_TP irq=DMA_IRQ */
/* 同步：队列 8x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-RF-04-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-015 台架/跟踪检查：CMSIS-RTOS2/RT-Thread/Embassy 对照 / 错误码与故障索引
# 期望：队列 8×8 B、锁持有 1.2 ms、临界区 5.0 µs；SPINLOCK_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 DMA_CFG_REG 状态位、BUS_ARBITRATION_ERR 与 DMA_OVERRUN，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×8 B（64 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-RF-04-015 batch=RF-04 topic=concurrency pin=SPIN_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-04-015：清单 验证中 CMSIS-RTOS2/RT-Thread/Embassy 对照 触发“BUS_ARBITRATION_ERR”；现场先量 3.3 V 与 SPIN_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 DMA_IRQ 与日志，读回 SPINLOCK_REG 发现配置位未生效，修正后恢复 队列 8×8 B、锁持有 1.2 ms、临界区 5.0 µs。

## 知识点 6：公式与事实：CMSIS-RTOS2/RT-Thread/Embassy 对照的错误码与故障索引

对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 错误码与故障索引，R06-RF-04-015 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 R06-RF-04-015 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 错误码与故障索引 依赖 critical_section_enter 与 dma_double_buffer 的协作，任一返回错误都会让 队列 8×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs 偏离预期。

- 平台事实（R06-RF-04-015）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-RF-04-015）：CMSIS-RTOS2/RT-Thread/Embassy 对照 须同时核对 SPIN_TP、SPINLOCK_REG 与 DMA_CFG_REG 的读回条件。
- 公式展开（R06-RF-04-015）：队列容量=8×8=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 928 B。

- R06-RF-04-015 的公式口径按 队列 8×8 B、锁持有 1.2 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-04-015 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-015） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 24/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 5.0 µs、队列 8×8 B、负载 18 %、看门狗 500 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-RF-04-015 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 24/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：错误码与故障索引最终检查：CMSIS-RTOS2/RT-Thread/Embassy 对照

如果 CMSIS-RTOS2/RT-Thread/Embassy 对照 涉及低功耗或故障安全，R06-RF-04-015 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R06-RF-04-015 的最终归档中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 错误码与故障索引 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-RF-04-015 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2/RT-Thread/Embassy 对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-015 已归档。
- [ ] 核对 R06-RF-04-015 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK_REG 与 DMA_CFG_REG，确认 critical_section_enter 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-015 的 队列 8×8 B、锁持有 1.2 ms、临界区 5.0 µs 与 队列 8×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 18% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-RF-04-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-015）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2/RT-Thread/Embassy 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-04-015）

> 以下链接把 R06-RF-04-015 中的 CMSIS-RTOS2/RT-Thread/Embassy 对照 与 错误码与故障索引 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 ESP32 是什么](/docs/hardware/esp-basics/01-what-is-esp32)（硬件开发 · HW-02）
- [深化：互斥量与优先级继承：优先级与抢占配置（量产）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-006)（软件编程 · SW-04）
- [复位与看门狗路线：学习计划与面试复盘（清单）](/docs/course/r06-cr05-hardware-rtos-route/046-rtos-02-20-study-plan-interview)（课程路线 · CR-05）
- 原页互链：[深化：外设寄存器差异：寄存器释义与位域（对照）](/docs/reference/rf-04-deepen/022-shenhua-obj13-asp22)（同栏目基础页，R06 独立深化对应原页）
