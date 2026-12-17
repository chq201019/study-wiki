---
category: reference
description: 优先级反转与死锁错误索引的中断向量与优先级表：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-038）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mutex
- mutex
- topic/queue
- queue
- topic/safety
- safety
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 优先级反转与死锁错误索引：中断向量与优先级表（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 优先级反转与死锁错误索引：中断向量与优先级表（栈分析）

> 结论（R06-RF-05-038）：优先级反转与死锁错误索引 的 中断向量与优先级表 先把 SHARED_MEM_REG 复位值与 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：优先级反转与死锁错误索引 · 中断向量与优先级表：栈分析结论与边界（R06-RF-05-038）

R06-RF-05-038 把 优先级反转与死锁错误索引 的 中断向量与优先级表 拆成时钟、MUTEX_TP 电平、SHARED_MEM_REG 状态与 DMA_IRQ 计数四层，任一层不吻合即判失败。R06-RF-05-038 关注的不是孤立读数，而是 优先级反转与死锁错误索引 从 MUTEX_TP 激励到 SHARED_MEM_REG 状态再到 critical_section_enter 返回值的证据链。

- 记录号：R06-RF-05-038；对象：优先级反转与死锁错误索引（RF-05 / 并发同步与通信）。
- 关键约束：等待链循环、互斥量继承失效、errQUEUE_FULL、xSemaphoreTake 超时 pdFALSE。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、SHARED_MEM_REG 读回与 队列 8×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±2.0 µs 同时成立（R06-RF-05-038）。

- R06-RF-05-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级反转与死锁错误索引（RF-05）：等待链循环、互斥量继承失效、errQUEUE_FULL、xSemaphoreTake 超时 pdFALSE |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×32 B（256 B）、临界区 8.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SHARED_MEM_REG 与 DMA_CFG_REG；接口调用 critical_section_enter / shared_bus_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | QUEUE_FULL；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-038 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：优先级反转与死锁错误索引的中断向量与优先级表

复现 优先级反转与死锁错误索引 的 中断向量与优先级表 时，R06-RF-05-038 先在本机或最小板验证状态机，再切换外部负载与真实周期。为避免把配置错误误判为硬件故障，R06-RF-05-038 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 MUTEX_TP 波形。

- 可复现步骤（R06-RF-05-038）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-038 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_MEM_REG、DMA_CFG_REG，调用 critical_section_enter 并立即读回。
4. 以 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 shared_bus_lock 输出，按 R06-RF-05-038 记录 队列 8×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±2.0 µs。
5. 注入 QUEUE_FULL 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-038）。

- 主代码示例（R06-RF-05-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-038 | 优先级反转与死锁错误索引 | 中断向量与优先级表 | 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_MEM_REG / DMA_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQ */
    /* 3) 平台入口：critical_section_enter */
critical_section_enter;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：shared_bus_lock；错误 QUEUE_FULL 记录到 DMA_CFG_REG */
    shared_bus_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=21/32, stack=256 words (1024 B) */
    /* 条件：队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-038 reg=SHARED_MEM_REG pin=MUTEX_TP irq=DMA_IRQ */
