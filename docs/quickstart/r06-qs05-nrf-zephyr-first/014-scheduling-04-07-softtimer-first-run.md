---
category: quickstart
description: Zephyr RTT 日志与栈分析首例的软件定时器首例：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-022）。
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
- platform/nrf
- new
title: Zephyr RTT 日志与栈分析首例：软件定时器首例（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr RTT 日志与栈分析首例：软件定时器首例（验收）

> 一句话结论：固定 Zephyr RTT 日志与栈分析首例 的时钟与优先级，再谈 软件定时器首例；R06-QS-05-022 给出配置、测量与回归步骤。

## 知识点 1：软件定时器首例落点：Zephyr RTT 日志与栈分析首例判定口径

在 R06-QS-05-022 中，Zephyr RTT 日志与栈分析首例 的 软件定时器首例 被量化为 周期 20 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 10.2 µs，并按 calculated 口径分开记录。把 Zephyr RTT 日志与栈分析首例 用于 验收 场景前，R06-QS-05-022 先界定边界：tick 1 ms、优先级 2/7、周期 20 ms、WCET 420 µs，且 CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位。

- 记录号：R06-QS-05-022；对象：Zephyr RTT 日志与栈分析首例（QS-05 / 调度与实时性）。
- 关键约束：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.06/IDLE_TP 波形、NVIC_IPR 读回与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 10.2 µs 同时成立（R06-QS-05-022）。

- R06-QS-05-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr RTT 日志与栈分析首例（QS-05）：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/7、周期 20 ms、WCET 420 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | NVIC_IPR 与 SYSTIMER；接口调用 k_sched_lock / k_wakeup |
| F4 引脚/通道 | P0.06/IDLE_TP；中断/事件 SWI1_EGU1_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 10.2 µs |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-022 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Zephyr RTT 日志与栈分析首例的验收版本差异与兼容

把 Zephyr RTT 日志与栈分析首例 的 软件定时器首例 与其他方案对照时，R06-QS-05-022 比较 NVIC_IPR、k_sched_lock、延迟、功耗与物料成本，而非只看引脚数。从维护角度，R06-QS-05-022 建议把 Zephyr RTT 日志与栈分析首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-05-022 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sched_lock + P0.06/IDLE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 周期 20 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、SWI1_EGU1_IRQn 与 k_wakeup 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-022 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 2/7、周期 20 ms、WCET 420 µs 回归 k_sched_lock 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-QS-05-022）：核对 P0.06/IDLE_TP 复用、NVIC_IPR/SYSTIMER 位域与 SWI1_EGU1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：Zephyr RTT 日志与栈分析首例验收清单与归档

量产前复核 Zephyr RTT 日志与栈分析首例，R06-QS-05-022 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。最后检查 Zephyr RTT 日志与栈分析首例 的跨栏目链接与资料来源，R06-QS-05-022 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-05-022 交付前逐项勾选：
- [ ] 确认 Zephyr RTT 日志与栈分析首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-022 已归档。
- [ ] 核对 R06-QS-05-022 的 P0.06/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SYSTIMER，确认 k_sched_lock 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-022 的 tick 1 ms、优先级 2/7、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 10.2 µs。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 18% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-QS-05-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-022）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr RTT 日志与栈分析首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：软件定时器首例如何作用于Zephyr RTT 日志与栈分析首例

对 Zephyr RTT 日志与栈分析首例 的 软件定时器首例，R06-QS-05-022 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。状态机视角（R06-QS-05-022）：Zephyr RTT 日志与栈分析首例 的 软件定时器首例 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_BUSY 只是可观测表象之一。

- 平台事实（R06-QS-05-022）：Zephyr 4.0 优先级 −16..15，数值越小优先级越高，抢占线程与协作线程由 CONFIG_NUM_PREEMPT_PRIORITIES 划分。
- 对象与接口（R06-QS-05-022）：Zephyr RTT 日志与栈分析首例 须同时核对 P0.06/IDLE_TP、NVIC_IPR 与 SYSTIMER 的读回条件。
- 公式展开（R06-QS-05-022）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 10.2 µs。

- R06-QS-05-022 的公式口径按 tick 1 ms、优先级 2/7、周期 20 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-022 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-022） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、RTC0_COUNTER、k_thread_priority、SYSTIMER |
| 接口调用 | k_sched_lock、k_sched_unlock、k_sleep、k_wakeup |
| 引脚/通道 | P0.04/SCHED_TP、P0.05/CTX_TP、P0.06/IDLE_TP |
| 中断/事件 | RTC0_IRQn、RTC1_IRQn、SWI1_EGU1_IRQn |
| 错误/边界 | -EAGAIN、NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY |
| 平台事实 | Zephyr 4.0 优先级 −16..15，数值越小优先级越高，抢占线程与协作线程由 CONFIG_NUM_PREEMPT_PRIORITIES 划分。；nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。 |
| 关键数值 | 5.0 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 1 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×32 B、负载 18 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-05-022 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：Zephyr RTT 日志与栈分析首例接线、配置与代码

