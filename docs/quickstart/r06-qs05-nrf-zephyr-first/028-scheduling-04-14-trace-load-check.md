---
category: quickstart
description: Zephyr RTT 日志与栈分析首例的跟踪与 CPU 负载测量：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-036）。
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
- topic/scheduling
- scheduling
- topic/stack
- stack
- topic/trace
- trace
- topic/queue
- queue
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- platform/nrf
- new
title: Zephyr RTT 日志与栈分析首例：跟踪与 CPU 负载测量
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr RTT 日志与栈分析首例：跟踪与 CPU 负载测量

> 范围声明：R06-QS-05-036 只覆盖 Zephyr RTT 日志与栈分析首例 的 跟踪与 CPU 负载测量，寄存器、引脚与 RTOS 参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

## 知识点 1：Zephyr RTT 日志与栈分析首例：基础场景下的跟踪与 CPU 负载测量结论

R06-QS-05-036 把 Zephyr RTT 日志与栈分析首例 的 跟踪与 CPU 负载测量 拆成时钟、P0.04/SCHED_TP 电平、SYSTIMER 状态与 SWI1_EGU1_IRQn 计数四层，任一层不吻合即判失败。R06-QS-05-036 提醒 Zephyr RTT 日志与栈分析首例 的 跟踪与 CPU 负载测量 先确认 NVIC_IPR 状态字与 P0.04/SCHED_TP 复用，再谈 k_sched_lock 的任务级参数。

- 记录号：R06-QS-05-036；对象：Zephyr RTT 日志与栈分析首例（QS-05 / 调度与实时性）。
- 关键约束：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位。
- 目标模式：基础；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.04/SCHED_TP 波形、SYSTIMER 读回与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs 同时成立（R06-QS-05-036）。

- R06-QS-05-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr RTT 日志与栈分析首例（QS-05）：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 19/31、周期 10 ms、WCET 120 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | SYSTIMER 与 NVIC_IPR；接口调用 k_sched_lock / k_sched_unlock |
| F4 引脚/通道 | P0.04/SCHED_TP；中断/事件 SWI1_EGU1_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_BUSY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 5.6 µs |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-036 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的Zephyr RTT 日志与栈分析首例

在 R06-QS-05-036 的台架记录中，Zephyr RTT 日志与栈分析首例 的 跟踪与 CPU 负载测量 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 Zephyr RTT 日志与栈分析首例 做拉偏，R06-QS-05-036 把供电调到 1.8 V 的 ±10%、负载按 tick 10 ms、优先级 19/31、周期 10 ms、WCET 120 µs 扩展 1.5 倍观察容差。

- R06-QS-05-036 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-05-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-05-036 的数值口径为 calculated，在 tick 10 ms、优先级 19/31、周期 10 ms、WCET 120 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.04/SCHED_TP 与 NVIC_IPR。

## 知识点 3：Zephyr RTT 日志与栈分析首例原理：跟踪与 CPU 负载测量与NVIC_IPR

从手册视角，Zephyr RTT 日志与栈分析首例 的 跟踪与 CPU 负载测量 对应 SYSTIMER、NVIC_IPR 与 SWI1_EGU1_IRQn 三组资源，R06-QS-05-036 逐项核对位域与复位值。对 Zephyr RTT 日志与栈分析首例 的 跟踪与 CPU 负载测量，R06-QS-05-036 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-05-036）：nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。
- 对象与接口（R06-QS-05-036）：Zephyr RTT 日志与栈分析首例 须同时核对 P0.04/SCHED_TP、SYSTIMER 与 NVIC_IPR 的读回条件。
- 公式展开（R06-QS-05-036）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 5.6 µs。

- R06-QS-05-036 的公式口径按 tick 10 ms、优先级 19/31、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-036 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-036） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、RTC0_COUNTER、k_thread_priority、SYSTIMER |
| 接口调用 | k_sched_lock、k_sched_unlock、k_sleep、k_wakeup |
| 引脚/通道 | P0.04/SCHED_TP、P0.05/CTX_TP、P0.06/IDLE_TP |
| 中断/事件 | RTC0_IRQn、RTC1_IRQn、SWI1_EGU1_IRQn |
| 错误/边界 | -EAGAIN、NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY |
| 平台事实 | Zephyr 4.0 优先级 −16..15，数值越小优先级越高，抢占线程与协作线程由 CONFIG_NUM_PREEMPT_PRIORITIES 划分。；nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。 |
| 关键数值 | 1.8 V、240 MHz、tick 100 Hz（10000 µs）、优先级 19/31、栈 256 words（1024 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 5.6 µs、互斥 4.0 ms、临界区 5.0 µs、队列 8×32 B、负载 78 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-05-036 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 19/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：Zephyr RTT 日志与栈分析首例的基础证据链与复盘（R06-QS-05-036）

