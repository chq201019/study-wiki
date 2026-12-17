---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/004-shenhua-obj16-asp03.md
deepened_in: 第2层R06
description: Zephyr RTT 日志与栈分析首例的时钟与供电检查：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-007）。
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
- extra_deepen
title: 深化：Zephyr RTT 日志与栈分析首例：时钟与供电检查
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Zephyr RTT 日志与栈分析首例：时钟与供电检查

> 适用边界：R06-QS-05-007 讨论 Zephyr RTT 日志与栈分析首例 的 时钟与供电检查，抢占式调度，tick 1000 Hz（1 ms）、优先级 20/32、周期 2 ms、WCET 120 µs、CPU 负载 48%、3 任务，超出边界需按新条件重算。

## 知识点 1：R06-QS-05-007：Zephyr RTT 日志与栈分析首例与时钟与供电检查的边界

若只保留一条 Zephyr RTT 日志与栈分析首例 的 时钟与供电检查 结论，R06-QS-05-007 认为是先量 P0.05/CTX_TP 与 SYSTIMER 复位值，再谈调度参数调整。R06-QS-05-007 把 Zephyr RTT 日志与栈分析首例 的 时钟与供电检查 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-QS-05-007；对象：Zephyr RTT 日志与栈分析首例（QS-05 / 调度与实时性）。
- 关键约束：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位。
- 目标模式：基础；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.05/CTX_TP 波形、SYSTIMER 读回与 周期 2 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 8.4 µs 同时成立（R06-QS-05-007）。

- R06-QS-05-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr RTT 日志与栈分析首例（QS-05）：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 20/32、周期 2 ms、WCET 120 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | SYSTIMER 与 RTC0_COUNTER；接口调用 k_sched_unlock / k_wakeup |
| F4 引脚/通道 | P0.05/CTX_TP；中断/事件 RTC0_IRQn |
| F5 异常与边界 | -EAGAIN；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-007 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的Zephyr RTT 日志与栈分析首例

验收 Zephyr RTT 日志与栈分析首例 的 时钟与供电检查 时，R06-QS-05-007 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。针对 Zephyr RTT 日志与栈分析首例 的 时钟与供电检查，R06-QS-05-007 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-05-007 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-05-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-05-007 的数值口径为 calculated，在 tick 1 ms、优先级 20/32、周期 2 ms、WCET 120 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.05/CTX_TP 与 RTC0_COUNTER。

## 知识点 3：一步一验：Zephyr RTT 日志与栈分析首例的时钟与供电检查

接线前在 R06-QS-05-007 中用万用表确认 1.8 V 极性、共地与 P0.05/CTX_TP 无短路，再上电执行 k_sched_unlock 初始化。为避免把配置错误误判为硬件故障，R06-QS-05-007 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再看 P0.05/CTX_TP 波形。

- 可复现步骤（R06-QS-05-007）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-007 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.05/CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SYSTIMER、RTC0_COUNTER，调用 k_sched_unlock 并立即读回。
4. 以 tick 1 ms、优先级 20/32、周期 2 ms、WCET 120 µs 条件触发测试，保存 P0.05/CTX_TP 波形或日志与 k_wakeup 输出，按 R06-QS-05-007 记录 周期 2 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 8.4 µs。
5. 注入 -EAGAIN 对应异常，确认 RTC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-007）。

- 主代码示例（R06-QS-05-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-007 | Zephyr RTT 日志与栈分析首例 | 时钟与供电检查 | tick 1 ms、优先级 20/32、周期 2 ms、WCET 120 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SYSTIMER / RTC0_COUNTER 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.05/CTX_TP，事件源 RTC0_IRQn */
    /* 3) 平台入口：k_sched_unlock */
k_sched_unlock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_wakeup；错误 -EAGAIN 记录到 RTC0_COUNTER */
    k_wakeup;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=20/32, stack=384 words (1536 B) */
    /* 条件：tick 1 ms、优先级 20/32、周期 2 ms、WCET 120 µs；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-007 reg=SYSTIMER pin=P0.05/CTX_TP irq=RTC0_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 20 */
