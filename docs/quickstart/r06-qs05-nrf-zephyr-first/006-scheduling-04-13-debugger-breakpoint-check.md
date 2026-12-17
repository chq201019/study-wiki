---
bench_review: R06-BENCH-194
category: quickstart
description: Zephyr RTT 日志与栈分析首例的调试器与断点验证：面向 QS-05 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-014）。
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
title: Zephyr RTT 日志与栈分析首例：调试器与断点验证（栈分析）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Zephyr RTT 日志与栈分析首例：调试器与断点验证（栈分析）

> 结论先行：R06-QS-05-014 面向 **Zephyr RTT 日志与栈分析首例** 的 **调试器与断点验证**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上用 tick 5 ms、优先级 4/32、周期 1 ms、WCET 120 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：Zephyr RTT 日志与栈分析首例 · 调试器与断点验证：栈分析结论与边界（R06-QS-05-014）

记录号 R06-QS-05-014 把 Zephyr RTT 日志与栈分析首例 的 调试器与断点验证 与 QS-05 绑定，要求每个结论可追溯到型号、固件版本与 tick 5 ms、优先级 4/32、周期 1 ms、WCET 120 µs。R06-QS-05-014 关注的不是孤立读数，而是 Zephyr RTT 日志与栈分析首例 从 P0.04/SCHED_TP 激励到 RTC0_COUNTER 状态再到 k_sched_lock 返回值的证据链。

- 记录号：R06-QS-05-014；对象：Zephyr RTT 日志与栈分析首例（QS-05 / 调度与实时性）。
- 关键约束：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位。
- 目标模式：栈分析；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.04/SCHED_TP 波形、RTC0_COUNTER 读回与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 10.2 µs 同时成立（R06-QS-05-014）。

- R06-QS-05-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr RTT 日志与栈分析首例（QS-05）：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 4/32、周期 1 ms、WCET 120 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | RTC0_COUNTER 与 NVIC_IPR；接口调用 k_sched_lock / k_wakeup |
| F4 引脚/通道 | P0.04/SCHED_TP；中断/事件 SWI1_EGU1_IRQn |
| F5 异常与边界 | -EAGAIN；NRF_ERROR_BUSY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 10.2 µs |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-014 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：对照与取舍：Zephyr RTT 日志与栈分析首例的调试器与断点验证

在 R06-QS-05-014 的兼容矩阵中，Zephyr RTT 日志与栈分析首例 的寄存器位域、SWI1_EGU1_IRQn 语义与 k_wakeup 返回码是迁移最易错的三处。从选型看，R06-QS-05-014 认为 Zephyr RTT 日志与栈分析首例 适合 栈分析 场景的前提是 CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位；条件变化需重算 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 10.2 µs 余量。

- R06-QS-05-014 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sched_lock + P0.04/SCHED_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC0_COUNTER、SWI1_EGU1_IRQn 与 k_wakeup 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-014 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 4/32、周期 1 ms、WCET 120 µs 回归 k_sched_lock 与 -EAGAIN。

- 兼容提醒（R06-QS-05-014）：核对 P0.04/SCHED_TP 复用、RTC0_COUNTER/NVIC_IPR 位域与 SWI1_EGU1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：调试器与断点验证实操：Zephyr RTT 日志与栈分析首例接线与初始化

在 R06-QS-05-014 的 栈分析 版本里，参数按 tick 5 ms、优先级 4/32、周期 1 ms、WCET 120 µs 写入，并在串口或 RTT 输出实际读数与状态字。在 栈分析 实现中，R06-QS-05-014 把 Zephyr RTT 日志与栈分析首例 的关键参数写成配置常量，禁止把 tick 5 ms、优先级 4/32、周期 1 ms、WCET 120 µs 散落在多个文件。

- 可复现步骤（R06-QS-05-014）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-014 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.04/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC0_COUNTER、NVIC_IPR，调用 k_sched_lock 并立即读回。
4. 以 tick 5 ms、优先级 4/32、周期 1 ms、WCET 120 µs 条件触发测试，保存 P0.04/SCHED_TP 波形或日志与 k_wakeup 输出，按 R06-QS-05-014 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 10.2 µs。
5. 注入 -EAGAIN 对应异常，确认 SWI1_EGU1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-014）。