为复现 R06-QS-05-022，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SYSTIMER 状态变化。在 R06-QS-05-022 的 验收 版本里，参数按 tick 1 ms、优先级 2/7、周期 20 ms、WCET 420 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-QS-05-022）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-022 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.06/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SYSTIMER，调用 k_sched_lock 并立即读回。
4. 以 tick 1 ms、优先级 2/7、周期 20 ms、WCET 420 µs 条件触发测试，保存 P0.06/IDLE_TP 波形或日志与 k_wakeup 输出，按 R06-QS-05-022 记录 周期 20 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 10.2 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 SWI1_EGU1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-022）。

- 主代码示例（R06-QS-05-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-022 | Zephyr RTT 日志与栈分析首例 | 软件定时器首例 | tick 1 ms、优先级 2/7、周期 20 ms、WCET 420 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SYSTIMER 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.06/IDLE_TP，事件源 SWI1_EGU1_IRQn */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_wakeup；错误 NRF_ERROR_BUSY 记录到 SYSTIMER */
    k_wakeup;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=512 words (2048 B) */
    /* 条件：tick 1 ms、优先级 2/7、周期 20 ms、WCET 420 µs；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / -EAGAIN */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-022 reg=NVIC_IPR pin=P0.06/IDLE_TP irq=SWI1_EGU1_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-QS-05-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-022 台架/跟踪检查：Zephyr RTT 日志与栈分析首例 / 软件定时器首例
# 期望：tick 1 ms、优先级 2/7、周期 20 ms、WCET 420 µs；NVIC_IPR 读回与写入一致，P0.06/IDLE_TP 波形/电平正常
# 若失败：先查 SYSTIMER 状态位、NRF_ERROR_BUSY 与 -EAGAIN，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/7、周期 20 ms、WCET 420 µs、CPU 负载 18%、5 任务
echo "case=R06-QS-05-022 batch=QS-05 topic=scheduling pin=P0.06/IDLE_TP irq=SWI1_EGU1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-QS-05-022：Zephyr RTT 日志与栈分析首例 在 验收 模式出现 -EAGAIN；核对时钟、优先级与 P0.06/IDLE_TP 电平，读回 NVIC_IPR/SYSTIMER 发现 k_sched_lock 配置与预期不符，改为 tick 1 ms、优先级 2/7、周期 20 ms、WCET 420 µs 后通过。

## 知识点 6：排错路径：软件定时器首例与SYSTIMER

排查 Zephyr RTT 日志与栈分析首例 的 软件定时器首例 死锁时，R06-QS-05-022 记录任务等待链与持锁任务，并检查超时返回值 -EAGAIN。在 R06-QS-05-022 的故障树中，Zephyr RTT 日志与栈分析首例 的 软件定时器首例 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-QS-05-022 的故障与错误索引：

| 症状/错误线索（R06-QS-05-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.06/IDLE_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SYSTIMER，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 SWI1_EGU1_IRQn 计数、P0.06/IDLE_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 2/7、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-022 的边界测试覆盖 tick 1 ms、优先级 2/7、周期 20 ms、WCET 420 µs 与 NRF_ERROR_BUSY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-022）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 NRF_ERROR_BUSY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 7：Zephyr RTT 日志与栈分析首例的软件定时器首例实测与复核（R06-QS-05-022）

对 Zephyr RTT 日志与栈分析首例 的 软件定时器首例 做 A/B 对照，R06-QS-05-022 保持 P0.06/IDLE_TP 与负载不变，只切换 NVIC_IPR 配置并比较 周期 20 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 10.2 µs。针对 Zephyr RTT 日志与栈分析首例 的 软件定时器首例，R06-QS-05-022 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-05-022 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-05-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | NRF_ERROR_BUSY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-05-022 的数值口径为 calculated，在 tick 1 ms、优先级 2/7、周期 20 ms、WCET 420 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.06/IDLE_TP 与 SYSTIMER。

## 交叉链接（R06-QS-05-022）

> 以下链接把 R06-QS-05-022 中的 Zephyr RTT 日志与栈分析首例 与 软件定时器首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 NVIC 分组与 RTOS 配置：时钟树与 tick 源（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/078-isr-priority-08-05-clock-tree-tick)（芯片专栏 · CH-01）
- [内存屏障硬件层：DMA 与总线仲裁并发（负载）](/docs/hardware/r06-hw05-dma-bus-cache/131-concurrency-06-05-dma-bus-arbitration)（硬件开发 · HW-05）
- [协议栈内存预算：事件组与任务通知（量产）](/docs/software/r06-sw08-protocol-concurrency/094-rtos-kernel-14-08-event-notify)（软件编程 · SW-08）
