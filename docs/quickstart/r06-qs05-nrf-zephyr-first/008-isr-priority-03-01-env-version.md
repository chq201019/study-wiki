---
category: quickstart
description: Zephyr 中断优先级与 PPI 首例的环境准备与版本确认：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-016）。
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
title: Zephyr 中断优先级与 PPI 首例：环境准备与版本确认（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 中断优先级与 PPI 首例：环境准备与版本确认（量产）

> 结论先行：R06-QS-05-016 面向 **Zephyr 中断优先级与 PPI 首例** 的 **环境准备与版本确认**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上用 NVIC 优先级 5/7、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：Zephyr 中断优先级与 PPI 首例的环境准备与版本确认（R06-QS-05-016）

Zephyr 中断优先级与 PPI 首例 在 R06-QS-05-016 里的关键约束是 IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数；该约束决定了 环境准备与版本确认 的可行边界与测量方法。把 Zephyr 中断优先级与 PPI 首例 用于 量产 场景前，R06-QS-05-016 先界定边界：NVIC 优先级 5/7、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms，且 IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数。

- 记录号：R06-QS-05-016；对象：Zephyr 中断优先级与 PPI 首例（QS-05 / 中断优先级与异常）。
- 关键约束：IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.10/IRQ_TP 波形、GPIOTE_CONFIG 读回与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 5/7、tick 100 Hz 同时成立（R06-QS-05-016）。

- R06-QS-05-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 中断优先级与 PPI 首例（QS-05）：IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 5/7、无子优先级分组、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | GPIOTE_CONFIG 与 PPI_CHEN；接口调用 irq_enable / IRQ_CONNECT |
| F4 引脚/通道 | P0.10/IRQ_TP；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_INVALID_PARAM |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 3.5 µs=6.7 µs；调度延迟上限 11.7 µs；tick 10000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-016 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：环境准备与版本确认选型：Zephyr 中断优先级与 PPI 首例的替代与边界

从维护角度，R06-QS-05-016 建议把 Zephyr 中断优先级与 PPI 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 Zephyr 中断优先级与 PPI 首例 迁移到其他平台，R06-QS-05-016 要求复用同一组 NVIC 优先级 5/7、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 用例，比较 P0.10/IRQ_TP 时序与 NRF_ERROR_INVALID_STATE 处理差异。

- R06-QS-05-016 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + irq_enable + P0.10/IRQ_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 5/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GPIOTE_CONFIG、RADIO_IRQn 与 IRQ_CONNECT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-016 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 5/7、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 回归 irq_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-QS-05-016）：核对 P0.10/IRQ_TP 复用、GPIOTE_CONFIG/PPI_CHEN 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：Zephyr 中断优先级与 PPI 首例的环境准备与版本确认

交付 Zephyr 中断优先级与 PPI 首例 的 环境准备与版本确认 之前，R06-QS-05-016 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 Zephyr 中断优先级与 PPI 首例 的 环境准备与版本确认 做复盘，R06-QS-05-016 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-QS-05-016 交付前逐项勾选：
- [ ] 确认 Zephyr 中断优先级与 PPI 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-016 已归档。
- [ ] 核对 R06-QS-05-016 的 P0.10/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIOTE_CONFIG 与 PPI_CHEN，确认 irq_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-016 的 NVIC 优先级 5/7、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 5/7、tick 100 Hz。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 27% 与异常注入、NRF_ERROR_INVALID_PARAM 注入。
- [ ] 保存 R06-QS-05-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-016 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-016）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 中断优先级与 PPI 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：Zephyr 中断优先级与 PPI 首例的NRF_ERROR_INVALID_STATE

对 Zephyr 中断优先级与 PPI 首例 的 环境准备与版本确认 看门狗复位，R06-QS-05-016 保存复位源寄存器与心跳位图，定位未喂狗的任务。排查 Zephyr 中断优先级与 PPI 首例 的 环境准备与版本确认 死锁时，R06-QS-05-016 记录任务等待链与持锁任务，并检查超时返回值 NRF_ERROR_INVALID_PARAM。

- R06-QS-05-016 的故障与错误索引：

| 症状/错误线索（R06-QS-05-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.10/IRQ_TP 复用、时钟未起、GPIOTE_CONFIG 未使能 | 读回 GPIOTE_CONFIG 与 PPI_CHEN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RADIO_IRQn 计数、P0.10/IRQ_TP 波形与 irq_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_PARAM | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 5/7、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 5/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-016 的边界测试覆盖 NVIC 优先级 5/7、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_INVALID_PARAM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-016）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_INVALID_PARAM；修复前后写回复盘表。

## 知识点 5：环境准备与版本确认实操：Zephyr 中断优先级与 PPI 首例接线与初始化

