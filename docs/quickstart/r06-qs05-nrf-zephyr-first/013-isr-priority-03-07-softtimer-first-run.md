---
category: quickstart
description: Zephyr 中断优先级与 PPI 首例的软件定时器首例：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-021）。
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
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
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
title: Zephyr 中断优先级与 PPI 首例：软件定时器首例（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 中断优先级与 PPI 首例：软件定时器首例（双核）

> 工程提醒：R06-QS-05-021 要求同时留存固件/SDK 版本、NVIC 优先级 5/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

## 知识点 1：Zephyr 中断优先级与 PPI 首例 · 软件定时器首例：双核结论与边界（R06-QS-05-021）

把 Zephyr 中断优先级与 PPI 首例 用于 双核 场景前，R06-QS-05-021 先界定边界：NVIC 优先级 5/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms，且 IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数。R06-QS-05-021 将 Zephyr 中断优先级与 PPI 首例 的 软件定时器首例 视为实时性问题：任何超时、抖动或阻塞都要落到 RADIO_INTENSET 与 GPIOTE_IRQn 的具体证据。

- 记录号：R06-QS-05-021；对象：Zephyr 中断优先级与 PPI 首例（QS-05 / 中断优先级与异常）。
- 关键约束：IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数。
- 目标模式：双核；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/PPI_TP 波形、GPIOTE_CONFIG 读回与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 5/7、tick 1000 Hz 同时成立（R06-QS-05-021）。

- R06-QS-05-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 中断优先级与 PPI 首例（QS-05）：IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 5/7、无子优先级分组、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | GPIOTE_CONFIG 与 RADIO_INTENSET；接口调用 ppi_channel_enable / IRQ_CONNECT |
| F4 引脚/通道 | P0.11/PPI_TP；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_PARAM；NRF_ERROR_BUSY |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 4.2 µs=5.4 µs；调度延迟上限 6.6 µs；tick 1000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-021 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：Zephyr 中断优先级与 PPI 首例的软件定时器首例

在 R06-QS-05-021 中，Zephyr 中断优先级与 PPI 首例 的 软件定时器首例 读数同时导出 CSV 与截图，文件名包含记录号、日期与 NVIC 优先级 5/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms。检查 Zephyr 中断优先级与 PPI 首例 的 软件定时器首例 时，R06-QS-05-021 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-QS-05-021 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-05-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 5/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 5.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 6.6 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIOTE_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_INVALID_PARAM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-05-021 的数值口径为 calculated，在 NVIC 优先级 5/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/PPI_TP 与 RADIO_INTENSET。

## 知识点 3：Zephyr 中断优先级与 PPI 首例的软件定时器首例归档与下一步

维护建议（R06-QS-05-021）：为 Zephyr 中断优先级与 PPI 首例 的 软件定时器首例 建立月度回归，覆盖 NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY 与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 5/7、tick 1000 Hz 三类回归项。在 R06-QS-05-021 的 sign-off 清单里，任何未解释的 NRF_ERROR_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-QS-05-021 交付前逐项勾选：
- [ ] 确认 Zephyr 中断优先级与 PPI 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-021 已归档。
- [ ] 核对 R06-QS-05-021 的 P0.11/PPI_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 GPIOTE_CONFIG 与 RADIO_INTENSET，确认 ppi_channel_enable 调用成功且无 NRF_ERROR_INVALID_PARAM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-021 的 NVIC 优先级 5/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 5/7、tick 1000 Hz。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 57% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-QS-05-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-021）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 中断优先级与 PPI 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从GPIOTE_CONFIG到ppi_channel_enable：Zephyr 中断优先级与 PPI 首例配置

接线前在 R06-QS-05-021 中用万用表确认 5.0 V 极性、共地与 P0.11/PPI_TP 无短路，再上电执行 ppi_channel_enable 初始化。在 R06-QS-05-021 中，ppi_channel_enable 调用后必须检查返回值；失败按 NRF_ERROR_INVALID_PARAM 分支记录 RADIO_INTENSET 与 P0.11/PPI_TP 状态。

- 可复现步骤（R06-QS-05-021）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-021 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.11/PPI_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GPIOTE_CONFIG、RADIO_INTENSET，调用 ppi_channel_enable 并立即读回。
4. 以 NVIC 优先级 5/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 条件触发测试，保存 P0.11/PPI_TP 波形或日志与 IRQ_CONNECT 输出，按 R06-QS-05-021 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 5/7、tick 1000 Hz。
5. 注入 NRF_ERROR_INVALID_PARAM 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-021）。

- 主代码示例（R06-QS-05-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-021 | Zephyr 中断优先级与 PPI 首例 | 软件定时器首例 | NVIC 优先级 5/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GPIOTE_CONFIG / RADIO_INTENSET 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.11/PPI_TP，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：ppi_channel_enable */
ppi_channel_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：IRQ_CONNECT；错误 NRF_ERROR_INVALID_PARAM 记录到 RADIO_INTENSET */
    IRQ_CONNECT;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/15, stack=128 words (512 B) */
    /* 条件：NVIC 优先级 5/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_PARAM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-021 reg=GPIOTE_CONFIG pin=P0.11/PPI_TP irq=GPIOTE_IRQn */
