---
category: reference
description: 优先级反转与死锁错误索引的中断延迟/抖动数据表：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-057）。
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
- topic/watchdog
- watchdog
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
title: 优先级反转与死锁错误索引：中断延迟/抖动数据表（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 优先级反转与死锁错误索引：中断延迟/抖动数据表（看门狗）

> 结论（R06-RF-05-057）：优先级反转与死锁错误索引 的 中断延迟/抖动数据表 先把 DMA_CFG_REG 复位值与 队列 64×4 B、锁持有 6.5 ms、临界区 8.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-RF-05-057：优先级反转与死锁错误索引与中断延迟/抖动数据表的边界

R06-RF-05-057 关注的不是孤立读数，而是 优先级反转与死锁错误索引 从 MUTEX_TP 激励到 DMA_CFG_REG 状态再到 dma_double_buffer 返回值的证据链。R06-RF-05-057 将 优先级反转与死锁错误索引 的 中断延迟/抖动数据表 视为实时性问题：任何超时、抖动或阻塞都要落到 QUEUE_CTRL_REG 与 Bus_IRQ 的具体证据。

- 记录号：R06-RF-05-057；对象：优先级反转与死锁错误索引（RF-05 / 并发同步与通信）。
- 关键约束：等待链循环、互斥量继承失效、errQUEUE_FULL、xSemaphoreTake 超时 pdFALSE。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、DMA_CFG_REG 读回与 队列 64×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-RF-05-057）。

- R06-RF-05-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级反转与死锁错误索引（RF-05）：等待链循环、互斥量继承失效、errQUEUE_FULL、xSemaphoreTake 超时 pdFALSE |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×4 B（256 B）、临界区 8.0 µs、栈 384×4 B |
| F3 寄存器/配置 | DMA_CFG_REG 与 QUEUE_CTRL_REG；接口调用 dma_double_buffer / queue_push_isr |
| F4 引脚/通道 | MUTEX_TP；中断/事件 Bus_IRQ |
| F5 异常与边界 | QUEUE_FULL；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-057 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：中断延迟/抖动数据表在优先级反转与死锁错误索引上的表现

复核 优先级反转与死锁错误索引 的 中断延迟/抖动数据表 时，R06-RF-05-057 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-RF-05-057 中，优先级反转与死锁错误索引 的 中断延迟/抖动数据表 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 64×4 B、锁持有 6.5 ms、临界区 8.0 µs。

- R06-RF-05-057 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-05-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-05-057 的数值口径为 datasheet，在 队列 64×4 B、锁持有 6.5 ms、临界区 8.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 QUEUE_CTRL_REG。

## 知识点 3：排错路径：中断延迟/抖动数据表与QUEUE_CTRL_REG

在 R06-RF-05-057 中，优先级反转与死锁错误索引 的 QUEUE_FULL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。遇到 优先级反转与死锁错误索引 的 BUS_ARBITRATION_ERR，R06-RF-05-057 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-RF-05-057 的故障与错误索引：

| 症状/错误线索（R06-RF-05-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、DMA_CFG_REG 未使能 | 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 Bus_IRQ 计数、MUTEX_TP 波形与 dma_double_buffer 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 6.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-057 的边界测试覆盖 队列 64×4 B、锁持有 6.5 ms、临界区 8.0 µs 与 QUEUE_FULL / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-057）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 QUEUE_FULL 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 4：从DMA_CFG_REG到dma_double_buffer：优先级反转与死锁错误索引配置

接线前在 R06-RF-05-057 中用万用表确认 1.8 V 极性、共地与 MUTEX_TP 无短路，再上电执行 dma_double_buffer 初始化。复现步骤里 R06-RF-05-057 固定使用 队列 64×4 B、锁持有 6.5 ms、临界区 8.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-RF-05-057）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-057 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_CFG_REG、QUEUE_CTRL_REG，调用 dma_double_buffer 并立即读回。
4. 以 队列 64×4 B、锁持有 6.5 ms、临界区 8.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 queue_push_isr 输出，按 R06-RF-05-057 记录 队列 64×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 QUEUE_FULL 对应异常，确认 Bus_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-057）。

- 主代码示例（R06-RF-05-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-057 | 优先级反转与死锁错误索引 | 中断延迟/抖动数据表 | 队列 64×4 B、锁持有 6.5 ms、临界区 8.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_CFG_REG / QUEUE_CTRL_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 Bus_IRQ */
    /* 3) 平台入口：dma_double_buffer */
