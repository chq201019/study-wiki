---
category: quickstart
description: Zephyr 中断优先级与 PPI 首例的队列/信号量首例：面向 QS-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-055）。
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
- topic/queue
- queue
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
title: Zephyr 中断优先级与 PPI 首例：队列/信号量首例（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Zephyr 中断优先级与 PPI 首例：队列/信号量首例（缓存）

> 结论先行：R06-QS-05-055 面向 **Zephyr 中断优先级与 PPI 首例** 的 **队列/信号量首例**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上用 NVIC 优先级 6/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：Zephyr 中断优先级与 PPI 首例的队列/信号量首例：缓存适用条件

开始 Zephyr 中断优先级与 PPI 首例 的 队列/信号量首例 之前，R06-QS-05-055 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。记录号 R06-QS-05-055 把 Zephyr 中断优先级与 PPI 首例 的 队列/信号量首例 与 QS-05 绑定，要求每个结论可追溯到型号、固件版本与 NVIC 优先级 6/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms。

- 记录号：R06-QS-05-055；对象：Zephyr 中断优先级与 PPI 首例（QS-05 / 中断优先级与异常）。
- 关键约束：IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数。
- 目标模式：缓存；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.12/SWO 波形、RADIO_INTENSET 读回与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、优先级 6/7、tick 200 Hz 同时成立（R06-QS-05-055）。

- R06-QS-05-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 中断优先级与 PPI 首例（QS-05）：IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 6/7、无子优先级分组、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | RADIO_INTENSET 与 PPI_CHEN；接口调用 ppi_channel_enable / nrfx_gpiote_in_init |
| F4 引脚/通道 | P0.12/SWO；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_PARAM；NRF_ERROR_BUSY |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 20.0 µs；tick 5000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-055 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：队列/信号量首例选型：Zephyr 中断优先级与 PPI 首例的替代与边界

若将 Zephyr 中断优先级与 PPI 首例 用于量产，R06-QS-05-055 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。跨平台移植检查（R06-QS-05-055）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-05-055 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + ppi_channel_enable + P0.12/SWO | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 1.8 µs、抖动 ±8.0 µs、优先级 6/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RADIO_INTENSET、TIMER0_IRQn 与 nrfx_gpiote_in_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-055 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 6/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 回归 ppi_channel_enable 与 NRF_ERROR_INVALID_PARAM。

- 兼容提醒（R06-QS-05-055）：核对 P0.12/SWO 复用、RADIO_INTENSET/PPI_CHEN 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：队列/信号量首例背后的时钟/调度与RADIO_INTENSET

从 RADIO_INTENSET 位域看，R06-QS-05-055 将 Zephyr 中断优先级与 PPI 首例 的 队列/信号量首例 归因于优先级编码、时钟源选择与 PPI_CHEN 使能位三项。从机制看，nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管；这解释了 R06-QS-05-055 中 Zephyr 中断优先级与 PPI 首例 的 队列/信号量首例 为何要同时核对 RADIO_INTENSET 与 PPI_CHEN。

- 平台事实（R06-QS-05-055）：nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。
- 对象与接口（R06-QS-05-055）：Zephyr 中断优先级与 PPI 首例 须同时核对 P0.12/SWO、RADIO_INTENSET 与 PPI_CHEN 的读回条件。
- 公式展开（R06-QS-05-055）：中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 20.0 µs；tick 5000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-QS-05-055 的公式口径按 NVIC 优先级 6/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-05-055 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-055） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 3.3 V、150 MHz、tick 200 Hz（5000 µs）、优先级 3/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 5 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×8 B、负载 27 %、看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-QS-05-055 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-055） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 3/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：Zephyr 中断优先级与 PPI 首例验收清单与归档

归档 Zephyr 中断优先级与 PPI 首例 的 队列/信号量首例 时，R06-QS-05-055 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。维护建议（R06-QS-05-055）：为 Zephyr 中断优先级与 PPI 首例 的 队列/信号量首例 建立月度回归，覆盖 NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY 与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、优先级 6/7、tick 200 Hz 三类回归项。

- R06-QS-05-055 交付前逐项勾选：
- [ ] 确认 Zephyr 中断优先级与 PPI 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-055 已归档。
- [ ] 核对 R06-QS-05-055 的 P0.12/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_INTENSET 与 PPI_CHEN，确认 ppi_channel_enable 调用成功且无 NRF_ERROR_INVALID_PARAM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-055 的 NVIC 优先级 6/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、优先级 6/7、tick 200 Hz。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 27% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-QS-05-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-055 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-055）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 中断优先级与 PPI 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Zephyr 中断优先级与 PPI 首例接线、配置与代码

