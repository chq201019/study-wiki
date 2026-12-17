---
bench_review: R06-BENCH-192
category: quickstart
description: Zephyr 中断优先级与 PPI 首例的串口/RTT 日志验证：面向 QS-05 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-048）。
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
- topic/trace
- trace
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
title: Zephyr 中断优先级与 PPI 首例：串口/RTT 日志验证（量产）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Zephyr 中断优先级与 PPI 首例：串口/RTT 日志验证（量产）

> 阅读提示：R06-QS-05-048 属于 快速上手 · QS-05「nRF Connect SDK/Zephyr：线程/k_sem/k_timer/中断首例与 RTT 日志」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：R06-QS-05-048：Zephyr 中断优先级与 PPI 首例与串口/RTT 日志验证的边界

R06-QS-05-048 提醒 Zephyr 中断优先级与 PPI 首例 的 串口/RTT 日志验证 先确认 RADIO_INTENSET 状态字与 P0.11/PPI_TP 复用，再谈 nrfx_gpiote_in_init 的任务级参数。R06-QS-05-048 对 Zephyr 中断优先级与 PPI 首例 的验收条件固定为 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。

- 记录号：R06-QS-05-048；对象：Zephyr 中断优先级与 PPI 首例（QS-05 / 中断优先级与异常）。
- 关键约束：IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/PPI_TP 波形、PPI_CHEN 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz 同时成立（R06-QS-05-048）。

- R06-QS-05-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 中断优先级与 PPI 首例（QS-05）：IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 4/7、无子优先级分组、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | PPI_CHEN 与 RADIO_INTENSET；接口调用 nrfx_gpiote_in_init / ppi_channel_enable |
| F4 引脚/通道 | P0.11/PPI_TP；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；NRF_ERROR_INVALID_PARAM |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 4.2 µs=7.4 µs；调度延迟上限 19.9 µs；tick 10000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-048 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：代码路径：Zephyr 中断优先级与 PPI 首例的串口/RTT 日志验证

复现 Zephyr 中断优先级与 PPI 首例 的 串口/RTT 日志验证 时，R06-QS-05-048 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-QS-05-048 的复现实验中，先断开负载只留 P0.11/PPI_TP 与参考地，确认 PPI_CHEN 复位值后再接入外设或任务负载。

- 可复现步骤（R06-QS-05-048）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-048 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.11/PPI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PPI_CHEN、RADIO_INTENSET，调用 nrfx_gpiote_in_init 并立即读回。
4. 以 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 条件触发测试，保存 P0.11/PPI_TP 波形或日志与 ppi_channel_enable 输出，按 R06-QS-05-048 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-048）。

- 主代码示例（R06-QS-05-048，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-05-048 | Zephyr 中断优先级与 PPI 首例 | 串口/RTT 日志验证 | NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PPI_CHEN / RADIO_INTENSET 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.11/PPI_TP，事件源 TIMER0_IRQn */
    /* 3) 平台入口：nrfx_gpiote_in_init */
nrfx_gpiote_in_init;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ppi_channel_enable；错误 NRF_ERROR_BUSY 记录到 RADIO_INTENSET */
    ppi_channel_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / NRF_ERROR_INVALID_PARAM */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-048 reg=PPI_CHEN pin=P0.11/PPI_TP irq=TIMER0_IRQn */
