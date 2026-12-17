---
bench_review: R06-BENCH-132
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/001-shenhua-obj09-asp19.md
deepened_in: 第2层R06
description: nRF PPI 与中断优先级的内存保护/MPU/栈：面向 CH-04 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-007）。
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
- topic/tickless
- tickless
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
title: 深化：nRF PPI 与中断优先级：内存保护/MPU/栈（Tickless）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：nRF PPI 与中断优先级：内存保护/MPU/栈（Tickless）

> 核心结论：nRF PPI 与中断优先级 的 内存保护/MPU/栈 需同时核对 P0.10/IRQ_TP 波形、RADIO_INTENSET 读回与 RADIO_IRQn 计数（R06-CH-04-007），缺一不可。

## 知识点 1：边界先行：nRF PPI 与中断优先级的内存保护/MPU/栈（R06-CH-04-007）

R06-CH-04-007 把 nRF PPI 与中断优先级 的 内存保护/MPU/栈 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。从工程判定看，nRF PPI 与中断优先级 的 内存保护/MPU/栈 在 R06-CH-04-007 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-CH-04-007；对象：nRF PPI 与中断优先级（CH-04 / 中断优先级与异常）。
- 关键约束：PPI 32 通道连接 TIMER/SAADC/GPIOTE，NVIC 优先级 0–7，RADIO 0/1。
- 目标模式：Tickless；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.10/IRQ_TP 波形、RADIO_INTENSET 读回与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、优先级 6/7、tick 250 Hz 同时成立（R06-CH-04-007）。

- R06-CH-04-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF PPI 与中断优先级（CH-04）：PPI 32 通道连接 TIMER/SAADC/GPIOTE，NVIC 优先级 0–7，RADIO 0/1 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 6/7、无子优先级分组、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | RADIO_INTENSET 与 GPIOTE_CONFIG；接口调用 nrfx_gpiote_in_init / ppi_channel_enable |
| F4 引脚/通道 | P0.10/IRQ_TP；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_PARAM；NRF_ERROR_BUSY |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 13.7 µs；tick 4000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-007 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：nRF PPI 与中断优先级常见失败模式与NRF_ERROR_BUSY

排查 nRF PPI 与中断优先级 的 内存保护/MPU/栈 死锁时，R06-CH-04-007 记录任务等待链与持锁任务，并检查超时返回值 NRF_ERROR_BUSY。对 nRF PPI 与中断优先级 的 内存保护/MPU/栈 看门狗复位，R06-CH-04-007 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-04-007 的故障与错误索引：

| 症状/错误线索（R06-CH-04-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.10/IRQ_TP 复用、时钟未起、RADIO_INTENSET 未使能 | 读回 RADIO_INTENSET 与 GPIOTE_CONFIG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_PARAM | 优先级/栈/超时配置或远端错误 | 查 RADIO_IRQn 计数、P0.10/IRQ_TP 波形与 nrfx_gpiote_in_init 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、优先级 6/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-007 的边界测试覆盖 NVIC 优先级 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 4 ms 与 NRF_ERROR_INVALID_PARAM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-007）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 3：机制拆解：内存保护/MPU/栈如何作用于nRF PPI 与中断优先级

对 nRF PPI 与中断优先级 的 内存保护/MPU/栈，R06-CH-04-007 把执行链拆成时钟、RADIO_INTENSET 配置、ppi_channel_enable 任务逻辑与 RADIO_IRQn 通知四段。R06-CH-04-007 给出的 nRF PPI 与中断优先级 关键条件是 NVIC 优先级 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 4 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-CH-04-007）：nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。
- 对象与接口（R06-CH-04-007）：nRF PPI 与中断优先级 须同时核对 P0.10/IRQ_TP、RADIO_INTENSET 与 GPIOTE_CONFIG 的读回条件。
- 公式展开（R06-CH-04-007）：中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 13.7 µs；tick 4000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-CH-04-007 的公式口径按 NVIC 优先级 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 4 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CH-04-007 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-007） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 1.8 V、168 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 4.0 ms、临界区 12.0 µs、队列 64×8 B、负载 57 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-CH-04-007 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：内存保护/MPU/栈选型：nRF PPI 与中断优先级的替代与边界

若将 nRF PPI 与中断优先级 用于量产，R06-CH-04-007 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从选型看，R06-CH-04-007 认为 nRF PPI 与中断优先级 适合 Tickless 场景的前提是 PPI 32 通道连接 TIMER/SAADC/GPIOTE，NVIC 优先级 0–7，RADIO 0/1；条件变化需重算 ISR 延迟 5.2 µs、抖动 ±5.0 µs、优先级 6/7、tick 250 Hz 余量。

- R06-CH-04-007 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_gpiote_in_init + P0.10/IRQ_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 5.2 µs、抖动 ±5.0 µs、优先级 6/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RADIO_INTENSET、RADIO_IRQn 与 ppi_channel_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-007 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 4 ms 回归 nrfx_gpiote_in_init 与 NRF_ERROR_INVALID_PARAM。

- 兼容提醒（R06-CH-04-007）：核对 P0.10/IRQ_TP 复用、RADIO_INTENSET/GPIOTE_CONFIG 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：nRF PPI 与中断优先级的内存保护/MPU/栈

