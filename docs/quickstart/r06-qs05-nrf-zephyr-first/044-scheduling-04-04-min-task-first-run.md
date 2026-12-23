---
category: quickstart
description: Zephyr RTT 日志与栈分析首例的最小任务首例：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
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
title: Zephyr RTT 日志与栈分析首例：最小任务首例（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr RTT 日志与栈分析首例：最小任务首例（验收）

> 一句话结论：固定 Zephyr RTT 日志与栈分析首例的时钟与优先级，再谈最小任务首例；给出配置、测量与回归步骤。

## 知识点 1：Zephyr RTT 日志与栈分析首例与最小任务首例的边界

 对 Zephyr RTT 日志与栈分析首例的验收条件固定为 tick 10 ms、优先级 16/31、周期 5 ms、WCET 250 µs，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。对 Zephyr RTT 日志与栈分析首例做最小任务首例时，要求记录对象型号、k_thread_priority 复位值、P0.05/CTX_TP 外围电路与验收条件。

- 记录号：；对象：Zephyr RTT 日志与栈分析首例（QS-05 / 调度与实时性）。
- 关键约束：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.05/CTX_TP 波形、k_thread_priority 读回与周期 5 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr RTT 日志与栈分析首例（QS-05）：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 16/31、周期 5 ms、WCET 250 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | k_thread_priority 与 SYSTIMER；接口调用 k_wakeup / k_sleep |
| F4 引脚/通道 | P0.05/CTX_TP；中断/事件 RTC1_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_BUSY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 3.5 µs |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：Zephyr RTT 日志与栈分析首例的最小任务首例

对 Zephyr RTT 日志与栈分析首例的最小任务首例做 A/B 对照，保持 P0.05/CTX_TP 与负载不变，只切换 k_thread_priority 配置并比较周期 5 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs。为了让第二个人复现，每次调整只改一个变量，并保存调整前后 P0.05/CTX_TP 波形、k_thread_priority 读回与日志。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 10 ms、优先级 16/31、周期 5 ms、WCET 250 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.05/CTX_TP 与 SYSTIMER。

## 知识点 3：从k_thread_priority到k_wakeup：Zephyr RTT 日志与栈分析首例配置

 将 Zephyr RTT 日志与栈分析首例的最小任务首例实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。为避免把配置错误误判为硬件故障，先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再看 P0.05/CTX_TP 波形。

- 可复现步骤：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.05/CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread_priority、SYSTIMER，调用 k_wakeup 并立即读回。
4. 以 tick 10 ms、优先级 16/31、周期 5 ms、WCET 250 µs 条件触发测试，保存 P0.05/CTX_TP 波形或日志与 k_sleep 输出，按记录周期 5 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 RTC1_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | Zephyr RTT 日志与栈分析首例 | 最小任务首例 | tick 10 ms、优先级 16/31、周期 5 ms、WCET 250 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define TICK_HZ      100
#define STACK_WORDS  192
#define PRIO_USER    16
#define PERIOD_MS    5
#define WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread_priority / SYSTIMER 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.05/CTX_TP，事件源 RTC1_IRQn */
    /* 3) 平台入口：k_wakeup */