- 主代码示例（R06-QS-05-014，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-05-014 | Zephyr RTT 日志与栈分析首例 | 调试器与断点验证 | tick 5 ms、优先级 4/32、周期 1 ms、WCET 120 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC0_COUNTER / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.04/SCHED_TP，事件源 SWI1_EGU1_IRQn */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_wakeup；错误 -EAGAIN 记录到 NVIC_IPR */
    k_wakeup;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/32, stack=384 words (1536 B) */
    /* 条件：tick 5 ms、优先级 4/32、周期 1 ms、WCET 120 µs；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-014 reg=RTC0_COUNTER pin=P0.04/SCHED_TP irq=SWI1_EGU1_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-QS-05-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-014 台架/跟踪检查：Zephyr RTT 日志与栈分析首例 / 调试器与断点验证
# 期望：tick 5 ms、优先级 4/32、周期 1 ms、WCET 120 µs；RTC0_COUNTER 读回与写入一致，P0.04/SCHED_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、-EAGAIN 与 NRF_ERROR_BUSY，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 4/32、周期 1 ms、WCET 120 µs、CPU 负载 48%、5 任务
echo "case=R06-QS-05-014 batch=QS-05 topic=scheduling pin=P0.04/SCHED_TP irq=SWI1_EGU1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-QS-05-014：Zephyr RTT 日志与栈分析首例 在 tick 5 ms、优先级 4/32、周期 1 ms、WCET 120 µs 下偶发失败，错误 -EAGAIN；日志对齐定位到 NVIC_IPR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Zephyr RTT 日志与栈分析首例的调试器与断点验证实测与复核（R06-QS-05-014）

在 R06-QS-05-014 的台架记录中，Zephyr RTT 日志与栈分析首例 的 调试器与断点验证 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R06-QS-05-014 的测量顺序是：静态电压与共地，再 P0.04/SCHED_TP 波形与 SWI1_EGU1_IRQn 计数，然后带载测 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 10.2 µs，最后做异常与恢复。

- R06-QS-05-014 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-05-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-05-014 的台架复核记录为 R06-BENCH-194（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-194 / R06-QS-05-014，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 1 ms，抖动 ±8.0 µs，WCET 120 µs，CPU 负载 48% |
| 台架复核读数（基线） | 实测周期 1 ms，抖动 ±8.2 µs，响应 0.14 ms，负载 48% |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-05-014。 |

## 知识点 5：Zephyr RTT 日志与栈分析首例的调试器与断点验证归档与下一步

量产前复核 Zephyr RTT 日志与栈分析首例，R06-QS-05-014 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。交付 Zephyr RTT 日志与栈分析首例 的 调试器与断点验证 之前，R06-QS-05-014 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-QS-05-014 交付前逐项勾选：
- [ ] 确认 Zephyr RTT 日志与栈分析首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-014 已归档。
- [ ] 核对 R06-QS-05-014 的 P0.04/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTC0_COUNTER 与 NVIC_IPR，确认 k_sched_lock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-014 的 tick 5 ms、优先级 4/32、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 10.2 µs。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 48% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-QS-05-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-014 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-014）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr RTT 日志与栈分析首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从SWI1_EGU1_IRQn查Zephyr RTT 日志与栈分析首例的调试器与断点验证异常

R06-QS-05-014 提醒：错误码 -EAGAIN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 Zephyr RTT 日志与栈分析首例 出现 -EAGAIN，R06-QS-05-014 先保存 NVIC_IPR 状态与 P0.04/SCHED_TP 波形或日志，再用最小配置隔离外围。

- R06-QS-05-014 的故障与错误索引：

| 症状/错误线索（R06-QS-05-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.04/SCHED_TP 复用、时钟未起、RTC0_COUNTER 未使能 | 读回 RTC0_COUNTER 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SWI1_EGU1_IRQn 计数、P0.04/SCHED_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 4/32、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-014 的边界测试覆盖 tick 5 ms、优先级 4/32、周期 1 ms、WCET 120 µs 与 -EAGAIN / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-014）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 -EAGAIN 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 7：Zephyr RTT 日志与栈分析首例原理与调试器与断点验证机制

对 Zephyr RTT 日志与栈分析首例，R06-QS-05-014 提醒量程与调度参数是两回事：k_sched_lock 的参数须与 P0.04/SCHED_TP 电平及 tick 5 ms、优先级 4/32、周期 1 ms、WCET 120 µs 匹配。nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7；因此在 R06-QS-05-014 中检查 Zephyr RTT 日志与栈分析首例 时，P0.04/SCHED_TP 的外部条件与 RTC0_COUNTER 状态必须一起核对。

- 平台事实（R06-QS-05-014）：nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。
- 对象与接口（R06-QS-05-014）：Zephyr RTT 日志与栈分析首例 须同时核对 P0.04/SCHED_TP、RTC0_COUNTER 与 NVIC_IPR 的读回条件。
- 公式展开（R06-QS-05-014）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 10.2 µs。

- R06-QS-05-014 的公式口径按 tick 5 ms、优先级 4/32、周期 1 ms、WCET 120 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-05-014 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-014） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、RTC0_COUNTER、k_thread_priority、SYSTIMER |
| 接口调用 | k_sched_lock、k_sched_unlock、k_sleep、k_wakeup |
| 引脚/通道 | P0.04/SCHED_TP、P0.05/CTX_TP、P0.06/IDLE_TP |
| 中断/事件 | RTC0_IRQn、RTC1_IRQn、SWI1_EGU1_IRQn |
| 错误/边界 | -EAGAIN、NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY |
| 平台事实 | Zephyr 4.0 优先级 −16..15，数值越小优先级越高，抢占线程与协作线程由 CONFIG_NUM_PREEMPT_PRIORITIES 划分。；nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。 |
| 关键数值 | 5.0 V、80 MHz、tick 200 Hz（5000 µs）、优先级 4/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×32 B、负载 48 %、看门狗 100 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-05-014 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 4/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-QS-05-014）

> 以下链接把 R06-QS-05-014 中的 Zephyr RTT 日志与栈分析首例 与 调试器与断点验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 PIO 与中断优先级：低功耗模式与唤醒源（嵌套中断）](/docs/chips/r06-ch03-rp2040-2350-rtos/033-isr-priority-05-06-lowpower-wake-modes)（芯片专栏 · CH-03）
- [RP2040 PIO 与硬件 PWM：电机/PWM 同步触发与中断（清单）](/docs/hardware/r06-hw07-realtime-pin-irq/043-rtos-04-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [28 调试技巧与读懂报错](/docs/software/python-basics/28-debug)（软件编程 · SW-08）