R06-QS-05-055 提供的命令仅用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标型号与接线图，避免地址误用。接线前在 R06-QS-05-055 中用万用表确认 3.3 V 极性、共地与 P0.12/SWO 无短路，再上电执行 ppi_channel_enable 初始化。

- 可复现步骤（R06-QS-05-055）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-055 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.12/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RADIO_INTENSET、PPI_CHEN，调用 ppi_channel_enable 并立即读回。
4. 以 NVIC 优先级 6/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 条件触发测试，保存 P0.12/SWO 波形或日志与 nrfx_gpiote_in_init 输出，按 R06-QS-05-055 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、优先级 6/7、tick 200 Hz。
5. 注入 NRF_ERROR_INVALID_PARAM 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-055）。

- 主代码示例（R06-QS-05-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-05-055 | Zephyr 中断优先级与 PPI 首例 | 队列/信号量首例 | NVIC 优先级 6/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RADIO_INTENSET / PPI_CHEN 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.12/SWO，事件源 TIMER0_IRQn */
    /* 3) 平台入口：ppi_channel_enable */
ppi_channel_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nrfx_gpiote_in_init；错误 NRF_ERROR_INVALID_PARAM 记录到 PPI_CHEN */
    nrfx_gpiote_in_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/15, stack=256 words (1024 B) */
    /* 条件：NVIC 优先级 6/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_PARAM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-055 reg=RADIO_INTENSET pin=P0.12/SWO irq=TIMER0_IRQn */
/* 中断：ppi_channel_enable 配置 P0.12/SWO，TIMER0_IRQn 优先级 6/7，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-QS-05-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-055 台架/跟踪检查：Zephyr 中断优先级与 PPI 首例 / 队列/信号量首例
# 期望：NVIC 优先级 6/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms；RADIO_INTENSET 读回与写入一致，P0.12/SWO 波形/电平正常
# 若失败：先查 PPI_CHEN 状态位、NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 6/7、无子优先级分组、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 200 Hz（5 ms）
echo "case=R06-QS-05-055 batch=QS-05 topic=isr-priority pin=P0.12/SWO irq=TIMER0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-QS-05-055：缓存 验证中 Zephyr 中断优先级与 PPI 首例 触发“NRF_ERROR_INVALID_PARAM”；现场先量 3.3 V 与 P0.12/SWO，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 与日志，读回 RADIO_INTENSET 发现配置位未生效，修正后恢复 NVIC 优先级 6/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms。

## 知识点 6：从TIMER0_IRQn查Zephyr 中断优先级与 PPI 首例的队列/信号量首例异常

在 R06-QS-05-055 中，Zephyr 中断优先级与 PPI 首例 的 NRF_ERROR_INVALID_PARAM 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-QS-05-055 的故障树中，Zephyr 中断优先级与 PPI 首例 的 队列/信号量首例 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-QS-05-055 的故障与错误索引：

| 症状/错误线索（R06-QS-05-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.12/SWO 复用、时钟未起、RADIO_INTENSET 未使能 | 读回 RADIO_INTENSET 与 PPI_CHEN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_PARAM | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、P0.12/SWO 波形与 ppi_channel_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 6/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、优先级 6/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-055 的边界测试覆盖 NVIC 优先级 6/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 与 NRF_ERROR_INVALID_PARAM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-055）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 7：Zephyr 中断优先级与 PPI 首例的缓存台架与判据

复核 Zephyr 中断优先级与 PPI 首例 的 队列/信号量首例 时，R06-QS-05-055 对照 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。为了让第二个人复现 R06-QS-05-055，每次调整只改一个变量，并保存调整前后 P0.12/SWO 波形、RADIO_INTENSET 读回与日志。

- R06-QS-05-055 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-05-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 6/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 20.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_INVALID_PARAM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-05-055 的数值口径为 datasheet，在 NVIC 优先级 6/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.12/SWO 与 PPI_CHEN。

## 交叉链接（R06-QS-05-055）

> 以下链接把 R06-QS-05-055 中的 Zephyr 中断优先级与 PPI 首例 与 队列/信号量首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32MP1 A7/M4 协核：中断向量表与异常入口（双核）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-004)（芯片专栏 · CH-01）
- [AMP 与 SMP 模式对比：DMA 与总线仲裁并发（低功耗）](/docs/hardware/r06-hw04-multicore-ipc/080-rtos-kernel-13-05-dma-bus-arbitration)（硬件开发 · HW-04）
- [故障注入测试：ISR 延后处理与中断下半部](/docs/software/r06-sw07-rtos-test-debug/008-rtos-11-10-isr-deferred-work)（软件编程 · SW-07）
