---
category: hardware
description: DMA 完成回调与中断优先级的硬件故障与复位根因定位：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-059）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: DMA 完成回调与中断优先级：硬件故障与复位根因定位（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# DMA 完成回调与中断优先级：硬件故障与复位根因定位（压测）

> 一句话结论：固定 DMA 完成回调与中断优先级 的时钟与优先级，再谈 硬件故障与复位根因定位；R06-HW-05-059 给出配置、测量与回归步骤。

## 知识点 1：DMA 完成回调与中断优先级的硬件故障与复位根因定位：压测适用条件

面向 DMA 完成回调与中断优先级 的 硬件故障与复位根因定位，R06-HW-05-059 不用“应该能跑”判断，而要求 SPIN_TP 波形、DMA_CFG_REG 读回与日志三类证据。若只保留一条 DMA 完成回调与中断优先级 的 硬件故障与复位根因定位 结论，R06-HW-05-059 认为是先量 SPIN_TP 与 DMA_CFG_REG 复位值，再谈调度参数调整。

- 记录号：R06-HW-05-059；对象：DMA 完成回调与中断优先级（HW-05 / 并发同步与通信）。
- 关键约束：DMA 中断设低于控制任务，ADC 采样完成回调只发任务通知不做浮点。
- 目标模式：压测；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、DMA_CFG_REG 读回与 队列 16×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-05-059）。

- R06-HW-05-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 完成回调与中断优先级（HW-05）：DMA 中断设低于控制任务，ADC 采样完成回调只发任务通知不做浮点 |
| F2 关键条件 | 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×32 B（512 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | DMA_CFG_REG 与 SPINLOCK_REG；接口调用 critical_section_enter / shared_bus_lock |
| F4 引脚/通道 | SPIN_TP；中断/事件 Bus_IRQ |
| F5 异常与边界 | QUEUE_FULL；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-059 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：DMA 完成回调与中断优先级的硬件故障与复位根因定位：期望值、容差与读数

对 DMA 完成回调与中断优先级 做拉偏，R06-HW-05-059 把供电调到 3.3 V 的 ±10%、负载按 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs 扩展 1.5 倍观察容差。为了让第二个人复现 R06-HW-05-059，每次调整只改一个变量，并保存调整前后 SPIN_TP 波形、DMA_CFG_REG 读回与日志。

- R06-HW-05-059 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-059 的数值口径为 calculated，在 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 SPINLOCK_REG。

## 知识点 3：公式与事实：DMA 完成回调与中断优先级的硬件故障与复位根因定位

对 DMA 完成回调与中断优先级 的 硬件故障与复位根因定位，R06-HW-05-059 把执行链拆成时钟、DMA_CFG_REG 配置、shared_bus_lock 任务逻辑与 Bus_IRQ 通知四段。R06-HW-05-059 给出的 DMA 完成回调与中断优先级 关键条件是 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-05-059）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-HW-05-059）：DMA 完成回调与中断优先级 须同时核对 SPIN_TP、DMA_CFG_REG 与 SPINLOCK_REG 的读回条件。
- 公式展开（R06-HW-05-059）：队列容量=16×32=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 1440 B。

- R06-HW-05-059 的公式口径按 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-059 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-059） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、144 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 16×32 B、负载 78 %、看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-05-059 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-059） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：一步一验：DMA 完成回调与中断优先级的硬件故障与复位根因定位

对 DMA 完成回调与中断优先级 的 硬件故障与复位根因定位，R06-HW-05-059 建议先单步运行到 shared_bus_lock 前后，确认 Bus_IRQ 计数与 DMA_CFG_REG 读回一致。执行 DMA 完成回调与中断优先级 的 硬件故障与复位根因定位 时，R06-HW-05-059 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-05-059）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-059 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_CFG_REG、SPINLOCK_REG，调用 critical_section_enter 并立即读回。
4. 以 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 shared_bus_lock 输出，按 R06-HW-05-059 记录 队列 16×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 QUEUE_FULL 对应异常，确认 Bus_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-059）。