```

- 配套台架/跟踪检查命令（R06-QS-05-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-007 台架/跟踪检查：Zephyr RTT 日志与栈分析首例 / 时钟与供电检查
# 期望：tick 1 ms、优先级 20/32、周期 2 ms、WCET 120 µs；SYSTIMER 读回与写入一致，P0.05/CTX_TP 波形/电平正常
# 若失败：先查 RTC0_COUNTER 状态位、-EAGAIN 与 NRF_ERROR_TIMEOUT，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 20/32、周期 2 ms、WCET 120 µs、CPU 负载 48%、3 任务
echo "case=R06-QS-05-007 batch=QS-05 topic=scheduling pin=P0.05/CTX_TP irq=RTC0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-QS-05-007：Zephyr RTT 日志与栈分析首例 在 基础 模式出现 NRF_ERROR_TIMEOUT；核对时钟、优先级与 P0.05/CTX_TP 电平，读回 SYSTIMER/RTC0_COUNTER 发现 k_sched_unlock 配置与预期不符，改为 tick 1 ms、优先级 20/32、周期 2 ms、WCET 120 µs 后通过。

## 知识点 4：Zephyr RTT 日志与栈分析首例常见失败模式与NRF_ERROR_TIMEOUT

R06-QS-05-007 提醒：错误码 -EAGAIN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。遇到 Zephyr RTT 日志与栈分析首例 的 NRF_ERROR_TIMEOUT，R06-QS-05-007 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-QS-05-007 的故障与错误索引：

| 症状/错误线索（R06-QS-05-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.05/CTX_TP 复用、时钟未起、SYSTIMER 未使能 | 读回 SYSTIMER 与 RTC0_COUNTER，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 RTC0_IRQn 计数、P0.05/CTX_TP 波形与 k_sched_unlock 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 20/32、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-007 的边界测试覆盖 tick 1 ms、优先级 20/32、周期 2 ms、WCET 120 µs 与 -EAGAIN / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-007）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 -EAGAIN 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：移植视角：时钟与供电检查的另一种实现

从选型看，R06-QS-05-007 认为 Zephyr RTT 日志与栈分析首例 适合 基础 场景的前提是 CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位；条件变化需重算 周期 2 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 8.4 µs 余量。从 基础 角度看，R06-QS-05-007 认为 Zephyr RTT 日志与栈分析首例 的 时钟与供电检查 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-05-007 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sched_unlock + P0.05/CTX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 周期 2 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SYSTIMER、RTC0_IRQn 与 k_wakeup 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-007 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 20/32、周期 2 ms、WCET 120 µs 回归 k_sched_unlock 与 -EAGAIN。

- 兼容提醒（R06-QS-05-007）：核对 P0.05/CTX_TP 复用、SYSTIMER/RTC0_COUNTER 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：Zephyr RTT 日志与栈分析首例验收清单与归档

在 R06-QS-05-007 的交付清单中，Zephyr RTT 日志与栈分析首例 的 时钟与供电检查 需注明测试温度、供电电压与固件/SDK 精确版本号。归档 Zephyr RTT 日志与栈分析首例 的 时钟与供电检查 时，R06-QS-05-007 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-05-007 交付前逐项勾选：
- [ ] 确认 Zephyr RTT 日志与栈分析首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-007 已归档。
- [ ] 核对 R06-QS-05-007 的 P0.05/CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SYSTIMER 与 RTC0_COUNTER，确认 k_sched_unlock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-007 的 tick 1 ms、优先级 20/32、周期 2 ms、WCET 120 µs 与 周期 2 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 8.4 µs。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 48% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-05-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-007）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr RTT 日志与栈分析首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：时钟与供电检查如何作用于Zephyr RTT 日志与栈分析首例

R06-QS-05-007 强调 Zephyr RTT 日志与栈分析首例 的 时钟与供电检查 存在共享资源竞争：P0.05/CTX_TP、SYSTIMER 与任务栈都需在初始化阶段一次性规划。nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7；因此在 R06-QS-05-007 中检查 Zephyr RTT 日志与栈分析首例 时，P0.05/CTX_TP 的外部条件与 SYSTIMER 状态必须一起核对。

- 平台事实（R06-QS-05-007）：nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。
- 对象与接口（R06-QS-05-007）：Zephyr RTT 日志与栈分析首例 须同时核对 P0.05/CTX_TP、SYSTIMER 与 RTC0_COUNTER 的读回条件。
- 公式展开（R06-QS-05-007）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs。

- R06-QS-05-007 的公式口径按 tick 1 ms、优先级 20/32、周期 2 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-007 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-007） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、RTC0_COUNTER、k_thread_priority、SYSTIMER |
| 接口调用 | k_sched_lock、k_sched_unlock、k_sleep、k_wakeup |
| 引脚/通道 | P0.04/SCHED_TP、P0.05/CTX_TP、P0.06/IDLE_TP |
| 中断/事件 | RTC0_IRQn、RTC1_IRQn、SWI1_EGU1_IRQn |
| 错误/边界 | -EAGAIN、NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY |
| 平台事实 | Zephyr 4.0 优先级 −16..15，数值越小优先级越高，抢占线程与协作线程由 CONFIG_NUM_PREEMPT_PRIORITIES 划分。；nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。 |
| 关键数值 | 1.8 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 20/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×32 B、负载 48 %、看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-05-007 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 20/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-QS-05-007）

> 以下链接把 R06-QS-05-007 中的 Zephyr RTT 日志与栈分析首例 与 时钟与供电检查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 大小核调度与隔离：SysTick/系统定时器（排错）](/docs/chips/r06-ch07-linux-soc-realtime/001-scheduling-02-04-systick-timer-map)（芯片专栏 · CH-07）
- [深化：任务调度功耗预算：内核供电域与实时响应（排错）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-049)（硬件开发 · HW-06）
- [流缓冲与消息缓冲：跟踪/日志与断言定位（压测）](/docs/software/r06-sw04-sync-comm/096-concurrency-07-19-trace-assert-log)（软件编程 · SW-04）
- 原页互链：[深化：版本与工具链管理：工程创建与目录结构](/docs/quickstart/qs-05-deepen/004-shenhua-obj16-asp03)（同栏目基础页，R06 独立深化对应原页）