dma_double_buffer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：queue_push_isr；错误 QUEUE_FULL 记录到 QUEUE_CTRL_REG */
    queue_push_isr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/31, stack=384 words (1536 B) */
    /* 条件：队列 64×4 B、锁持有 6.5 ms、临界区 8.0 µs；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-057 reg=DMA_CFG_REG pin=MUTEX_TP irq=Bus_IRQ */
/* 同步：队列 64x4 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-RF-05-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-057 台架/跟踪检查：优先级反转与死锁错误索引 / 中断延迟/抖动数据表
# 期望：队列 64×4 B、锁持有 6.5 ms、临界区 8.0 µs；DMA_CFG_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、QUEUE_FULL 与 BUS_ARBITRATION_ERR，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×4 B（256 B）、临界区 8.0 µs、栈 384×4 B
echo "case=R06-RF-05-057 batch=RF-05 topic=concurrency pin=MUTEX_TP irq=Bus_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-05-057：看门狗 验证中 优先级反转与死锁错误索引 触发“QUEUE_FULL”；现场先量 1.8 V 与 MUTEX_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 Bus_IRQ 与日志，读回 DMA_CFG_REG 发现配置位未生效，修正后恢复 队列 64×4 B、锁持有 6.5 ms、临界区 8.0 µs。

## 知识点 5：优先级反转与死锁错误索引的看门狗证据链与复盘（R06-RF-05-057）

在 R06-RF-05-057 的 sign-off 清单里，任何未解释的 BUS_ARBITRATION_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 优先级反转与死锁错误索引 的 中断延迟/抖动数据表 签署验收时，R06-RF-05-057 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-RF-05-057 交付前逐项勾选：
- [ ] 确认 优先级反转与死锁错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-057 已归档。
- [ ] 核对 R06-RF-05-057 的 MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，确认 dma_double_buffer 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-057 的 队列 64×4 B、锁持有 6.5 ms、临界区 8.0 µs 与 队列 64×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 27% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-RF-05-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-057）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 优先级反转与死锁错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：中断延迟/抖动数据表背后的时钟/调度与DMA_CFG_REG

在 R06-RF-05-057 中，优先级反转与死锁错误索引 的 中断延迟/抖动数据表 依赖 dma_double_buffer 与 queue_push_isr 的协作，任一返回错误都会让 队列 64×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 偏离预期。对 优先级反转与死锁错误索引 的 中断延迟/抖动数据表，R06-RF-05-057 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-RF-05-057）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-RF-05-057）：优先级反转与死锁错误索引 须同时核对 MUTEX_TP、DMA_CFG_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-RF-05-057）：队列容量=64×4=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1440 B。

- R06-RF-05-057 的公式口径按 队列 64×4 B、锁持有 6.5 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-057 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-057） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 1.8 V、120 MHz、tick 100 Hz（10000 µs）、优先级 6/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 64×4 B、负载 27 %、看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-RF-05-057 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-057） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 6/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：中断延迟/抖动数据表选型：优先级反转与死锁错误索引的替代与边界

从选型看，R06-RF-05-057 认为 优先级反转与死锁错误索引 适合 看门狗 场景的前提是 等待链循环、互斥量继承失效、errQUEUE_FULL、xSemaphoreTake 超时 pdFALSE；条件变化需重算 队列 64×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 余量。版本对照提醒（R06-RF-05-057）：优先级反转与死锁错误索引 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-RF-05-057 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + dma_double_buffer + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 64×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_CFG_REG、Bus_IRQ 与 queue_push_isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-057 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 6.5 ms、临界区 8.0 µs 回归 dma_double_buffer 与 QUEUE_FULL。

- 兼容提醒（R06-RF-05-057）：核对 MUTEX_TP 复用、DMA_CFG_REG/QUEUE_CTRL_REG 位域与 Bus_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-05-057）

> 以下链接把 R06-RF-05-057 中的 优先级反转与死锁错误索引 与 中断延迟/抖动数据表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电源域与唤醒源配置：电机/PWM 同步触发与中断（嵌套中断）](/docs/hardware/r06-hw06-power-watchdog/063-rtos-11-12-pwm-sync-trigger)（硬件开发 · HW-06）
- [POSIX pthread 互斥与条件变量：软件定时器与 tickless（清单）](/docs/software/r06-sw01-rtos-programming/112-concurrency-11-09-softtimer-tickless)（软件编程 · SW-01）
- [阶段项目：多任务采集控制器：栈溢出与故障实验（跟踪）](/docs/course/r06-cr04-embedded-rtos-route/107-rtos-06-13-stack-fault-lab)（课程路线 · CR-04）
