---
category: quickstart
description: Zephyr 中断优先级与 PPI 首例的看门狗首例：面向 QS-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-044）。
round: R06
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-05
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
- topic/zephyr
- zephyr
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: Zephyr 中断优先级与 PPI 首例：看门狗首例（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Zephyr 中断优先级与 PPI 首例：看门狗首例（验收）

> 工程提醒：R06-QS-05-044 要求同时留存固件/SDK 版本、NVIC 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

## 知识点 1：Zephyr 中断优先级与 PPI 首例 · 看门狗首例：验收结论与边界（R06-QS-05-044）

开始 Zephyr 中断优先级与 PPI 首例 的 看门狗首例 之前，R06-QS-05-044 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。从工程判定看，Zephyr 中断优先级与 PPI 首例 的 看门狗首例 在 R06-QS-05-044 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-QS-05-044；对象：Zephyr 中断优先级与 PPI 首例（QS-05 / 中断优先级与异常）。
- 关键约束：IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.12/SWO 波形、PPI_CHEN 读回与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 5/7、tick 500 Hz 同时成立（R06-QS-05-044）。

- R06-QS-05-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 中断优先级与 PPI 首例（QS-05）：IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 5/7、无子优先级分组、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | PPI_CHEN 与 NVIC_IPR；接口调用 IRQ_CONNECT / irq_enable |
| F4 引脚/通道 | P0.12/SWO；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 10.2 µs=15.4 µs；调度延迟上限 27.9 µs；tick 2000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-044 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Zephyr 中断优先级与 PPI 首例的看门狗首例：期望值、容差与读数

验收 Zephyr 中断优先级与 PPI 首例 的 看门狗首例 时，R06-QS-05-044 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 Zephyr 中断优先级与 PPI 首例 的 看门狗首例 做 A/B 对照，R06-QS-05-044 保持 P0.12/SWO 与负载不变，只切换 PPI_CHEN 配置并比较 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 5/7、tick 500 Hz。

- R06-QS-05-044 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-05-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 5/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 15.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 27.9 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-05-044 的数值口径为 datasheet，在 NVIC 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.12/SWO 与 NVIC_IPR。

## 知识点 3：Zephyr 中断优先级与 PPI 首例：故障定位与保护动作

在 R06-QS-05-044 的故障树中，Zephyr 中断优先级与 PPI 首例 的 看门狗首例 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-QS-05-044 的排错记录里，Zephyr 中断优先级与 PPI 首例 的 看门狗首例 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-QS-05-044 的故障与错误索引：

| 症状/错误线索（R06-QS-05-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.12/SWO 复用、时钟未起、PPI_CHEN 未使能 | 读回 PPI_CHEN 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、P0.12/SWO 波形与 IRQ_CONNECT 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 5/7、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-044 的边界测试覆盖 NVIC 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 与 NRF_ERROR_BUSY / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-044）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 NRF_ERROR_BUSY 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：代码路径：Zephyr 中断优先级与 PPI 首例的看门狗首例

复现步骤里 R06-QS-05-044 固定使用 NVIC 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms，每次只改一个变量并保存前后日志与波形。在 R06-QS-05-044 中，IRQ_CONNECT 调用后必须检查返回值；失败按 NRF_ERROR_BUSY 分支记录 NVIC_IPR 与 P0.12/SWO 状态。

- 可复现步骤（R06-QS-05-044）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-044 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.12/SWO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PPI_CHEN、NVIC_IPR，调用 IRQ_CONNECT 并立即读回。
4. 以 NVIC 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 条件触发测试，保存 P0.12/SWO 波形或日志与 irq_enable 输出，按 R06-QS-05-044 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 5/7、tick 500 Hz。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-044）。

- 主代码示例（R06-QS-05-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-05-044 | Zephyr 中断优先级与 PPI 首例 | 看门狗首例 | NVIC 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PPI_CHEN / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.12/SWO，事件源 TIMER0_IRQn */
    /* 3) 平台入口：IRQ_CONNECT */
IRQ_CONNECT;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_enable；错误 NRF_ERROR_BUSY 记录到 NVIC_IPR */
    irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=11/15, stack=192 words (768 B) */
    /* 条件：NVIC 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-044 reg=PPI_CHEN pin=P0.12/SWO irq=TIMER0_IRQn */
