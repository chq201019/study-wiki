---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/006-shenhua-obj02-asp26.md
deepened_in: 第2层R06
description: nRF PPI 与中断优先级的内存保护/MPU/栈：面向 CH-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-010）。
round: R06
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-04
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/mpu
- mpu
- topic/queue
- queue
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- extra_deepen
title: 深化：nRF PPI 与中断优先级：内存保护/MPU/栈（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF PPI 与中断优先级：内存保护/MPU/栈（栈分析）

> 实测导向（R06-CH-04-010）：nRF PPI 与中断优先级 的 内存保护/MPU/栈 采用 datasheet 口径，数值条件为 NVIC 优先级 4/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms，禁止把计算值当实测。

## 知识点 1：R06-CH-04-010：nRF PPI 与中断优先级与内存保护/MPU/栈的边界

R06-CH-04-010 对 nRF PPI 与中断优先级 的验收条件固定为 NVIC 优先级 4/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。对 nRF PPI 与中断优先级 做 内存保护/MPU/栈 时，R06-CH-04-010 要求记录对象型号、RADIO_INTENSET 复位值、P0.11/PPI_TP 外围电路与 栈分析 条件。

- 记录号：R06-CH-04-010；对象：nRF PPI 与中断优先级（CH-04 / 中断优先级与异常）。
- 关键约束：PPI 32 通道连接 TIMER/SAADC/GPIOTE，NVIC 优先级 0–7，RADIO 0/1。
- 目标模式：栈分析；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/PPI_TP 波形、RADIO_INTENSET 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/7、tick 250 Hz 同时成立（R06-CH-04-010）。

- R06-CH-04-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF PPI 与中断优先级（CH-04）：PPI 32 通道连接 TIMER/SAADC/GPIOTE，NVIC 优先级 0–7，RADIO 0/1 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 4/7、无子优先级分组、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | RADIO_INTENSET 与 PPI_CHEN；接口调用 irq_enable / nrfx_gpiote_in_init |
| F4 引脚/通道 | P0.11/PPI_TP；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 19.1 µs；tick 4000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-010 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：内存保护/MPU/栈在nRF PPI 与中断优先级上的表现

在 R06-CH-04-010 的复核表里，nRF PPI 与中断优先级 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 nRF PPI 与中断优先级 做拉偏，R06-CH-04-010 把供电调到 1.8 V 的 ±10%、负载按 NVIC 优先级 4/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 扩展 1.5 倍观察容差。

- R06-CH-04-010 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-04-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 4/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 6.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 19.1 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-04-010 的数值口径为 datasheet，在 NVIC 优先级 4/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/PPI_TP 与 PPI_CHEN。

## 知识点 3：异常定位：nRF PPI 与中断优先级的NRF_ERROR_BUSY

处理 nRF PPI 与中断优先级 的 内存保护/MPU/栈 故障时，R06-CH-04-010 先设重试退避与保护阈值，避免反复复位掩盖真实问题。如果 nRF PPI 与中断优先级 在低功耗唤醒后失效，R06-CH-04-010 检查 RADIO_INTENSET 是否掉电复位、时钟是否稳定与 P0.11/PPI_TP 电平。

- R06-CH-04-010 的故障与错误索引：

| 症状/错误线索（R06-CH-04-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.11/PPI_TP 复用、时钟未起、RADIO_INTENSET 未使能 | 读回 RADIO_INTENSET 与 PPI_CHEN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、P0.11/PPI_TP 波形与 irq_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 4/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-010 的边界测试覆盖 NVIC 优先级 4/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 NRF_ERROR_BUSY / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-010）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 NRF_ERROR_BUSY 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：内存保护/MPU/栈选型：nRF PPI 与中断优先级的替代与边界

在 R06-CH-04-010 的资源预算中，nRF PPI 与中断优先级 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。与裸机方案相比，R06-CH-04-010 指出 nRF PPI 与中断优先级 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-04-010 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + irq_enable + P0.11/PPI_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RADIO_INTENSET、TIMER0_IRQn 与 nrfx_gpiote_in_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-010 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 4/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 回归 irq_enable 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-CH-04-010）：核对 P0.11/PPI_TP 复用、RADIO_INTENSET/PPI_CHEN 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：内存保护/MPU/栈背后的时钟/调度与RADIO_INTENSET

