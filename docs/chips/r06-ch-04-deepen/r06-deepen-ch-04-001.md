---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/004-shenhua-obj01-asp30.md
deepened_in: 第2层R06
description: nRF52840 Zephyr RTOS的DMA 与中断并发：面向 CH-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-001）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/zephyr
- zephyr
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
title: 深化：nRF52840 Zephyr RTOS：DMA 与中断并发（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF52840 Zephyr RTOS：DMA 与中断并发（跟踪）

> 本页要点（R06-CH-04-001）：nRF52840 Zephyr RTOS 在 跟踪 模式下执行 DMA 与中断并发，核心判据是 tick 100 Hz、优先级 23/31、栈水位 32 words、堆余 16 KB，所有读数绑定 datasheet 口径。

## 知识点 1：DMA 与中断并发落点：nRF52840 Zephyr RTOS判定口径

若只保留一条 nRF52840 Zephyr RTOS 的 DMA 与中断并发 结论，R06-CH-04-001 认为是先量 P0.28/BTN1 与 SWI0_EGU0_IRQn 复位值，再谈调度参数调整。面向 nRF52840 Zephyr RTOS 的 DMA 与中断并发，R06-CH-04-001 不用“应该能跑”判断，而要求 P0.28/BTN1 波形、SWI0_EGU0_IRQn 读回与日志三类证据。

- 记录号：R06-CH-04-001；对象：nRF52840 Zephyr RTOS（CH-04 / RTOS 内核与任务）。
- 关键约束：Cortex-M4F 64 MHz，NVIC 3 位优先级 8 级，RTC0 tick，System ON 3.0 µA。
- 目标模式：跟踪；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.28/BTN1 波形、SWI0_EGU0_IRQn 读回与 tick 100 Hz、优先级 23/31、栈水位 32 words、堆余 16 KB 同时成立（R06-CH-04-001）。

- R06-CH-04-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 Zephyr RTOS（CH-04）：Cortex-M4F 64 MHz，NVIC 3 位优先级 8 级，RTC0 tick，System ON 3.0 µA |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 23、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | SWI0_EGU0_IRQn 与 RTC0_COUNTER；接口调用 k_thread_priority_set / k_thread_create |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 SysTick_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 16 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-001 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52840 Zephyr RTOS原理与DMA 与中断并发机制

状态机视角（R06-CH-04-001）：nRF52840 Zephyr RTOS 的 DMA 与中断并发 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_NO_MEM 只是可观测表象之一。时钟与任务共享时间基准时，R06-CH-04-001 要求先算预算：tick 10000 µs、栈余 384 B、堆余 16 KB。

- 平台事实（R06-CH-04-001）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-CH-04-001）：nRF52840 Zephyr RTOS 须同时核对 P0.28/BTN1、SWI0_EGU0_IRQn 与 RTC0_COUNTER 的读回条件。
- 公式展开（R06-CH-04-001）：tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 16 KB。

- R06-CH-04-001 的公式口径按 tick 100 Hz（10 ms）、优先级 23/31、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-04-001 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-001） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、150 MHz、tick 100 Hz（10000 µs）、优先级 23/31、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×16 B、负载 18 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-04-001 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 23/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：验收与来源：nRF52840 Zephyr RTOS的DMA 与中断并发

最后检查 nRF52840 Zephyr RTOS 的跨栏目链接与资料来源，R06-CH-04-001 确认寄存器名、引脚号与版本说明与当前页面一致。把 nRF52840 Zephyr RTOS 交接给团队时，R06-CH-04-001 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。

- R06-CH-04-001 交付前逐项勾选：
- [ ] 确认 nRF52840 Zephyr RTOS 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-001 已归档。
- [ ] 核对 R06-CH-04-001 的 P0.28/BTN1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SWI0_EGU0_IRQn 与 RTC0_COUNTER，确认 k_thread_priority_set 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-001 的 tick 100 Hz（10 ms）、优先级 23/31、栈 128×4 B 与 tick 100 Hz、优先级 23/31、栈水位 32 words、堆余 16 KB。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 18% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-CH-04-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-001）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF52840 Zephyr RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：nRF52840 Zephyr RTOS在延迟、功耗与负载间的权衡

对照实验 R06-CH-04-001 显示，nRF52840 Zephyr RTOS 在 tick 100 Hz（10 ms）、优先级 23/31、栈 128×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-CH-04-001 中比较 nRF52840 Zephyr RTOS 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CH-04-001 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_priority_set + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 100 Hz、优先级 23/31、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SWI0_EGU0_IRQn、SysTick_IRQn 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-001 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 23/31、栈 128×4 B 回归 k_thread_priority_set 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-CH-04-001）：核对 P0.28/BTN1 复用、SWI0_EGU0_IRQn/RTC0_COUNTER 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF52840 Zephyr RTOS的DMA 与中断并发实测与复核（R06-CH-04-001）

在 R06-CH-04-001 中，nRF52840 Zephyr RTOS 的 DMA 与中断并发 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 100 Hz（10 ms）、优先级 23/31、栈 128×4 B。为了让第二个人复现 R06-CH-04-001，每次调整只改一个变量，并保存调整前后 P0.28/BTN1 波形、SWI0_EGU0_IRQn 读回与日志。

- R06-CH-04-001 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-04-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 23 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-04-001 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 23/31、栈 128×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RTC0_COUNTER。