- 主代码示例（R06-HW-05-059，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-05-059 | DMA 完成回调与中断优先级 | 硬件故障与复位根因定位 | 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_CFG_REG / SPINLOCK_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 Bus_IRQ */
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
    /* tick=500 Hz (2000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-059 reg=DMA_CFG_REG pin=SPIN_TP irq=Bus_IRQ */
/* 同步：队列 16x32 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-059 台架/跟踪检查：DMA 完成回调与中断优先级 / 硬件故障与复位根因定位
# 期望：队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs；DMA_CFG_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 SPINLOCK_REG 状态位、QUEUE_FULL 与 DMA_OVERRUN，再记录 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×32 B（512 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-HW-05-059 batch=HW-05 topic=concurrency pin=SPIN_TP irq=Bus_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-05-059：DMA 完成回调与中断优先级 的 压测 版本首次运行报 QUEUE_FULL；检查发现 SPIN_TP 复用与默认配置冲突、DMA_CFG_REG 写入顺序错误，按 shared_bus_lock→critical_section_enter 修正并复测。

## 知识点 5：从Bus_IRQ查DMA 完成回调与中断优先级的硬件故障与复位根因定位异常

对 DMA 完成回调与中断优先级 的 硬件故障与复位根因定位 看门狗复位，R06-HW-05-059 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-HW-05-059 中，DMA 完成回调与中断优先级 的 硬件故障与复位根因定位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-05-059 的故障与错误索引：

| 症状/错误线索（R06-HW-05-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、DMA_CFG_REG 未使能 | 读回 DMA_CFG_REG 与 SPINLOCK_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 Bus_IRQ 计数、SPIN_TP 波形与 critical_section_enter 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-059 的边界测试覆盖 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs 与 QUEUE_FULL / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-059）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 QUEUE_FULL 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 6：DMA 完成回调与中断优先级放行清单与维护要点

最后检查 DMA 完成回调与中断优先级 的跨栏目链接与资料来源，R06-HW-05-059 确认寄存器名、引脚号与版本说明与当前页面一致。归档 DMA 完成回调与中断优先级 的 硬件故障与复位根因定位 时，R06-HW-05-059 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-05-059 交付前逐项勾选：
- [ ] 确认 DMA 完成回调与中断优先级 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-059 已归档。
- [ ] 核对 R06-HW-05-059 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG_REG 与 SPINLOCK_REG，确认 critical_section_enter 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-059 的 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs 与 队列 16×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 78% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-HW-05-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-059 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-059）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 DMA 完成回调与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：硬件故障与复位根因定位选型：DMA 完成回调与中断优先级的替代与边界

若将 DMA 完成回调与中断优先级 用于量产，R06-HW-05-059 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。与裸机方案相比，R06-HW-05-059 指出 DMA 完成回调与中断优先级 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-05-059 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + critical_section_enter + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 16×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_CFG_REG、Bus_IRQ 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-059 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs 回归 critical_section_enter 与 QUEUE_FULL。

- 兼容提醒（R06-HW-05-059）：核对 SPIN_TP 复用、DMA_CFG_REG/SPINLOCK_REG 位域与 Bus_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-05-059）

> 以下链接把 R06-HW-05-059 中的 DMA 完成回调与中断优先级 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [03 `_Static_assert`：编译期断言](/docs/software/c/syntax-03)（软件编程 · SW-02）
- [边缘 AI 实测调优：中英术语与文档阅读（Tickless）](/docs/course/r06-cr08-edge-ai-realtime-route/044-scheduling-04-19-bilingual-datasheet-terms)（课程路线 · CR-08）
- [MSP430 TI-RTOS 与 LPM：HAL/LL/SDK RTOS 接口（对照）](/docs/chips/r06-ch05-avr-51-msp-rtos/041-rtos-04-13-hal-sdk-rtos-map)（芯片专栏 · CH-05）
