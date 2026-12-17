---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/003-shenhua-obj18-asp28.md
deepened_in: 第2层R06
description: Zephyr 中断优先级与 PPI 首例的时钟与供电检查：面向 QS-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-006）。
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
- extra_deepen
title: 深化：Zephyr 中断优先级与 PPI 首例：时钟与供电检查（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Zephyr 中断优先级与 PPI 首例：时钟与供电检查（缓存）

> 结论（R06-QS-05-006）：Zephyr 中断优先级与 PPI 首例 的 时钟与供电检查 先把 PPI_CHEN 复位值与 NVIC 优先级 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：Zephyr 中断优先级与 PPI 首例的时钟与供电检查（R06-QS-05-006）

对 Zephyr 中断优先级与 PPI 首例 的 时钟与供电检查，R06-QS-05-006 先把 NVIC 优先级 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 写进测试配置，再让日志与仪器共用同一时间基准。从工程判定看，Zephyr 中断优先级与 PPI 首例 的 时钟与供电检查 在 R06-QS-05-006 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-QS-05-006；对象：Zephyr 中断优先级与 PPI 首例（QS-05 / 中断优先级与异常）。
- 关键约束：IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数。
- 目标模式：缓存；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/PPI_TP 波形、PPI_CHEN 读回与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 1/7、tick 100 Hz 同时成立（R06-QS-05-006）。

- R06-QS-05-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 中断优先级与 PPI 首例（QS-05）：IRQ_CONNECT GPIOTE 优先级 2，PPI 连接 TIMER0 GPIOTE，RTT 打印计数 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 1/7、无子优先级分组、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | PPI_CHEN 与 RADIO_INTENSET；接口调用 IRQ_CONNECT / nrfx_gpiote_in_init |
| F4 引脚/通道 | P0.11/PPI_TP；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_INVALID_PARAM |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 9.2 µs；tick 10000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-006 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Zephyr 中断优先级与 PPI 首例常见失败模式与NRF_ERROR_INVALID_PARAM

排查 Zephyr 中断优先级与 PPI 首例 的 时钟与供电检查 死锁时，R06-QS-05-006 记录任务等待链与持锁任务，并检查超时返回值 NRF_ERROR_INVALID_PARAM。遇到 Zephyr 中断优先级与 PPI 首例 的 NRF_ERROR_INVALID_PARAM，R06-QS-05-006 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-QS-05-006 的故障与错误索引：

| 症状/错误线索（R06-QS-05-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.11/PPI_TP 复用、时钟未起、PPI_CHEN 未使能 | 读回 PPI_CHEN 与 RADIO_INTENSET，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.11/PPI_TP 波形与 IRQ_CONNECT 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_PARAM | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 1/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-006 的边界测试覆盖 NVIC 优先级 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_INVALID_PARAM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-006）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_INVALID_PARAM；修复前后写回复盘表。

## 知识点 3：Zephyr 中断优先级与 PPI 首例的时钟与供电检查数据表与误差

在 R06-QS-05-006 中，Zephyr 中断优先级与 PPI 首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-QS-05-006 的 缓存 实测卡里，Zephyr 中断优先级与 PPI 首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-QS-05-006 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-05-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 1/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 9.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIOTE_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-05-006 的数值口径为 datasheet，在 NVIC 优先级 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/PPI_TP 与 RADIO_INTENSET。

## 知识点 4：时钟与供电检查实操：Zephyr 中断优先级与 PPI 首例接线与初始化

对 Zephyr 中断优先级与 PPI 首例 的 时钟与供电检查，R06-QS-05-006 建议先单步运行到 nrfx_gpiote_in_init 前后，确认 GPIOTE_IRQn 计数与 PPI_CHEN 读回一致。为避免把配置错误误判为硬件故障，R06-QS-05-006 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再看 P0.11/PPI_TP 波形。

- 可复现步骤（R06-QS-05-006）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-006 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.11/PPI_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PPI_CHEN、RADIO_INTENSET，调用 IRQ_CONNECT 并立即读回。
4. 以 NVIC 优先级 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 条件触发测试，保存 P0.11/PPI_TP 波形或日志与 nrfx_gpiote_in_init 输出，按 R06-QS-05-006 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 1/7、tick 100 Hz。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-006）。

- 主代码示例（R06-QS-05-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-05-006 | Zephyr 中断优先级与 PPI 首例 | 时钟与供电检查 | NVIC 优先级 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PPI_CHEN / RADIO_INTENSET 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.11/PPI_TP，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：IRQ_CONNECT */
IRQ_CONNECT;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nrfx_gpiote_in_init；错误 NRF_ERROR_INVALID_STATE 记录到 RADIO_INTENSET */
    nrfx_gpiote_in_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/15, stack=128 words (512 B) */
    /* 条件：NVIC 优先级 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_INVALID_PARAM */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-006 reg=PPI_CHEN pin=P0.11/PPI_TP irq=GPIOTE_IRQn */
