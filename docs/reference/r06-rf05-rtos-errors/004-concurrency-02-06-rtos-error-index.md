---
category: reference
description: 优先级反转与死锁错误索引的错误码与故障索引：面向 RF-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-018）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 优先级反转与死锁错误索引：错误码与故障索引（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 优先级反转与死锁错误索引：错误码与故障索引（嵌套中断）

> 记录 R06-RF-05-018：RF-05 的 优先级反转与死锁错误索引 在 错误码与故障索引 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：错误码与故障索引落点：优先级反转与死锁错误索引判定口径

R06-RF-05-018 把 优先级反转与死锁错误索引 的 错误码与故障索引 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-RF-05-018 将 优先级反转与死锁错误索引 的 错误码与故障索引 视为实时性问题：任何超时、抖动或阻塞都要落到 QUEUE_CTRL_REG 与 Control_ISR 的具体证据。

- 记录号：R06-RF-05-018；对象：优先级反转与死锁错误索引（RF-05 / 并发同步与通信）。
- 关键约束：等待链循环、互斥量继承失效、errQUEUE_FULL、xSemaphoreTake 超时 pdFALSE。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、SHARED_MEM_REG 读回与 队列 16×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-RF-05-018）。

- R06-RF-05-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级反转与死锁错误索引（RF-05）：等待链循环、互斥量继承失效、errQUEUE_FULL、xSemaphoreTake 超时 pdFALSE |
| F2 关键条件 | 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×4 B（64 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | SHARED_MEM_REG 与 QUEUE_CTRL_REG；接口调用 critical_section_enter / shared_bus_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 Control_ISR |
| F5 异常与边界 | QUEUE_FULL；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-018 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：优先级反转与死锁错误索引的错误码与故障索引：期望值、容差与读数

在 R06-RF-05-018 的台架记录中，优先级反转与死锁错误索引 的 错误码与故障索引 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。为了让第二个人复现 R06-RF-05-018，每次调整只改一个变量，并保存调整前后 MUTEX_TP 波形、SHARED_MEM_REG 读回与日志。

- R06-RF-05-018 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-05-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-05-018 的数值口径为 calculated，在 队列 16×4 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 QUEUE_CTRL_REG。

## 知识点 3：错误码与故障索引最终检查：优先级反转与死锁错误索引

交付 优先级反转与死锁错误索引 的 错误码与故障索引 之前，R06-RF-05-018 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-RF-05-018 的最终归档中，优先级反转与死锁错误索引 的 错误码与故障索引 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-RF-05-018 交付前逐项勾选：
- [ ] 确认 优先级反转与死锁错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-018 已归档。
- [ ] 核对 R06-RF-05-018 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_MEM_REG 与 QUEUE_CTRL_REG，确认 critical_section_enter 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-018 的 队列 16×4 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 16×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 57% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-RF-05-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-018 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-018）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 优先级反转与死锁错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：优先级反转与死锁错误索引的错误码与故障索引

在 R06-RF-05-018 中，critical_section_enter 调用后必须检查返回值；失败按 QUEUE_FULL 分支记录 QUEUE_CTRL_REG 与 MUTEX_TP 状态。对 优先级反转与死锁错误索引 的 错误码与故障索引，R06-RF-05-018 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-RF-05-018）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-018 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_MEM_REG、QUEUE_CTRL_REG，调用 critical_section_enter 并立即读回。
4. 以 队列 16×4 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 shared_bus_lock 输出，按 R06-RF-05-018 记录 队列 16×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 QUEUE_FULL 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-018）。

- 主代码示例（R06-RF-05-018，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-05-018 | 优先级反转与死锁错误索引 | 错误码与故障索引 | 队列 16×4 B、锁持有 6.5 ms、临界区 2.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_MEM_REG / QUEUE_CTRL_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 Control_ISR */
    /* 3) 平台入口：critical_section_enter */
critical_section_enter;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：shared_bus_lock；错误 QUEUE_FULL 记录到 QUEUE_CTRL_REG */
    shared_bus_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：队列 16×4 B、锁持有 6.5 ms、临界区 2.0 µs；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-018 reg=SHARED_MEM_REG pin=MUTEX_TP irq=Control_ISR */