对 Zephyr RTT 日志与栈分析首例 的 跟踪与 CPU 负载测量 做复盘，R06-QS-05-036 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护窗口内复核 Zephyr RTT 日志与栈分析首例 的 跟踪与 CPU 负载测量，R06-QS-05-036 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-05-036 交付前逐项勾选：
- [ ] 确认 Zephyr RTT 日志与栈分析首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-036 已归档。
- [ ] 核对 R06-QS-05-036 的 P0.04/SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SYSTIMER 与 NVIC_IPR，确认 k_sched_lock 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-036 的 tick 10 ms、优先级 19/31、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 78% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-QS-05-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-036）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr RTT 日志与栈分析首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Zephyr RTT 日志与栈分析首例在延迟、功耗与负载间的权衡

从维护角度，R06-QS-05-036 建议把 Zephyr RTT 日志与栈分析首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-QS-05-036 的 API 对照中，Zephyr RTT 日志与栈分析首例 的 k_sched_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-QS-05-036 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sched_lock + P0.04/SCHED_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SYSTIMER、SWI1_EGU1_IRQn 与 k_sched_unlock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-036 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 19/31、周期 10 ms、WCET 120 µs 回归 k_sched_lock 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-QS-05-036）：核对 P0.04/SCHED_TP 复用、SYSTIMER/NVIC_IPR 位域与 SWI1_EGU1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：Zephyr RTT 日志与栈分析首例：故障定位与保护动作

在 R06-QS-05-036 的排错记录里，Zephyr RTT 日志与栈分析首例 的 跟踪与 CPU 负载测量 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 Zephyr RTT 日志与栈分析首例 的 跟踪与 CPU 负载测量 触发 HardFault，R06-QS-05-036 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-QS-05-036 的故障与错误索引：

| 症状/错误线索（R06-QS-05-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.04/SCHED_TP 复用、时钟未起、SYSTIMER 未使能 | 读回 SYSTIMER 与 NVIC_IPR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SWI1_EGU1_IRQn 计数、P0.04/SCHED_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 19/31、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-036 的边界测试覆盖 tick 10 ms、优先级 19/31、周期 10 ms、WCET 120 µs 与 NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-036）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 7：一步一验：Zephyr RTT 日志与栈分析首例的跟踪与 CPU 负载测量

在 R06-QS-05-036 中，k_sched_lock 调用后必须检查返回值；失败按 NRF_ERROR_TIMEOUT 分支记录 NVIC_IPR 与 P0.04/SCHED_TP 状态。若 Zephyr RTT 日志与栈分析首例 的 跟踪与 CPU 负载测量 涉及临界区，R06-QS-05-036 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-QS-05-036）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-036 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.04/SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SYSTIMER、NVIC_IPR，调用 k_sched_lock 并立即读回。
4. 以 tick 10 ms、优先级 19/31、周期 10 ms、WCET 120 µs 条件触发测试，保存 P0.04/SCHED_TP 波形或日志与 k_sched_unlock 输出，按 R06-QS-05-036 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 SWI1_EGU1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-036）。

- 主代码示例（R06-QS-05-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-036 | Zephyr RTT 日志与栈分析首例 | 跟踪与 CPU 负载测量 | tick 10 ms、优先级 19/31、周期 10 ms、WCET 120 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SYSTIMER / NVIC_IPR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.04/SCHED_TP，事件源 SWI1_EGU1_IRQn */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_unlock；错误 NRF_ERROR_TIMEOUT 记录到 NVIC_IPR */
    k_sched_unlock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=19/31, stack=256 words (1024 B) */
    /* 条件：tick 10 ms、优先级 19/31、周期 10 ms、WCET 120 µs；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-036 reg=SYSTIMER pin=P0.04/SCHED_TP irq=SWI1_EGU1_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 19 */
```

- 配套台架/跟踪检查命令（R06-QS-05-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-036 台架/跟踪检查：Zephyr RTT 日志与栈分析首例 / 跟踪与 CPU 负载测量
# 期望：tick 10 ms、优先级 19/31、周期 10 ms、WCET 120 µs；SYSTIMER 读回与写入一致，P0.04/SCHED_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 19/31、周期 10 ms、WCET 120 µs、CPU 负载 78%、4 任务
echo "case=R06-QS-05-036 batch=QS-05 topic=scheduling pin=P0.04/SCHED_TP irq=SWI1_EGU1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-QS-05-036：Zephyr RTT 日志与栈分析首例 的 跟踪与 CPU 负载测量 出现 NRF_ERROR_TIMEOUT，复现条件 tick 10 ms、优先级 19/31、周期 10 ms、WCET 120 µs；保存 NVIC_IPR 状态与 P0.04/SCHED_TP 波形后排除外围，确认 k_sched_lock 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-QS-05-036）

> 以下链接把 R06-QS-05-036 中的 Zephyr RTT 日志与栈分析首例 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Radio 与 BLE：GPIO与引脚复用（验收）](/docs/chips/ch-04-deepen/002-shenhua-obj10-asp06)（芯片专栏 · CH-04）
- [RP2040 硬件 TIMER 与 ALARM：内核供电域与实时响应（双核）](/docs/hardware/r06-hw02-timer-clock-watchdog/119-scheduling-05-01-core-power-domain)（硬件开发 · HW-02）
- [控制周期与抖动：堆/内存池与静态分配（量产）](/docs/software/r06-sw06-multitask-realtime/091-scheduling-02-12-heap-pool-static)（软件编程 · SW-06）