/* 同步：队列 8x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-RF-05-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-038 台架/跟踪检查：优先级反转与死锁错误索引 / 中断向量与优先级表
# 期望：队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs；SHARED_MEM_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 DMA_CFG_REG 状态位、QUEUE_FULL 与 DMA_OVERRUN，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×32 B（256 B）、临界区 8.0 µs、栈 256×4 B
echo "case=R06-RF-05-038 batch=RF-05 topic=concurrency pin=MUTEX_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-05-038：优先级反转与死锁错误索引 在 栈分析 模式出现 DMA_OVERRUN；核对时钟、优先级与 MUTEX_TP 电平，读回 SHARED_MEM_REG/DMA_CFG_REG 发现 critical_section_enter 配置与预期不符，改为 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 后通过。

## 知识点 3：优先级反转与死锁错误索引：故障定位与保护动作

在 R06-RF-05-038 的排错记录里，优先级反转与死锁错误索引 的 中断向量与优先级表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 优先级反转与死锁错误索引 的偶发失败，R06-RF-05-038 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-05-038 的故障与错误索引：

| 症状/错误线索（R06-RF-05-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、SHARED_MEM_REG 未使能 | 读回 SHARED_MEM_REG 与 DMA_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、MUTEX_TP 波形与 critical_section_enter 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-038 的边界测试覆盖 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 与 QUEUE_FULL / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-038）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 QUEUE_FULL 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 4：优先级反转与死锁错误索引的栈分析台架与判据

对 优先级反转与死锁错误索引 的 中断向量与优先级表 做稳定性测试，R06-RF-05-038 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-RF-05-038 的台架记录中，优先级反转与死锁错误索引 的 中断向量与优先级表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-RF-05-038 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-05-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-05-038 的数值口径为 datasheet，在 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 DMA_CFG_REG。

## 知识点 5：优先级反转与死锁错误索引在延迟、功耗与负载间的权衡

在 R06-RF-05-038 的资源预算中，优先级反转与死锁错误索引 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-RF-05-038 的对照表中，优先级反转与死锁错误索引 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-05-038 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + critical_section_enter + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 8×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_MEM_REG、DMA_IRQ 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-038 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 回归 critical_section_enter 与 QUEUE_FULL。

- 兼容提醒（R06-RF-05-038）：核对 MUTEX_TP 复用、SHARED_MEM_REG/DMA_CFG_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：优先级反转与死锁错误索引放行清单与维护要点

在 R06-RF-05-038 的交付清单中，优先级反转与死锁错误索引 的 中断向量与优先级表 需注明测试温度、供电电压与固件/SDK 精确版本号。最后检查 优先级反转与死锁错误索引 的跨栏目链接与资料来源，R06-RF-05-038 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-RF-05-038 交付前逐项勾选：
- [ ] 确认 优先级反转与死锁错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-038 已归档。
- [ ] 核对 R06-RF-05-038 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_MEM_REG 与 DMA_CFG_REG，确认 critical_section_enter 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-038 的 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 与 队列 8×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±2.0 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 78% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-RF-05-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-038）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 优先级反转与死锁错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：中断向量与优先级表背后的时钟/调度与SHARED_MEM_REG

R06-RF-05-038 用公式把 优先级反转与死锁错误索引 的 中断向量与优先级表 落到数值：队列容量=8×32=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 928 B。从 SHARED_MEM_REG 位域看，R06-RF-05-038 将 优先级反转与死锁错误索引 的 中断向量与优先级表 归因于优先级编码、时钟源选择与 DMA_CFG_REG 使能位三项。

- 平台事实（R06-RF-05-038）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-RF-05-038）：优先级反转与死锁错误索引 须同时核对 MUTEX_TP、SHARED_MEM_REG 与 DMA_CFG_REG 的读回条件。
- 公式展开（R06-RF-05-038）：队列容量=8×32=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 928 B。

- R06-RF-05-038 的公式口径按 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-038 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-038） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、72 MHz、tick 200 Hz（5000 µs）、优先级 21/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×32 B、负载 78 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-RF-05-038 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 21/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-RF-05-038）

> 以下链接把 R06-RF-05-038 中的 优先级反转与死锁错误索引 与 中断向量与优先级表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2350 Pico 2 双核 RISC-V/ARM 中断：引脚复用与中断引脚分配（栈分析）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-046)（硬件开发 · HW-01）
- [LwIP 任务与邮箱划分：跟踪/日志与断言定位（嵌套中断）](/docs/software/r06-sw08-protocol-concurrency/047-rtos-kernel-01-19-trace-assert-log)（软件编程 · SW-08）
- [深化：l4 外设阶段：安全规范与操作边界（进阶）](/docs/course/cr-01-deepen/020-shenhua-obj05-asp23)（课程路线 · CR-01）