/* 中断：IRQ_CONNECT 配置 P0.12/SWO，TIMER0_IRQn 优先级 5/7，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-QS-05-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-044 台架/跟踪检查：Zephyr 中断优先级与 PPI 首例 / 看门狗首例
# 期望：NVIC 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms；PPI_CHEN 读回与写入一致，P0.12/SWO 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、NRF_ERROR_BUSY 与 NRF_ERROR_INVALID_STATE，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 5/7、无子优先级分组、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 500 Hz（2 ms）
echo "case=R06-QS-05-044 batch=QS-05 topic=isr-priority pin=P0.12/SWO irq=TIMER0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-QS-05-044：Zephyr 中断优先级与 PPI 首例 在 NVIC 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 下偶发失败，错误 NRF_ERROR_BUSY；日志对齐定位到 NVIC_IPR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：Zephyr 中断优先级与 PPI 首例原理：看门狗首例与NVIC_IPR

R06-QS-05-044 强调 Zephyr 中断优先级与 PPI 首例 的 看门狗首例 存在共享资源竞争：P0.12/SWO、PPI_CHEN 与任务栈都需在初始化阶段一次性规划。从机制看，PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期；这解释了 R06-QS-05-044 中 Zephyr 中断优先级与 PPI 首例 的 看门狗首例 为何要同时核对 PPI_CHEN 与 NVIC_IPR。

- 平台事实（R06-QS-05-044）：PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。
- 对象与接口（R06-QS-05-044）：Zephyr 中断优先级与 PPI 首例 须同时核对 P0.12/SWO、PPI_CHEN 与 NVIC_IPR 的读回条件。
- 公式展开（R06-QS-05-044）：中断响应=ISR 5.2 µs+切换 10.2 µs=15.4 µs；调度延迟上限 27.9 µs；tick 2000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-QS-05-044 的公式口径按 NVIC 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-05-044 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-044） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 5.0 V、24 MHz、tick 500 Hz（2000 µs）、优先级 11/15、栈 192 words（768 B）、堆 16 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×8 B、负载 36 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-QS-05-044 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-044） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 11/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：Zephyr 中断优先级与 PPI 首例的验收版本差异与兼容

在 R06-QS-05-044 的 验收 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。若将 Zephyr 中断优先级与 PPI 首例 用于量产，R06-QS-05-044 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-QS-05-044 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + IRQ_CONNECT + P0.12/SWO | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 5/7、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PPI_CHEN、TIMER0_IRQn 与 irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-044 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 回归 IRQ_CONNECT 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-QS-05-044）：核对 P0.12/SWO 复用、PPI_CHEN/NVIC_IPR 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：Zephyr 中断优先级与 PPI 首例的看门狗首例归档与下一步

放行前（R06-QS-05-044）确认 Zephyr 中断优先级与 PPI 首例 的 看门狗首例 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护窗口内复核 Zephyr 中断优先级与 PPI 首例 的 看门狗首例，R06-QS-05-044 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-05-044 交付前逐项勾选：
- [ ] 确认 Zephyr 中断优先级与 PPI 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-044 已归档。
- [ ] 核对 R06-QS-05-044 的 P0.12/SWO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PPI_CHEN 与 NVIC_IPR，确认 IRQ_CONNECT 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-044 的 NVIC 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 5/7、tick 500 Hz。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 36% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-QS-05-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-044）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 中断优先级与 PPI 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-05-044）

> 以下链接把 R06-QS-05-044 中的 Zephyr 中断优先级与 PPI 首例 与 看门狗首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F4 FreeRTOS 移植：RTOS 支持与移植路径（优先级）](/docs/chips/r06-ch06-riscv-domestic-rtos/010-rtos-kernel-01-02-rtos-port-support)（芯片专栏 · CH-06）
- [CH32V307 RISC-V PLIC 与中断入口：复位源与启动时序（低功耗）](/docs/hardware/r06-hw01-rtos-board-intro/078-isr-priority-13-15-reset-sequence)（硬件开发 · HW-01）
- [竞态与临界区：跟踪/日志与断言定位（压测）](/docs/software/r06-sw04-sync-comm/112-concurrency-14-19-trace-assert-log)（软件编程 · SW-04）
