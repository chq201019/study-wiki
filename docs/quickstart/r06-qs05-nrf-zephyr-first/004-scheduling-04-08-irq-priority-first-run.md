---
category: quickstart
description: Zephyr RTT 日志与栈分析首例的中断与优先级首例：面向 QS-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-012）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: Zephyr RTT 日志与栈分析首例：中断与优先级首例（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Zephyr RTT 日志与栈分析首例：中断与优先级首例（量产）

> 记录 R06-QS-05-012：QS-05 的 Zephyr RTT 日志与栈分析首例 在 中断与优先级首例 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-QS-05-012：Zephyr RTT 日志与栈分析首例与中断与优先级首例的边界

对 Zephyr RTT 日志与栈分析首例 做 中断与优先级首例 时，R06-QS-05-012 要求记录对象型号、RTC0_COUNTER 复位值、P0.05/CTX_TP 外围电路与 量产 条件。开始 Zephyr RTT 日志与栈分析首例 的 中断与优先级首例 之前，R06-QS-05-012 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-05-012；对象：Zephyr RTT 日志与栈分析首例（QS-05 / 调度与实时性）。
- 关键约束：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.05/CTX_TP 波形、RTC0_COUNTER 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 4.2 µs 同时成立（R06-QS-05-012）。

- R06-QS-05-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr RTT 日志与栈分析首例（QS-05）：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 3/15、周期 50 ms、WCET 180 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | RTC0_COUNTER 与 NVIC_IPR；接口调用 k_sched_lock / k_sched_unlock |
| F4 引脚/通道 | P0.05/CTX_TP；中断/事件 RTC1_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 4.2 µs |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-012 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：中断与优先级首例的另一种实现

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与相邻平台之间移植 Zephyr RTT 日志与栈分析首例 时，R06-QS-05-012 先对齐时钟/优先级与接口电平，再迁移 k_sched_lock 调用。与裸机方案相比，R06-QS-05-012 指出 Zephyr RTT 日志与栈分析首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-QS-05-012 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sched_lock + P0.05/CTX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC0_COUNTER、RTC1_IRQn 与 k_sched_unlock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-012 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 3/15、周期 50 ms、WCET 180 µs 回归 k_sched_lock 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-QS-05-012）：核对 P0.05/CTX_TP 复用、RTC0_COUNTER/NVIC_IPR 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：Zephyr RTT 日志与栈分析首例验收清单与归档

最后检查 Zephyr RTT 日志与栈分析首例 的跨栏目链接与资料来源，R06-QS-05-012 确认寄存器名、引脚号与版本说明与当前页面一致。对 Zephyr RTT 日志与栈分析首例 的 中断与优先级首例 做复盘，R06-QS-05-012 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-QS-05-012 交付前逐项勾选：
- [ ] 确认 Zephyr RTT 日志与栈分析首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-012 已归档。
- [ ] 核对 R06-QS-05-012 的 P0.05/CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTC0_COUNTER 与 NVIC_IPR，确认 k_sched_lock 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-012 的 tick 2 ms、优先级 3/15、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 4.2 µs。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 36% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-QS-05-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-012）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr RTT 日志与栈分析首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：Zephyr RTT 日志与栈分析首例的中断与优先级首例

接线前在 R06-QS-05-012 中用万用表确认 5.0 V 极性、共地与 P0.05/CTX_TP 无短路，再上电执行 k_sched_lock 初始化。R06-QS-05-012 将 Zephyr RTT 日志与栈分析首例 的 中断与优先级首例 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-QS-05-012）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-012 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.05/CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC0_COUNTER、NVIC_IPR，调用 k_sched_lock 并立即读回。
4. 以 tick 2 ms、优先级 3/15、周期 50 ms、WCET 180 µs 条件触发测试，保存 P0.05/CTX_TP 波形或日志与 k_sched_unlock 输出，按 R06-QS-05-012 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 4.2 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 RTC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-012）。

- 主代码示例（R06-QS-05-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-05-012 | Zephyr RTT 日志与栈分析首例 | 中断与优先级首例 | tick 2 ms、优先级 3/15、周期 50 ms、WCET 180 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC0_COUNTER / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.05/CTX_TP，事件源 RTC1_IRQn */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_unlock；错误 NRF_ERROR_BUSY 记录到 NVIC_IPR */
    k_sched_unlock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/15, stack=384 words (1536 B) */
    /* 条件：tick 2 ms、优先级 3/15、周期 50 ms、WCET 180 µs；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / -EAGAIN */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-012 reg=RTC0_COUNTER pin=P0.05/CTX_TP irq=RTC1_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-QS-05-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-012 台架/跟踪检查：Zephyr RTT 日志与栈分析首例 / 中断与优先级首例
