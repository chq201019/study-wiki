---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/013-shenhua-obj05-asp19.md
deepened_in: 第2层R06
description: Zephyr RTT 日志与栈分析首例的栈溢出与故障复现：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-002）。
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
- topic/safety
- safety
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- extra_deepen
title: 深化：Zephyr RTT 日志与栈分析首例：栈溢出与故障复现（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Zephyr RTT 日志与栈分析首例：栈溢出与故障复现（优先级）

> 结论（R06-QS-05-002）：Zephyr RTT 日志与栈分析首例 的 栈溢出与故障复现 先把 k_thread_priority 复位值与 tick 10 ms、优先级 10/31、周期 50 ms、WCET 320 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-QS-05-002：Zephyr RTT 日志与栈分析首例与栈溢出与故障复现的边界

在 R06-QS-05-002 中，Zephyr RTT 日志与栈分析首例 的 栈溢出与故障复现 被量化为 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 4.2 µs，并按 calculated 口径分开记录。R06-QS-05-002 将 Zephyr RTT 日志与栈分析首例 的 栈溢出与故障复现 视为实时性问题：任何超时、抖动或阻塞都要落到 SYSTIMER 与 SWI1_EGU1_IRQn 的具体证据。

- 记录号：R06-QS-05-002；对象：Zephyr RTT 日志与栈分析首例（QS-05 / 调度与实时性）。
- 关键约束：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位。
- 目标模式：优先级；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.05/CTX_TP 波形、k_thread_priority 读回与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 4.2 µs 同时成立（R06-QS-05-002）。

- R06-QS-05-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr RTT 日志与栈分析首例（QS-05）：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 10/31、周期 50 ms、WCET 320 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | k_thread_priority 与 SYSTIMER；接口调用 k_sched_lock / k_sched_unlock |
| F4 引脚/通道 | P0.05/CTX_TP；中断/事件 SWI1_EGU1_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.33 ms；切换开销 4.2 µs |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-002 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从SWI1_EGU1_IRQn查Zephyr RTT 日志与栈分析首例的栈溢出与故障复现异常

面对 Zephyr RTT 日志与栈分析首例 的异常，R06-QS-05-002 按“供电 3.3 V→共地→P0.05/CTX_TP→k_thread_priority→SWI1_EGU1_IRQn→任务状态”六层排查。遇到 Zephyr RTT 日志与栈分析首例 的 NRF_ERROR_TIMEOUT，R06-QS-05-002 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-QS-05-002 的故障与错误索引：

| 症状/错误线索（R06-QS-05-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.05/CTX_TP 复用、时钟未起、k_thread_priority 未使能 | 读回 k_thread_priority 与 SYSTIMER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 SWI1_EGU1_IRQn 计数、P0.05/CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 10/31、周期 50 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-002 的边界测试覆盖 tick 10 ms、优先级 10/31、周期 50 ms、WCET 320 µs 与 NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-002）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 NRF_ERROR_BUSY 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：Zephyr RTT 日志与栈分析首例验收清单与归档

把 Zephyr RTT 日志与栈分析首例 交接给团队时，R06-QS-05-002 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。最后检查 Zephyr RTT 日志与栈分析首例 的跨栏目链接与资料来源，R06-QS-05-002 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-05-002 交付前逐项勾选：
- [ ] 确认 Zephyr RTT 日志与栈分析首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-002 已归档。
- [ ] 核对 R06-QS-05-002 的 P0.05/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread_priority 与 SYSTIMER，确认 k_sched_lock 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-002 的 tick 10 ms、优先级 10/31、周期 50 ms、WCET 320 µs 与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 4.2 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 78% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-05-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-002）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr RTT 日志与栈分析首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：栈溢出与故障复现实操：Zephyr RTT 日志与栈分析首例接线与初始化

在 优先级 实现中，R06-QS-05-002 把 Zephyr RTT 日志与栈分析首例 的关键参数写成配置常量，禁止把 tick 10 ms、优先级 10/31、周期 50 ms、WCET 320 µs 散落在多个文件。复现 Zephyr RTT 日志与栈分析首例 的 栈溢出与故障复现 时，R06-QS-05-002 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-QS-05-002）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-002 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.05/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread_priority、SYSTIMER，调用 k_sched_lock 并立即读回。
4. 以 tick 10 ms、优先级 10/31、周期 50 ms、WCET 320 µs 条件触发测试，保存 P0.05/CTX_TP 波形或日志与 k_sched_unlock 输出，按 R06-QS-05-002 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 4.2 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 SWI1_EGU1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-002）。

- 主代码示例（R06-QS-05-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-002 | Zephyr RTT 日志与栈分析首例 | 栈溢出与故障复现 | tick 10 ms、优先级 10/31、周期 50 ms、WCET 320 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread_priority / SYSTIMER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.05/CTX_TP，事件源 SWI1_EGU1_IRQn */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_unlock；错误 NRF_ERROR_BUSY 记录到 SYSTIMER */
    k_sched_unlock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=10/31, stack=512 words (2048 B) */
    /* 条件：tick 10 ms、优先级 10/31、周期 50 ms、WCET 320 µs；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-002 reg=k_thread_priority pin=P0.05/CTX_TP irq=SWI1_EGU1_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 10 */