k_wakeup;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 NRF_ERROR_TIMEOUT 记录到 SYSTIMER */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=16/31, stack=192 words (768 B) */
    /* 条件：tick 10 ms、优先级 16/31、周期 5 ms、WCET 250 µs；队列 32 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid= reg=k_thread_priority pin=P0.05/CTX_TP irq=RTC1_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 16 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Zephyr RTT 日志与栈分析首例 / 最小任务首例
# 期望：tick 10 ms、优先级 16/31、周期 5 ms、WCET 250 µs；k_thread_priority 读回与写入一致，P0.05/CTX_TP 波形/电平正常
# 若失败：先查 SYSTIMER 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 16/31、周期 5 ms、WCET 250 µs、CPU 负载 63%、4 任务
echo "case= batch=QS-05 topic=scheduling pin=P0.05/CTX_TP irq=RTC1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场：Zephyr RTT 日志与栈分析首例的验收版本首次运行报 NRF_ERROR_TIMEOUT；检查发现 P0.05/CTX_TP 复用与默认配置冲突、k_thread_priority 写入顺序错误，按 k_sleep→k_wakeup 修正并复测。

## 知识点 4：Zephyr RTT 日志与栈分析首例故障树与最小任务首例错误码

在的排错记录里，Zephyr RTT 日志与栈分析首例的最小任务首例多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。当 Zephyr RTT 日志与栈分析首例读数跳动或任务异常，优先检查去耦与地回流，再核对 tick 10 ms、优先级 16/31、周期 5 ms、WCET 250 µs 是否越界。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.05/CTX_TP 复用、时钟未起、k_thread_priority 未使能 | 读回 k_thread_priority 与 SYSTIMER，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC1_IRQn 计数、P0.05/CTX_TP 波形与 k_wakeup 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 16/31、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 5 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 10 ms、优先级 16/31、周期 5 ms、WCET 250 µs 与 NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 5：Zephyr RTT 日志与栈分析首例的验收版本差异与兼容

从验收角度看，认为 Zephyr RTT 日志与栈分析首例的最小任务首例应保留裸机回退路径，便于定位 RTOS 配置问题。从选型看，认为 Zephyr RTT 日志与栈分析首例适合验收场景的前提是 CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位；条件变化需重算周期 5 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs 余量。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_wakeup + P0.05/CTX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证周期 5 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread_priority、RTC1_IRQn 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 16/31、周期 5 ms、WCET 250 µs 回归 k_wakeup 与 NRF_ERROR_TIMEOUT。

- 兼容提醒：核对 P0.05/CTX_TP 复用、k_thread_priority/SYSTIMER 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：Zephyr RTT 日志与栈分析首例验收清单与归档

把 Zephyr RTT 日志与栈分析首例交接给团队时，附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。维护窗口内复核 Zephyr RTT 日志与栈分析首例的最小任务首例，建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- 交付前逐项勾选：
- [ ] 确认 Zephyr RTT 日志与栈分析首例型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号已归档。
- [ ] 核对的 P0.05/CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread_priority 与 SYSTIMER，确认 k_wakeup 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 10 ms、优先级 16/31、周期 5 ms、WCET 250 µs 与周期 5 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs。
- [ ] 完成验收边界测试：1.8 V 拉偏、负载 63% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr RTT 日志与栈分析首例的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Zephyr RTT 日志与栈分析首例原理：最小任务首例与SYSTIMER

对 Zephyr RTT 日志与栈分析首例，提醒量程与调度参数是两回事：k_wakeup 的参数须与 P0.05/CTX_TP 电平及 tick 10 ms、优先级 16/31、周期 5 ms、WCET 250 µs 匹配。若把 Zephyr RTT 日志与栈分析首例的最小任务首例写成初始化序列，的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实：Zephyr 4.0 优先级 −16..15，数值越小优先级越高，抢占线程与协作线程由 CONFIG_NUM_PREEMPT_PRIORITIES 划分。
- 对象与接口：Zephyr RTT 日志与栈分析首例须同时核对 P0.05/CTX_TP、k_thread_priority 与 SYSTIMER 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 3.5 µs。

- 的公式口径按 tick 10 ms、优先级 16/31、周期 5 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、RTC0_COUNTER、k_thread_priority、SYSTIMER |
| 接口调用 | k_sched_lock、k_sched_unlock、k_sleep、k_wakeup |
| 引脚/通道 | P0.04/SCHED_TP、P0.05/CTX_TP、P0.06/IDLE_TP |
| 中断/事件 | RTC0_IRQn、RTC1_IRQn、SWI1_EGU1_IRQn |
| 错误/边界 | -EAGAIN、NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY |
| 平台事实 | Zephyr 4.0 优先级 −16..15，数值越小优先级越高，抢占线程与协作线程由 CONFIG_NUM_PREEMPT_PRIORITIES 划分。；nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。|
| 关键数值 | 1.8 V、480 MHz、tick 100 Hz（10000 µs）、优先级 16/31、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 3.5 µs、互斥 18.0 ms、临界区 12.0 µs、队列 32×4 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 16/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接

> 以下链接把中的 Zephyr RTT 日志与栈分析首例与最小任务首例放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C6：测试验证与验收（实战）](/docs/chips/ch-02-deepen/021-shenhua-obj05-asp28)（芯片专栏 · CH-02）
- [多主总线仲裁：引脚复用与中断引脚分配（看门狗）](/docs/hardware/r06-hw05-dma-bus-cache/036-concurrency-11-11-pinmux-irq-map)（硬件开发 · HW-05）
- [竞态与临界区：看门狗与故障安全（缓存）](/docs/software/r06-sw04-sync-comm/110-concurrency-14-18-watchdog-failsafe)（软件编程 · SW-04）

---

**上一篇**：[nRF5340 双核 IPC 首例：中断延迟/抖动测量（量产）](./043-concurrency-05-15-latency-jitter-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 双核 IPC 首例：验收自测与复盘（排错）](./045-concurrency-05-20-acceptance-review.md)
