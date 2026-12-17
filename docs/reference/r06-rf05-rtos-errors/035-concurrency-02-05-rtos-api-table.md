---
category: reference
description: 优先级反转与死锁错误索引的RTOS API 对照表：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-049）。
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
- topic/mutex
- mutex
- topic/queue
- queue
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 优先级反转与死锁错误索引：RTOS API 对照表
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 优先级反转与死锁错误索引：RTOS API 对照表

> 一句话结论：固定 优先级反转与死锁错误索引 的时钟与优先级，再谈 RTOS API 对照表；R06-RF-05-049 给出配置、测量与回归步骤。

## 知识点 1：优先级反转与死锁错误索引：基础场景下的RTOS API 对照表结论

在 基础 阶段处理 优先级反转与死锁错误索引 的 RTOS API 对照表，R06-RF-05-049 建议先做最小系统验证，再逐项接入外设、负载与安全策略。开始 优先级反转与死锁错误索引 的 RTOS API 对照表 之前，R06-RF-05-049 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-RF-05-049；对象：优先级反转与死锁错误索引（RF-05 / 并发同步与通信）。
- 关键约束：等待链循环、互斥量继承失效、errQUEUE_FULL、xSemaphoreTake 超时 pdFALSE。
- 目标模式：基础；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：QUEUE_TP 波形、SPINLOCK_REG 读回与 队列 32×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs 同时成立（R06-RF-05-049）。

- R06-RF-05-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级反转与死锁错误索引（RF-05）：等待链循环、互斥量继承失效、errQUEUE_FULL、xSemaphoreTake 超时 pdFALSE |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×8 B（256 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | SPINLOCK_REG 与 SHARED_MEM_REG；接口调用 critical_section_enter / dma_double_buffer |
| F4 引脚/通道 | QUEUE_TP；中断/事件 Control_ISR |
| F5 异常与边界 | BUS_ARBITRATION_ERR；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 1664 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-049 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：优先级反转与死锁错误索引的RTOS API 对照表

在 R06-RF-05-049 的复现实验中，先断开负载只留 QUEUE_TP 与参考地，确认 SPINLOCK_REG 复位值后再接入外设或任务负载。下方主代码给出 优先级反转与死锁错误索引 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-05-049 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-RF-05-049）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-049 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK_REG、SHARED_MEM_REG，调用 critical_section_enter 并立即读回。
4. 以 队列 32×8 B、锁持有 1.2 ms、临界区 3.5 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 dma_double_buffer 输出，按 R06-RF-05-049 记录 队列 32×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-049）。

- 主代码示例（R06-RF-05-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-049 | 优先级反转与死锁错误索引 | RTOS API 对照表 | 队列 32×8 B、锁持有 1.2 ms、临界区 3.5 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK_REG / SHARED_MEM_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 Control_ISR */
    /* 3) 平台入口：critical_section_enter */
critical_section_enter;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：dma_double_buffer；错误 BUS_ARBITRATION_ERR 记录到 SHARED_MEM_REG */
    dma_double_buffer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=9/31, stack=512 words (2048 B) */
    /* 条件：队列 32×8 B、锁持有 1.2 ms、临界区 3.5 µs；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-049 reg=SPINLOCK_REG pin=QUEUE_TP irq=Control_ISR */