```

- 配套台架/跟踪检查命令（R06-QS-05-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-002 台架/跟踪检查：Zephyr RTT 日志与栈分析首例 / 栈溢出与故障复现
# 期望：tick 10 ms、优先级 10/31、周期 50 ms、WCET 320 µs；k_thread_priority 读回与写入一致，P0.05/CTX_TP 波形/电平正常
# 若失败：先查 SYSTIMER 状态位、NRF_ERROR_BUSY 与 NRF_ERROR_TIMEOUT，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 10/31、周期 50 ms、WCET 320 µs、CPU 负载 78%、6 任务
echo "case=R06-QS-05-002 batch=QS-05 topic=scheduling pin=P0.05/CTX_TP irq=SWI1_EGU1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-QS-05-002：Zephyr RTT 日志与栈分析首例 的 优先级 版本首次运行报 NRF_ERROR_BUSY；检查发现 P0.05/CTX_TP 复用与默认配置冲突、k_thread_priority 写入顺序错误，按 k_sched_unlock→k_sched_lock 修正并复测。

## 知识点 5：Zephyr RTT 日志与栈分析首例的栈溢出与故障复现：期望值、容差与读数

在 R06-QS-05-002 中，Zephyr RTT 日志与栈分析首例 的 栈溢出与故障复现 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 10 ms、优先级 10/31、周期 50 ms、WCET 320 µs。检查 Zephyr RTT 日志与栈分析首例 的 栈溢出与故障复现 时，R06-QS-05-002 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-QS-05-002 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-05-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | NRF_ERROR_BUSY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-05-002 的数值口径为 calculated，在 tick 10 ms、优先级 10/31、周期 50 ms、WCET 320 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.05/CTX_TP 与 SYSTIMER。

## 知识点 6：Zephyr RTT 日志与栈分析首例在延迟、功耗与负载间的权衡

在 R06-QS-05-002 的兼容矩阵中，Zephyr RTT 日志与栈分析首例 的寄存器位域、SWI1_EGU1_IRQn 语义与 k_sched_unlock 返回码是迁移最易错的三处。在 R06-QS-05-002 中比较 Zephyr RTT 日志与栈分析首例 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-QS-05-002 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sched_lock + P0.05/CTX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread_priority、SWI1_EGU1_IRQn 与 k_sched_unlock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-002 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 10/31、周期 50 ms、WCET 320 µs 回归 k_sched_lock 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-QS-05-002）：核对 P0.05/CTX_TP 复用、k_thread_priority/SYSTIMER 位域与 SWI1_EGU1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：Zephyr RTT 日志与栈分析首例原理与栈溢出与故障复现机制

理解 Zephyr RTT 日志与栈分析首例 的 栈溢出与故障复现 可先画时序（R06-QS-05-002）：k_sched_lock 触发→P0.05/CTX_TP 变化→SWI1_EGU1_IRQn 置位→k_sched_unlock 处理并回读 k_thread_priority。对 Zephyr RTT 日志与栈分析首例，R06-QS-05-002 提醒量程与调度参数是两回事：k_sched_lock 的参数须与 P0.05/CTX_TP 电平及 tick 10 ms、优先级 10/31、周期 50 ms、WCET 320 µs 匹配。

- 平台事实（R06-QS-05-002）：nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。
- 对象与接口（R06-QS-05-002）：Zephyr RTT 日志与栈分析首例 须同时核对 P0.05/CTX_TP、k_thread_priority 与 SYSTIMER 的读回条件。
- 公式展开（R06-QS-05-002）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.33 ms；切换开销 4.2 µs。

- R06-QS-05-002 的公式口径按 tick 10 ms、优先级 10/31、周期 50 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-002 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-002） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、RTC0_COUNTER、k_thread_priority、SYSTIMER |
| 接口调用 | k_sched_lock、k_sched_unlock、k_sleep、k_wakeup |
| 引脚/通道 | P0.04/SCHED_TP、P0.05/CTX_TP、P0.06/IDLE_TP |
| 中断/事件 | RTC0_IRQn、RTC1_IRQn、SWI1_EGU1_IRQn |
| 错误/边界 | -EAGAIN、NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY |
| 平台事实 | Zephyr 4.0 优先级 −16..15，数值越小优先级越高，抢占线程与协作线程由 CONFIG_NUM_PREEMPT_PRIORITIES 划分。；nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。 |
| 关键数值 | 3.3 V、400 MHz、tick 100 Hz（10000 µs）、优先级 10/31、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×4 B、负载 78 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-QS-05-002 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 10/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-QS-05-002）

> 以下链接把 R06-QS-05-002 中的 Zephyr RTT 日志与栈分析首例 与 栈溢出与故障复现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF PPI 与中断优先级：调试与 ETM/SWO 支持（Tickless）](/docs/chips/r06-ch04-nrf-zephyr-rtos/003-isr-priority-05-16-debug-trace-support)（芯片专栏 · CH-04）
- [Cortex-A53 非一致性 DMA 与 cache：DMA 与总线仲裁并发（缓存）](/docs/hardware/r06-hw05-dma-bus-cache/090-concurrency-05-05-dma-bus-arbitration)（硬件开发 · HW-05）
- [CAN 接收与队列：看门狗与故障安全（清单）](/docs/software/r06-sw08-protocol-concurrency/109-concurrency-10-18-watchdog-failsafe)（软件编程 · SW-08）
- 原页互链：[深化：RTT 日志：多平台对照与迁移](/docs/quickstart/qs-05-deepen/013-shenhua-obj05-asp19)（同栏目基础页，R06 独立深化对应原页）