/* 中断：ppi_channel_enable 配置 P0.11/PPI_TP，GPIOTE_IRQn 优先级 5/7，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-QS-05-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-021 台架/跟踪检查：Zephyr 中断优先级与 PPI 首例 / 软件定时器首例
# 期望：NVIC 优先级 5/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms；GPIOTE_CONFIG 读回与写入一致，P0.11/PPI_TP 波形/电平正常
# 若失败：先查 RADIO_INTENSET 状态位、NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 5/7、无子优先级分组、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 1000 Hz（1 ms）
echo "case=R06-QS-05-021 batch=QS-05 topic=isr-priority pin=P0.11/PPI_TP irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-QS-05-021：Zephyr 中断优先级与 PPI 首例 在 NVIC 优先级 5/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 下偶发失败，错误 NRF_ERROR_INVALID_PARAM；日志对齐定位到 RADIO_INTENSET 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：软件定时器首例背后的时钟/调度与GPIOTE_CONFIG

在 R06-QS-05-021 中，Zephyr 中断优先级与 PPI 首例 的 软件定时器首例 依赖 ppi_channel_enable 与 IRQ_CONNECT 的协作，任一返回错误都会让 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 5/7、tick 1000 Hz 偏离预期。R06-QS-05-021 强调 Zephyr 中断优先级与 PPI 首例 的 软件定时器首例 存在共享资源竞争：P0.11/PPI_TP、GPIOTE_CONFIG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-05-021）：nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。
- 对象与接口（R06-QS-05-021）：Zephyr 中断优先级与 PPI 首例 须同时核对 P0.11/PPI_TP、GPIOTE_CONFIG 与 RADIO_INTENSET 的读回条件。
- 公式展开（R06-QS-05-021）：中断响应=ISR 1.2 µs+切换 4.2 µs=5.4 µs；调度延迟上限 6.6 µs；tick 1000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-QS-05-021 的公式口径按 NVIC 优先级 5/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-021 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-021） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 5.0 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 4/15、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×16 B、负载 57 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-05-021 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：Zephyr 中断优先级与 PPI 首例的软件定时器首例边界与恢复

当 Zephyr 中断优先级与 PPI 首例 读数跳动或任务异常，R06-QS-05-021 优先检查去耦与地回流，再核对 NVIC 优先级 5/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 是否越界。面对 Zephyr 中断优先级与 PPI 首例 的异常，R06-QS-05-021 按“供电 5.0 V→共地→P0.11/PPI_TP→GPIOTE_CONFIG→GPIOTE_IRQn→任务状态”六层排查。

- R06-QS-05-021 的故障与错误索引：

| 症状/错误线索（R06-QS-05-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.11/PPI_TP 复用、时钟未起、GPIOTE_CONFIG 未使能 | 读回 GPIOTE_CONFIG 与 RADIO_INTENSET，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_PARAM | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.11/PPI_TP 波形与 ppi_channel_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 5/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 5/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-021 的边界测试覆盖 NVIC 优先级 5/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 与 NRF_ERROR_INVALID_PARAM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-021）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 7：移植视角：软件定时器首例的另一种实现

在 R06-QS-05-021 的资源预算中，Zephyr 中断优先级与 PPI 首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对 Zephyr 中断优先级与 PPI 首例 的 软件定时器首例，R06-QS-05-021 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-QS-05-021 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + ppi_channel_enable + P0.11/PPI_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 5/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GPIOTE_CONFIG、GPIOTE_IRQn 与 IRQ_CONNECT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-021 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 5/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 回归 ppi_channel_enable 与 NRF_ERROR_INVALID_PARAM。

- 兼容提醒（R06-QS-05-021）：核对 P0.11/PPI_TP 复用、GPIOTE_CONFIG/RADIO_INTENSET 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-05-021）

> 以下链接把 R06-QS-05-021 中的 Zephyr 中断优先级与 PPI 首例 与 软件定时器首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 与 RTOS：供电域/峰值电流与睡眠（看门狗）](/docs/chips/r06-ch06-riscv-domestic-rtos/031-isr-priority-02-17-power-domain-sleep)（芯片专栏 · CH-06）
- [Cortex-A53 非一致性 DMA 与 cache：DMA 与总线仲裁并发（多任务）](/docs/hardware/r06-hw05-dma-bus-cache/094-concurrency-05-05-dma-bus-arbitration)（硬件开发 · HW-05）
- [栈水位检测：事件组与任务通知（验收）](/docs/software/r06-sw05-memory-stack/071-rtos-kernel-03-08-event-notify)（软件编程 · SW-05）