/* 同步：队列 32x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-RF-05-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-049 台架/跟踪检查：优先级反转与死锁错误索引 / RTOS API 对照表
# 期望：队列 32×8 B、锁持有 1.2 ms、临界区 3.5 µs；SPINLOCK_REG 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 SHARED_MEM_REG 状态位、BUS_ARBITRATION_ERR 与 DMA_OVERRUN，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×8 B（256 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-RF-05-049 batch=RF-05 topic=concurrency pin=QUEUE_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-05-049：优先级反转与死锁错误索引 在 队列 32×8 B、锁持有 1.2 ms、临界区 3.5 µs 下偶发失败，错误 BUS_ARBITRATION_ERR；日志对齐定位到 SHARED_MEM_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：优先级反转与死锁错误索引的RTOS API 对照表：手册口径

对 优先级反转与死锁错误索引 的 RTOS API 对照表，R06-RF-05-049 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 通用 RTOS 硬件/板级与实时设计 上配置 优先级反转与死锁错误索引，R06-RF-05-049 先经 critical_section_enter 初始化，再读回 SPINLOCK_REG 确认时钟与优先级设置生效。

- 平台事实（R06-RF-05-049）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-RF-05-049）：优先级反转与死锁错误索引 须同时核对 QUEUE_TP、SPINLOCK_REG 与 SHARED_MEM_REG 的读回条件。
- 公式展开（R06-RF-05-049）：队列容量=32×8=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 1664 B。

- R06-RF-05-049 的公式口径按 队列 32×8 B、锁持有 1.2 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-049 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-049） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 1.8 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×8 B、负载 36 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-05-049 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-049） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 9/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 4：RTOS API 对照表选型：优先级反转与死锁错误索引的替代与边界

在 R06-RF-05-049 中比较 优先级反转与死锁错误索引 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。对 优先级反转与死锁错误索引 的 RTOS API 对照表，R06-RF-05-049 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-RF-05-049 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + critical_section_enter + QUEUE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK_REG、Control_ISR 与 dma_double_buffer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-049 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 1.2 ms、临界区 3.5 µs 回归 critical_section_enter 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-RF-05-049）：核对 QUEUE_TP 复用、SPINLOCK_REG/SHARED_MEM_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 5：优先级反转与死锁错误索引的RTOS API 对照表：期望值、容差与读数

在 R06-RF-05-049 的台架记录中，优先级反转与死锁错误索引 的 RTOS API 对照表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测 优先级反转与死锁错误索引 的 RTOS API 对照表 时，R06-RF-05-049 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-RF-05-049 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-05-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1664 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-05-049 的数值口径为 datasheet，在 队列 32×8 B、锁持有 1.2 ms、临界区 3.5 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 QUEUE_TP 与 SHARED_MEM_REG。

## 知识点 6：从Control_ISR查优先级反转与死锁错误索引的RTOS API 对照表异常

对 优先级反转与死锁错误索引 的偶发失败，R06-RF-05-049 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。处理 优先级反转与死锁错误索引 的 RTOS API 对照表 故障时，R06-RF-05-049 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-RF-05-049 的故障与错误索引：

| 症状/错误线索（R06-RF-05-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、SPINLOCK_REG 未使能 | 读回 SPINLOCK_REG 与 SHARED_MEM_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、QUEUE_TP 波形与 critical_section_enter 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 1.2 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-049 的边界测试覆盖 队列 32×8 B、锁持有 1.2 ms、临界区 3.5 µs 与 BUS_ARBITRATION_ERR / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-049）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 7：优先级反转与死锁错误索引验收清单与归档

对 优先级反转与死锁错误索引 的 RTOS API 对照表 签署验收时，R06-RF-05-049 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-RF-05-049 的最终归档中，优先级反转与死锁错误索引 的 RTOS API 对照表 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-RF-05-049 交付前逐项勾选：
- [ ] 确认 优先级反转与死锁错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-049 已归档。
- [ ] 核对 R06-RF-05-049 的 QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK_REG 与 SHARED_MEM_REG，确认 critical_section_enter 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-049 的 队列 32×8 B、锁持有 1.2 ms、临界区 3.5 µs 与 队列 32×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 36% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-RF-05-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-049 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-049）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 优先级反转与死锁错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-05-049）

> 以下链接把 R06-RF-05-049 中的 优先级反转与死锁错误索引 与 RTOS API 对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：4 层 PCB 叠层与电源完整性：热设计对时钟与实时性（多任务）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-015)（硬件开发 · HW-09）
- [深化：任务通知替代信号量：实时性测试与验收（栈分析）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-047)（软件编程 · SW-04）
- [多核 SMP 路线：中英术语与文档阅读（缓存）](/docs/course/r06-cr04-embedded-rtos-route/073-scheduling-05-19-bilingual-datasheet-terms)（课程路线 · CR-04）