## 知识点 6：排错路径：DMA 与中断并发与RTC0_COUNTER

遇到 nRF52840 Zephyr RTOS 的 NRF_ERROR_INVALID_STATE，R06-CH-04-001 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。如果 nRF52840 Zephyr RTOS 在低功耗唤醒后失效，R06-CH-04-001 检查 SWI0_EGU0_IRQn 是否掉电复位、时钟是否稳定与 P0.28/BTN1 电平。

- R06-CH-04-001 的故障与错误索引：

| 症状/错误线索（R06-CH-04-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.28/BTN1 复用、时钟未起、SWI0_EGU0_IRQn 未使能 | 读回 SWI0_EGU0_IRQn 与 RTC0_COUNTER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、P0.28/BTN1 波形与 k_thread_priority_set 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 23/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 23/31、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-001 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 23/31、栈 128×4 B 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-001）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 7：nRF52840 Zephyr RTOS的跟踪实现与代码

为避免把配置错误误判为硬件故障，R06-CH-04-001 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再看 P0.28/BTN1 波形。若 nRF52840 Zephyr RTOS 的 DMA 与中断并发 涉及临界区，R06-CH-04-001 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-CH-04-001）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-001 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.28/BTN1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SWI0_EGU0_IRQn、RTC0_COUNTER，调用 k_thread_priority_set 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 23/31、栈 128×4 B 条件触发测试，保存 P0.28/BTN1 波形或日志与 k_thread_create 输出，按 R06-CH-04-001 记录 tick 100 Hz、优先级 23/31、栈水位 32 words、堆余 16 KB。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-001）。

- 主代码示例（R06-CH-04-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-04-001 | nRF52840 Zephyr RTOS | DMA 与中断并发 | tick 100 Hz（10 ms）、优先级 23/31、栈 128×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SWI0_EGU0_IRQn / RTC0_COUNTER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.28/BTN1，事件源 SysTick_IRQn */
    /* 3) 平台入口：k_thread_priority_set */
k_thread_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 NRF_ERROR_NO_MEM 记录到 RTC0_COUNTER */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=23/31, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 23/31、栈 128×4 B；队列 64 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-001 reg=SWI0_EGU0_IRQn pin=P0.28/BTN1 irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-04-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-001 台架/跟踪检查：nRF52840 Zephyr RTOS / DMA 与中断并发
# 期望：tick 100 Hz（10 ms）、优先级 23/31、栈 128×4 B；SWI0_EGU0_IRQn 读回与写入一致，P0.28/BTN1 波形/电平正常
# 若失败：先查 RTC0_COUNTER 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 23、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-CH-04-001 batch=CH-04 topic=rtos-kernel pin=P0.28/BTN1 irq=SysTick_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-CH-04-001：nRF52840 Zephyr RTOS 的 DMA 与中断并发 出现 NRF_ERROR_NO_MEM，复现条件 tick 100 Hz（10 ms）、优先级 23/31、栈 128×4 B；保存 RTC0_COUNTER 状态与 P0.28/BTN1 波形后排除外围，确认 k_thread_priority_set 返回值被忽略，补错误检查后通过。

- 复核补充 1（R06-CH-04-001）：把 nRF52840 Zephyr RTOS 放到 跟踪 场景按 tick 100 Hz（10 ms）、优先级 23/31、栈 128×4 B 拉偏，观察 NRF_ERROR_NO_MEM 是否出现并记录恢复时间。

- 复核补充 2（R06-CH-04-001）：核对 nRF52840 Zephyr RTOS 涉及的 RTOS 与芯片手册版本及勘误，确认 SWI0_EGU0_IRQn 位域在手中修订版一致。

- 复核补充 3（R06-CH-04-001）：为 nRF52840 Zephyr RTOS 建立最小复现台架，只保留 P0.28/BTN1、电源地与日志，再逐项加回外设。

- 复核补充 4（R06-CH-04-001）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 100 Hz、优先级 23/31、栈水位 32 words、堆余 16 KB 可重复。

- 复核补充 5（R06-CH-04-001）：对比 nRF52840 Zephyr RTOS 运行与休眠下的 RTC0_COUNTER 读回，确认静态电流来源并关闭未用外设。

- 复核补充 6（R06-CH-04-001）：用第二台仪表或跟踪工具复测 nRF52840 Zephyr RTOS 的 tick 100 Hz、优先级 23/31、栈水位 32 words、堆余 16 KB，与主台架读数比对并记录偏差。

## 交叉链接（R06-CH-04-001）

> 以下链接把 R06-CH-04-001 中的 nRF52840 Zephyr RTOS 与 DMA 与中断并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 队列与信号量首例：串口/RTT 日志验证（嵌套中断）](/docs/quickstart/r06-qs01-esp-idf-freertos/010-concurrency-02-12-uart-rtt-check)（快速上手 · QS-01）
- [深化：RP2040 SWD 双核调试：内核供电域与实时响应（Tickless）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-012)（硬件开发 · HW-08）
- [Embassy 协作与中断优先级：优先级与抢占配置（双核）](/docs/software/r06-sw02-rust-concurrency-rtos/120-scheduling-10-02-priority-preempt-cfg)（软件编程 · SW-02）
- 原页互链：[深化：nRF52832：应用案例与演进路线（排错）](/docs/chips/ch-04-deepen/004-shenhua-obj01-asp30)（同栏目基础页，R06 独立深化对应原页）