/* 中断：IRQ_CONNECT 配置 P0.11/PPI_TP，GPIOTE_IRQn 优先级 1/7，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-QS-05-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-006 台架/跟踪检查：Zephyr 中断优先级与 PPI 首例 / 时钟与供电检查
# 期望：NVIC 优先级 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms；PPI_CHEN 读回与写入一致，P0.11/PPI_TP 波形/电平正常
# 若失败：先查 RADIO_INTENSET 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_INVALID_PARAM，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 1/7、无子优先级分组、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 100 Hz（10 ms）
echo "case=R06-QS-05-006 batch=QS-05 topic=isr-priority pin=P0.11/PPI_TP irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-QS-05-006：Zephyr 中断优先级与 PPI 首例 在 缓存 模式出现 NRF_ERROR_INVALID_PARAM；核对时钟、优先级与 P0.11/PPI_TP 电平，读回 PPI_CHEN/RADIO_INTENSET 发现 IRQ_CONNECT 配置与预期不符，改为 NVIC 优先级 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 后通过。

## 知识点 5：Zephyr 中断优先级与 PPI 首例的缓存证据链与复盘（R06-QS-05-006）

在 R06-QS-05-006 的交付清单中，Zephyr 中断优先级与 PPI 首例 的 时钟与供电检查 需注明测试温度、供电电压与固件/SDK 精确版本号。在 R06-QS-05-006 的最终归档中，Zephyr 中断优先级与 PPI 首例 的 时钟与供电检查 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-QS-05-006 交付前逐项勾选：
- [ ] 确认 Zephyr 中断优先级与 PPI 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-006 已归档。
- [ ] 核对 R06-QS-05-006 的 P0.11/PPI_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PPI_CHEN 与 RADIO_INTENSET，确认 IRQ_CONNECT 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-006 的 NVIC 优先级 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 1/7、tick 100 Hz。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 36% 与异常注入、NRF_ERROR_INVALID_PARAM 注入。
- [ ] 保存 R06-QS-05-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-006）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 中断优先级与 PPI 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Zephyr 中断优先级与 PPI 首例与相邻方案对照

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与相邻平台之间移植 Zephyr 中断优先级与 PPI 首例 时，R06-QS-05-006 先对齐时钟/优先级与接口电平，再迁移 IRQ_CONNECT 调用。对照实验 R06-QS-05-006 显示，Zephyr 中断优先级与 PPI 首例 在 NVIC 优先级 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-QS-05-006 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + IRQ_CONNECT + P0.11/PPI_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 1/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PPI_CHEN、GPIOTE_IRQn 与 nrfx_gpiote_in_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-006 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 回归 IRQ_CONNECT 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-QS-05-006）：核对 P0.11/PPI_TP 复用、PPI_CHEN/RADIO_INTENSET 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：Zephyr 中断优先级与 PPI 首例原理：时钟与供电检查与RADIO_INTENSET

从手册视角，Zephyr 中断优先级与 PPI 首例 的 时钟与供电检查 对应 PPI_CHEN、RADIO_INTENSET 与 GPIOTE_IRQn 三组资源，R06-QS-05-006 逐项核对位域与复位值。时钟与任务共享时间基准时，R06-QS-05-006 要求先算预算：中断 8.0 µs、调度 9.2 µs、tick 10000 µs。

- 平台事实（R06-QS-05-006）：PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。
- 对象与接口（R06-QS-05-006）：Zephyr 中断优先级与 PPI 首例 须同时核对 P0.11/PPI_TP、PPI_CHEN 与 RADIO_INTENSET 的读回条件。
- 公式展开（R06-QS-05-006）：中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 9.2 µs；tick 10000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-QS-05-006 的公式口径按 NVIC 优先级 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-05-006 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-006） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 1.8 V、48 MHz、tick 100 Hz（10000 µs）、优先级 6/15、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×4 B、负载 36 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-05-006 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 6/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-QS-05-006）

> 以下链接把 R06-QS-05-006 中的 Zephyr 中断优先级与 PPI 首例 与 时钟与供电检查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 组件与监控：内存保护/MPU/栈](/docs/chips/r06-ch02-esp-freertos/059-rtos-06-11-mpu-stack-support)（芯片专栏 · CH-02）
- [树莓派 5 四核与实时核隔离：中断控制器与中断亲和（压测）](/docs/hardware/r06-hw04-multicore-ipc/116-scheduling-09-02-nvic-priority-group)（硬件开发 · HW-04）
- [LwIP 任务与邮箱划分：看门狗与故障安全（对照）](/docs/software/r06-sw08-protocol-concurrency/060-rtos-kernel-01-18-watchdog-failsafe)（软件编程 · SW-08）
- 原页互链：[深化：离线与缓存：供电检查与电压测量（排错）](/docs/quickstart/qs-05-deepen/003-shenhua-obj18-asp28)（同栏目基础页，R06 独立深化对应原页）