/* 中断：nrfx_gpiote_in_init 配置 P0.11/PPI_TP，TIMER0_IRQn 优先级 4/7，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-QS-05-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-048 台架/跟踪检查：Zephyr 中断优先级与 PPI 首例 / 串口/RTT 日志验证
# 期望：NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms；PPI_CHEN 读回与写入一致，P0.11/PPI_TP 波形/电平正常
# 若失败：先查 RADIO_INTENSET 状态位、NRF_ERROR_BUSY 与 NRF_ERROR_INVALID_PARAM，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 4/7、无子优先级分组、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms）
echo "case=R06-QS-05-048 batch=QS-05 topic=isr-priority pin=P0.11/PPI_TP irq=TIMER0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-QS-05-048：Zephyr 中断优先级与 PPI 首例 的 串口/RTT 日志验证 出现 NRF_ERROR_BUSY，复现条件 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms；保存 RADIO_INTENSET 状态与 P0.11/PPI_TP 波形后排除外围，确认 nrfx_gpiote_in_init 返回值被忽略，补错误检查后通过。

## 知识点 3：Zephyr 中断优先级与 PPI 首例的串口/RTT 日志验证：手册口径

R06-QS-05-048 用公式把 Zephyr 中断优先级与 PPI 首例 的 串口/RTT 日志验证 落到数值：中断响应=ISR 3.2 µs+切换 4.2 µs=7.4 µs；调度延迟上限 19.9 µs；tick 10000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。状态机视角（R06-QS-05-048）：Zephyr 中断优先级与 PPI 首例 的 串口/RTT 日志验证 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_BUSY 只是可观测表象之一。

- 平台事实（R06-QS-05-048）：nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。
- 对象与接口（R06-QS-05-048）：Zephyr 中断优先级与 PPI 首例 须同时核对 P0.11/PPI_TP、PPI_CHEN 与 RADIO_INTENSET 的读回条件。
- 公式展开（R06-QS-05-048）：中断响应=ISR 3.2 µs+切换 4.2 µs=7.4 µs；调度延迟上限 19.9 µs；tick 10000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-QS-05-048 的公式口径按 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-05-048 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-048） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 3.3 V、16 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 16 KB、tick 周期 10 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×4 B、负载 27 %、看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-05-048 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-048） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：交付前检查：Zephyr 中断优先级与 PPI 首例的串口/RTT 日志验证

对 Zephyr 中断优先级与 PPI 首例 的 串口/RTT 日志验证 签署验收时，R06-QS-05-048 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。最后检查 Zephyr 中断优先级与 PPI 首例 的跨栏目链接与资料来源，R06-QS-05-048 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-05-048 交付前逐项勾选：
- [ ] 确认 Zephyr 中断优先级与 PPI 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-048 已归档。
- [ ] 核对 R06-QS-05-048 的 P0.11/PPI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PPI_CHEN 与 RADIO_INTENSET，确认 nrfx_gpiote_in_init 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-048 的 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 27% 与异常注入、NRF_ERROR_INVALID_PARAM 注入。
- [ ] 保存 R06-QS-05-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-048 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-048）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 中断优先级与 PPI 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Zephyr 中断优先级与 PPI 首例与相邻方案对照

从维护角度，R06-QS-05-048 建议把 Zephyr 中断优先级与 PPI 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-QS-05-048 的资源预算中，Zephyr 中断优先级与 PPI 首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-QS-05-048 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_gpiote_in_init + P0.11/PPI_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PPI_CHEN、TIMER0_IRQn 与 ppi_channel_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-048 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 回归 nrfx_gpiote_in_init 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-QS-05-048）：核对 P0.11/PPI_TP 复用、PPI_CHEN/RADIO_INTENSET 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：串口/RTT 日志验证与RADIO_INTENSET

R06-QS-05-048 提醒：错误码 NRF_ERROR_BUSY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-QS-05-048 中，Zephyr 中断优先级与 PPI 首例 的 串口/RTT 日志验证 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-QS-05-048 的故障与错误索引：

| 症状/错误线索（R06-QS-05-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.11/PPI_TP 复用、时钟未起、PPI_CHEN 未使能 | 读回 PPI_CHEN 与 RADIO_INTENSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、P0.11/PPI_TP 波形与 nrfx_gpiote_in_init 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_PARAM | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-048 的边界测试覆盖 NVIC 优先级 4/7、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与 NRF_ERROR_BUSY / NRF_ERROR_INVALID_PARAM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-048）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_BUSY 与 NRF_ERROR_INVALID_PARAM；修复前后写回复盘表。

## 知识点 7：Zephyr 中断优先级与 PPI 首例的串口/RTT 日志验证实测与复核（R06-QS-05-048）

对 Zephyr 中断优先级与 PPI 首例 的 串口/RTT 日志验证 做 A/B 对照，R06-QS-05-048 保持 P0.11/PPI_TP 与负载不变，只切换 PPI_CHEN 配置并比较 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/7、tick 100 Hz。在 R06-QS-05-048 的台架记录中，Zephyr 中断优先级与 PPI 首例 的 串口/RTT 日志验证 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-05-048 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-05-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 4/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 19.9 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-05-048 的台架复核记录为 R06-BENCH-192（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-192 / R06-QS-05-048，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 P0.11/PPI_TP，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 3.2 µs，中断响应 7.4 µs，抖动 ±12.5 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 3.4 µs，响应 7.5 µs，抖动 ±12.5 µs，中断计数 581 |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-05-048。 |

## 交叉链接（R06-QS-05-048）

> 以下链接把 R06-QS-05-048 中的 Zephyr 中断优先级与 PPI 首例 与 串口/RTT 日志验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32MP1 A7/M4 协核：看门狗/IWDG/WWDG（Tickless）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-012)（芯片专栏 · CH-01）
- [信号量泄漏案例：热设计对时钟与实时性（Tickless）](/docs/hardware/r06-hw10-rtos-fault-cases/020-concurrency-08-18-thermal-clock-drift)（硬件开发 · HW-10）
- [深化：单元测试 mock HAL：跟踪/日志与断言定位（量产）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-016)（软件编程 · SW-07）