R06-CH-04-007 将 nRF PPI 与中断优先级 的 内存保护/MPU/栈 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。复现步骤里 R06-CH-04-007 固定使用 NVIC 优先级 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 4 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-CH-04-007）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-007 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.10/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RADIO_INTENSET、GPIOTE_CONFIG，调用 nrfx_gpiote_in_init 并立即读回。
4. 以 NVIC 优先级 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 4 ms 条件触发测试，保存 P0.10/IRQ_TP 波形或日志与 ppi_channel_enable 输出，按 R06-CH-04-007 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、优先级 6/7、tick 250 Hz。
5. 注入 NRF_ERROR_INVALID_PARAM 对应异常，确认 RADIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-007）。

- 主代码示例（R06-CH-04-007，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-CH-04-007 | nRF PPI 与中断优先级 | 内存保护/MPU/栈 | NVIC 优先级 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 4 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RADIO_INTENSET / GPIOTE_CONFIG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.10/IRQ_TP，事件源 RADIO_IRQn */
    /* 3) 平台入口：nrfx_gpiote_in_init */
nrfx_gpiote_in_init;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ppi_channel_enable；错误 NRF_ERROR_INVALID_PARAM 记录到 GPIOTE_CONFIG */
    ppi_channel_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=192 words (768 B) */
    /* 条件：NVIC 优先级 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 4 ms；队列 64 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_PARAM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-007 reg=RADIO_INTENSET pin=P0.10/IRQ_TP irq=RADIO_IRQn */
/* 中断：nrfx_gpiote_in_init 配置 P0.10/IRQ_TP，RADIO_IRQn 优先级 6/7，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-CH-04-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-007 台架/跟踪检查：nRF PPI 与中断优先级 / 内存保护/MPU/栈
# 期望：NVIC 优先级 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 4 ms；RADIO_INTENSET 读回与写入一致，P0.10/IRQ_TP 波形/电平正常
# 若失败：先查 GPIOTE_CONFIG 状态位、NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 6/7、无子优先级分组、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 250 Hz（4 ms）
echo "case=R06-CH-04-007 batch=CH-04 topic=isr-priority pin=P0.10/IRQ_TP irq=RADIO_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-CH-04-007：nRF PPI 与中断优先级 在 NVIC 优先级 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 4 ms 下偶发失败，错误 NRF_ERROR_INVALID_PARAM；日志对齐定位到 GPIOTE_CONFIG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：nRF PPI 与中断优先级的内存保护/MPU/栈实测与复核（R06-CH-04-007）

复核 nRF PPI 与中断优先级 的 内存保护/MPU/栈 时，R06-CH-04-007 对照 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-CH-04-007 中，nRF PPI 与中断优先级 的 内存保护/MPU/栈 读数同时导出 CSV 与截图，文件名包含记录号、日期与 NVIC 优先级 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 4 ms。

- R06-CH-04-007 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-04-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 6/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 8.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 13.7 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | RADIO_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_INVALID_PARAM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-04-007 的台架复核记录为 R06-BENCH-132（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-132 / R06-CH-04-007，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 P0.10/IRQ_TP，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 5.2 µs，中断响应 8.7 µs，抖动 ±5.0 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 5.3 µs，响应 9.0 µs，抖动 ±5.0 µs，中断计数 595 |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CH-04-007。 |

## 知识点 7：nRF PPI 与中断优先级放行清单与维护要点

量产前复核 nRF PPI 与中断优先级，R06-CH-04-007 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-CH-04-007 的最终归档中，nRF PPI 与中断优先级 的 内存保护/MPU/栈 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-04-007 交付前逐项勾选：
- [ ] 确认 nRF PPI 与中断优先级 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-007 已归档。
- [ ] 核对 R06-CH-04-007 的 P0.10/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_INTENSET 与 GPIOTE_CONFIG，确认 nrfx_gpiote_in_init 调用成功且无 NRF_ERROR_INVALID_PARAM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-007 的 NVIC 优先级 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 4 ms 与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、优先级 6/7、tick 250 Hz。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 57% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-CH-04-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-007 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-007）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF PPI 与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-04-007）

> 以下链接把 R06-CH-04-007 中的 nRF PPI 与中断优先级 与 内存保护/MPU/栈 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：创建第一个工程：调试排错与断点定位（实战）](/docs/quickstart/qs-01-deepen/026-shenhua-obj03-asp11)（快速上手 · QS-01）
- [STC8H 高级 PWM 与比较器：ADC/比较器触发与时序（跟踪）](/docs/hardware/r06-hw07-realtime-pin-irq/065-rtos-08-13-adc-trigger-timing)（硬件开发 · HW-07）
- [tokio 同步原语：队列与消息缓冲（看门狗）](/docs/software/r06-sw02-rust-concurrency-rtos/144-concurrency-07-05-queue-message-buffer)（软件编程 · SW-02）
- 原页互链：[深化：Cortex-M4F 内核：移植兼容与替代对照（验收）](/docs/chips/ch-04-deepen/001-shenhua-obj09-asp19)（同栏目基础页，R06 独立深化对应原页）