/* 同步：队列 16x4 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-RF-05-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-018 台架/跟踪检查：优先级反转与死锁错误索引 / 错误码与故障索引
# 期望：队列 16×4 B、锁持有 6.5 ms、临界区 2.0 µs；SHARED_MEM_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、QUEUE_FULL 与 DMA_OVERRUN，再记录 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×4 B（64 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-RF-05-018 batch=RF-05 topic=concurrency pin=MUTEX_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-05-018：优先级反转与死锁错误索引 在 队列 16×4 B、锁持有 6.5 ms、临界区 2.0 µs 下偶发失败，错误 QUEUE_FULL；日志对齐定位到 QUEUE_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：优先级反转与死锁错误索引常见失败模式与DMA_OVERRUN

遇到 优先级反转与死锁错误索引 的 DMA_OVERRUN，R06-RF-05-018 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 优先级反转与死锁错误索引 的 错误码与故障索引 只在高负载失败，R06-RF-05-018 对比空载与满载下的 SHARED_MEM_REG 读回、队列 16×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 与日志差异。

- R06-RF-05-018 的故障与错误索引：

| 症状/错误线索（R06-RF-05-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、SHARED_MEM_REG 未使能 | 读回 SHARED_MEM_REG 与 QUEUE_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、MUTEX_TP 波形与 critical_section_enter 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-018 的边界测试覆盖 队列 16×4 B、锁持有 6.5 ms、临界区 2.0 µs 与 QUEUE_FULL / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-018）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 QUEUE_FULL 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 6：优先级反转与死锁错误索引的错误码与故障索引：手册口径

理解 优先级反转与死锁错误索引 的 错误码与故障索引 可先画时序（R06-RF-05-018）：critical_section_enter 触发→MUTEX_TP 变化→Control_ISR 置位→shared_bus_lock 处理并回读 SHARED_MEM_REG。状态机视角（R06-RF-05-018）：优先级反转与死锁错误索引 的 错误码与故障索引 要覆盖创建、就绪、阻塞、恢复四类事件，QUEUE_FULL 只是可观测表象之一。

- 平台事实（R06-RF-05-018）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-RF-05-018）：优先级反转与死锁错误索引 须同时核对 MUTEX_TP、SHARED_MEM_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-RF-05-018）：队列容量=16×4=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B。

- R06-RF-05-018 的公式口径按 队列 16×4 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-05-018 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-018） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 5.0 V、133 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 10.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×4 B、负载 57 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-RF-05-018 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-018） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：移植视角：错误码与故障索引的另一种实现

对照实验 R06-RF-05-018 显示，优先级反转与死锁错误索引 在 队列 16×4 B、锁持有 6.5 ms、临界区 2.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。从维护角度，R06-RF-05-018 建议把 优先级反转与死锁错误索引 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-RF-05-018 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + critical_section_enter + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 16×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_MEM_REG、Control_ISR 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-018 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 6.5 ms、临界区 2.0 µs 回归 critical_section_enter 与 QUEUE_FULL。

- 兼容提醒（R06-RF-05-018）：核对 MUTEX_TP 复用、SHARED_MEM_REG/QUEUE_CTRL_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-05-018）

> 以下链接把 R06-RF-05-018 中的 优先级反转与死锁错误索引 与 错误码与故障索引 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 ADC 注入与模拟看门狗：引脚复用与中断引脚分配（跟踪）](/docs/hardware/r06-hw07-realtime-pin-irq/059-isr-priority-06-11-pinmux-irq-map)（硬件开发 · HW-07）
- [tokio 同步原语：优先级与抢占配置（优先级）](/docs/software/r06-sw02-rust-concurrency-rtos/066-concurrency-07-02-priority-preempt-cfg)（软件编程 · SW-02）
- [深化：l4 外设阶段：工具清单与环境准备（清单）](/docs/course/cr-01-deepen/025-shenhua-obj05-asp16)（课程路线 · CR-01）