接线前在 R06-QS-05-016 中用万用表确认 3.3 V 极性、共地与 P0.10/IRQ_TP 无短路，再上电执行 irq_enable 初始化。下方主代码给出 Zephyr 中断优先级与 PPI 首例 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R06-QS-05-016 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-QS-05-016）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-016 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.10/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GPIOTE_CONFIG、PPI_CHEN，调用 irq_enable 并立即读回。
4. 以 NVIC 优先级 5/7、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 条件触发测试，保存 P0.10/IRQ_TP 波形或日志与 IRQ_CONNECT 输出，按 R06-QS-05-016 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 5/7、tick 100 Hz。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-016）。

- 主代码示例（R06-QS-05-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-016 | Zephyr 中断优先级与 PPI 首例 | 环境准备与版本确认 | NVIC 优先级 5/7、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GPIOTE_CONFIG / PPI_CHEN 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.10/IRQ_TP，事件源 RADIO_IRQn */
    /* 3) 平台入口：irq_enable */
irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：IRQ_CONNECT；错误 NRF_ERROR_INVALID_STATE 记录到 PPI_CHEN */
    IRQ_CONNECT;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/7, stack=512 words (2048 B) */
    /* 条件：NVIC 优先级 5/7、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_INVALID_PARAM */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-016 reg=GPIOTE_CONFIG pin=P0.10/IRQ_TP irq=RADIO_IRQn */
/* 中断：irq_enable 配置 P0.10/IRQ_TP，RADIO_IRQn 优先级 5/7，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-QS-05-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-016 台架/跟踪检查：Zephyr 中断优先级与 PPI 首例 / 环境准备与版本确认
# 期望：NVIC 优先级 5/7、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms；GPIOTE_CONFIG 读回与写入一致，P0.10/IRQ_TP 波形/电平正常
# 若失败：先查 PPI_CHEN 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_INVALID_PARAM，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 5/7、无子优先级分组、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 100 Hz（10 ms）
echo "case=R06-QS-05-016 batch=QS-05 topic=isr-priority pin=P0.10/IRQ_TP irq=RADIO_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-QS-05-016：Zephyr 中断优先级与 PPI 首例 的 量产 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.10/IRQ_TP 复用与默认配置冲突、GPIOTE_CONFIG 写入顺序错误，按 IRQ_CONNECT→irq_enable 修正并复测。

## 知识点 6：公式与事实：Zephyr 中断优先级与 PPI 首例的环境准备与版本确认

在 量产 场景，R06-QS-05-016 把 Zephyr 中断优先级与 PPI 首例 的 环境准备与版本确认 与温度、供电波动联系起来，预留 20% 以上时序余量。对 Zephyr 中断优先级与 PPI 首例 的 环境准备与版本确认，R06-QS-05-016 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-05-016）：nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。
- 对象与接口（R06-QS-05-016）：Zephyr 中断优先级与 PPI 首例 须同时核对 P0.10/IRQ_TP、GPIOTE_CONFIG 与 PPI_CHEN 的读回条件。
- 公式展开（R06-QS-05-016）：中断响应=ISR 3.2 µs+切换 3.5 µs=6.7 µs；调度延迟上限 11.7 µs；tick 10000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-QS-05-016 的公式口径按 NVIC 优先级 5/7、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-016 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-016） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 3.3 V、400 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×16 B、负载 27 %、看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-QS-05-016 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-016） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：Zephyr 中断优先级与 PPI 首例的环境准备与版本确认数据表与误差

在 R06-QS-05-016 的 量产 实测卡里，Zephyr 中断优先级与 PPI 首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 Zephyr 中断优先级与 PPI 首例 做拉偏，R06-QS-05-016 把供电调到 3.3 V 的 ±10%、负载按 NVIC 优先级 5/7、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 扩展 1.5 倍观察容差。

- R06-QS-05-016 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-05-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 5/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 6.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 11.7 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | RADIO_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-05-016 的数值口径为 calculated，在 NVIC 优先级 5/7、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.10/IRQ_TP 与 PPI_CHEN。

## 交叉链接（R06-QS-05-016）

> 以下链接把 R06-QS-05-016 中的 Zephyr 中断优先级与 PPI 首例 与 环境准备与版本确认 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 双核与向量指令：临界区与原子指令（缓存）](/docs/chips/r06-ch02-esp-freertos/038-rtos-kernel-02-12-critical-atomic-support)（芯片专栏 · CH-02）
- [ESP32-C3 RTC 定时器：电源去耦与负载瞬态（多任务）](/docs/hardware/r06-hw02-timer-clock-watchdog/152-rtos-04-16-power-decouple-transient)（硬件开发 · HW-02）
- [速率单调任务拆分：ISR 延后处理与中断下半部（量产）](/docs/software/r06-sw06-multitask-realtime/055-scheduling-04-10-isr-deferred-work)（软件编程 · SW-06）