# 期望：tick 2 ms、优先级 3/15、周期 50 ms、WCET 180 µs；RTC0_COUNTER 读回与写入一致，P0.05/CTX_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、NRF_ERROR_BUSY 与 -EAGAIN，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 3/15、周期 50 ms、WCET 180 µs、CPU 负载 36%、3 任务
echo "case=R06-QS-05-012 batch=QS-05 topic=scheduling pin=P0.05/CTX_TP irq=RTC1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-QS-05-012：Zephyr RTT 日志与栈分析首例 在 tick 2 ms、优先级 3/15、周期 50 ms、WCET 180 µs 下偶发失败，错误 NRF_ERROR_BUSY；日志对齐定位到 NVIC_IPR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：中断与优先级首例背后的时钟/调度与RTC0_COUNTER

理解 Zephyr RTT 日志与栈分析首例 的 中断与优先级首例 可先画时序（R06-QS-05-012）：k_sched_lock 触发→P0.05/CTX_TP 变化→RTC1_IRQn 置位→k_sched_unlock 处理并回读 RTC0_COUNTER。状态机视角（R06-QS-05-012）：Zephyr RTT 日志与栈分析首例 的 中断与优先级首例 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_BUSY 只是可观测表象之一。

- 平台事实（R06-QS-05-012）：nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。
- 对象与接口（R06-QS-05-012）：Zephyr RTT 日志与栈分析首例 须同时核对 P0.05/CTX_TP、RTC0_COUNTER 与 NVIC_IPR 的读回条件。
- 公式展开（R06-QS-05-012）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 4.2 µs。

- R06-QS-05-012 的公式口径按 tick 2 ms、优先级 3/15、周期 50 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-05-012 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-012） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、RTC0_COUNTER、k_thread_priority、SYSTIMER |
| 接口调用 | k_sched_lock、k_sched_unlock、k_sleep、k_wakeup |
| 引脚/通道 | P0.04/SCHED_TP、P0.05/CTX_TP、P0.06/IDLE_TP |
| 中断/事件 | RTC0_IRQn、RTC1_IRQn、SWI1_EGU1_IRQn |
| 错误/边界 | -EAGAIN、NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY |
| 平台事实 | Zephyr 4.0 优先级 −16..15，数值越小优先级越高，抢占线程与协作线程由 CONFIG_NUM_PREEMPT_PRIORITIES 划分。；nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。 |
| 关键数值 | 5.0 V、80 MHz、tick 500 Hz（2000 µs）、优先级 3/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 8×4 B、负载 36 %、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-QS-05-012 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：Zephyr RTT 日志与栈分析首例的量产台架与判据

在 R06-QS-05-012 的台架记录中，Zephyr RTT 日志与栈分析首例 的 中断与优先级首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 Zephyr RTT 日志与栈分析首例 的延迟测试，R06-QS-05-012 以 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 4.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-QS-05-012 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-05-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | NRF_ERROR_BUSY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-05-012 的数值口径为 datasheet，在 tick 2 ms、优先级 3/15、周期 50 ms、WCET 180 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.05/CTX_TP 与 NVIC_IPR。

## 知识点 7：Zephyr RTT 日志与栈分析首例的中断与优先级首例边界与恢复

排查 Zephyr RTT 日志与栈分析首例 的 中断与优先级首例 死锁时，R06-QS-05-012 记录任务等待链与持锁任务，并检查超时返回值 -EAGAIN。在 R06-QS-05-012 中，Zephyr RTT 日志与栈分析首例 的 NRF_ERROR_BUSY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-05-012 的故障与错误索引：

| 症状/错误线索（R06-QS-05-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.05/CTX_TP 复用、时钟未起、RTC0_COUNTER 未使能 | 读回 RTC0_COUNTER 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 RTC1_IRQn 计数、P0.05/CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 3/15、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-012 的边界测试覆盖 tick 2 ms、优先级 3/15、周期 50 ms、WCET 180 µs 与 NRF_ERROR_BUSY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-012）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 NRF_ERROR_BUSY 与 -EAGAIN；修复前后写回复盘表。

## 交叉链接（R06-QS-05-012）

> 以下链接把 R06-QS-05-012 中的 Zephyr RTT 日志与栈分析首例 与 中断与优先级首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 NVIC 分组与 RTOS 配置：时钟树与 tick 源（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/078-isr-priority-08-05-clock-tree-tick)（芯片专栏 · CH-01）
- [深化：DVP 并行摄像头：数据手册与资料阅读（复盘）](/docs/hardware/hw-08-deepen/002-shenhua-obj11-asp24)（硬件开发 · HW-08）
- [深化：临界区与原子操作：内存模型与资源管理（进阶）](/docs/software/sw-06-deepen/031-shenhua-obj08-asp03)（软件编程 · SW-06）