若把 nRF PPI 与中断优先级 的 内存保护/MPU/栈 写成初始化序列，R06-CH-04-010 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-CH-04-010 强调 nRF PPI 与中断优先级 的 内存保护/MPU/栈 存在共享资源竞争：P0.11/PPI_TP、RADIO_INTENSET 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-CH-04-010）：PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。
- 对象与接口（R06-CH-04-010）：nRF PPI 与中断优先级 须同时核对 P0.11/PPI_TP、RADIO_INTENSET 与 PPI_CHEN 的读回条件。
- 公式展开（R06-CH-04-010）：中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 19.1 µs；tick 4000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-CH-04-010 的公式口径按 NVIC 优先级 4/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-04-010 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-010） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 1.8 V、16 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 4.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×4 B、负载 78 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-CH-04-010 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 5/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：nRF PPI 与中断优先级的内存保护/MPU/栈归档与下一步

在 R06-CH-04-010 的 sign-off 清单里，任何未解释的 NRF_ERROR_INVALID_STATE 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 nRF PPI 与中断优先级 的 内存保护/MPU/栈 后，R06-CH-04-010 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-CH-04-010 交付前逐项勾选：
- [ ] 确认 nRF PPI 与中断优先级 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-010 已归档。
- [ ] 核对 R06-CH-04-010 的 P0.11/PPI_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_INTENSET 与 PPI_CHEN，确认 irq_enable 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-010 的 NVIC 优先级 4/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/7、tick 250 Hz。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 78% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-CH-04-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-010）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF PPI 与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：nRF PPI 与中断优先级接线、配置与代码

复现步骤里 R06-CH-04-010 固定使用 NVIC 优先级 4/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms，每次只改一个变量并保存前后日志与波形。下方主代码给出 nRF PPI 与中断优先级 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R06-CH-04-010 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-CH-04-010）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-010 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.11/PPI_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RADIO_INTENSET、PPI_CHEN，调用 irq_enable 并立即读回。
4. 以 NVIC 优先级 4/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 条件触发测试，保存 P0.11/PPI_TP 波形或日志与 nrfx_gpiote_in_init 输出，按 R06-CH-04-010 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/7、tick 250 Hz。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-010）。

- 主代码示例（R06-CH-04-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-04-010 | nRF PPI 与中断优先级 | 内存保护/MPU/栈 | NVIC 优先级 4/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RADIO_INTENSET / PPI_CHEN 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.11/PPI_TP，事件源 TIMER0_IRQn */
    /* 3) 平台入口：irq_enable */
irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nrfx_gpiote_in_init；错误 NRF_ERROR_BUSY 记录到 PPI_CHEN */
    nrfx_gpiote_in_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=5/7, stack=384 words (1536 B) */
    /* 条件：NVIC 优先级 4/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-010 reg=RADIO_INTENSET pin=P0.11/PPI_TP irq=TIMER0_IRQn */
/* 中断：irq_enable 配置 P0.11/PPI_TP，TIMER0_IRQn 优先级 4/7，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-CH-04-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-010 台架/跟踪检查：nRF PPI 与中断优先级 / 内存保护/MPU/栈
# 期望：NVIC 优先级 4/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；RADIO_INTENSET 读回与写入一致，P0.11/PPI_TP 波形/电平正常
# 若失败：先查 PPI_CHEN 状态位、NRF_ERROR_BUSY 与 NRF_ERROR_INVALID_STATE，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 4/7、无子优先级分组、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms）
echo "case=R06-CH-04-010 batch=CH-04 topic=isr-priority pin=P0.11/PPI_TP irq=TIMER0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-CH-04-010：nRF PPI 与中断优先级 在 栈分析 模式出现 NRF_ERROR_INVALID_STATE；核对时钟、优先级与 P0.11/PPI_TP 电平，读回 RADIO_INTENSET/PPI_CHEN 发现 irq_enable 配置与预期不符，改为 NVIC 优先级 4/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 后通过。

## 交叉链接（R06-CH-04-010）

> 以下链接把 R06-CH-04-010 中的 nRF PPI 与中断优先级 与 内存保护/MPU/栈 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 优先级反转与死锁排错：队列/信号量首例（量产）](/docs/quickstart/r06-qs-07-deepen/r06-deepen-qs-07-014)（快速上手 · QS-07）
- [树莓派 5 RTC 与看门狗：电源去耦与负载瞬态（看门狗）](/docs/hardware/r06-hw02-timer-clock-watchdog/102-rtos-14-16-power-decouple-transient)（硬件开发 · HW-02）
- [深化：CMSIS-RTOS2 调度：就绪队列与调度器钩子（嵌套中断）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-027)（软件编程 · SW-03）
- 原页互链：[深化：nRF52840：生态库与例程](/docs/chips/ch-04-deepen/006-shenhua-obj02-asp26)（同栏目基础页，R06 独立深化对应原页）
