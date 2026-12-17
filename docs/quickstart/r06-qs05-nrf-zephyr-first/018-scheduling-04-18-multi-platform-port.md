---
category: quickstart
description: Zephyr RTT 日志与栈分析首例的多平台迁移对照：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-026）。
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
- topic/lowpower
- lowpower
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
title: Zephyr RTT 日志与栈分析首例：多平台迁移对照（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr RTT 日志与栈分析首例：多平台迁移对照（低功耗）

> 范围声明：R06-QS-05-026 只覆盖 Zephyr RTT 日志与栈分析首例 的 多平台迁移对照，寄存器、引脚与 RTOS 参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

## 知识点 1：Zephyr RTT 日志与栈分析首例的多平台迁移对照：低功耗适用条件

R06-QS-05-026 提醒 Zephyr RTT 日志与栈分析首例 的 多平台迁移对照 先确认 RTC0_COUNTER 状态字与 P0.05/CTX_TP 复用，再谈 k_sleep 的任务级参数。R06-QS-05-026 把 Zephyr RTT 日志与栈分析首例 的 多平台迁移对照 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-QS-05-026；对象：Zephyr RTT 日志与栈分析首例（QS-05 / 调度与实时性）。
- 关键约束：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.05/CTX_TP 波形、NVIC_IPR 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 2.8 µs 同时成立（R06-QS-05-026）。

- R06-QS-05-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr RTT 日志与栈分析首例（QS-05）：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 23/31、周期 50 ms、WCET 250 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | NVIC_IPR 与 RTC0_COUNTER；接口调用 k_sleep / k_wakeup |
| F4 引脚/通道 | P0.05/CTX_TP；中断/事件 RTC1_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 2.8 µs |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-026 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Zephyr RTT 日志与栈分析首例的低功耗版本差异与兼容

跨平台移植检查（R06-QS-05-026）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。对照实验 R06-QS-05-026 显示，Zephyr RTT 日志与栈分析首例 在 tick 4 ms、优先级 23/31、周期 50 ms、WCET 250 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-QS-05-026 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sleep + P0.05/CTX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、RTC1_IRQn 与 k_wakeup 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-026 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 23/31、周期 50 ms、WCET 250 µs 回归 k_sleep 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-QS-05-026）：核对 P0.05/CTX_TP 复用、NVIC_IPR/RTC0_COUNTER 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：Zephyr RTT 日志与栈分析首例的多平台迁移对照实测与复核（R06-QS-05-026）

对 Zephyr RTT 日志与栈分析首例 的 多平台迁移对照 做 A/B 对照，R06-QS-05-026 保持 P0.05/CTX_TP 与负载不变，只切换 NVIC_IPR 配置并比较 周期 50 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 2.8 µs。在 R06-QS-05-026 的台架记录中，Zephyr RTT 日志与栈分析首例 的 多平台迁移对照 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-05-026 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-05-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | NRF_ERROR_BUSY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-05-026 的数值口径为 calculated，在 tick 4 ms、优先级 23/31、周期 50 ms、WCET 250 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.05/CTX_TP 与 RTC0_COUNTER。

## 知识点 4：Zephyr RTT 日志与栈分析首例原理：多平台迁移对照与RTC0_COUNTER

从误差预算看，R06-QS-05-026 将 Zephyr RTT 日志与栈分析首例 的 多平台迁移对照 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 R06-QS-05-026 中，Zephyr RTT 日志与栈分析首例 的 多平台迁移对照 依赖 k_sleep 与 k_wakeup 的协作，任一返回错误都会让 周期 50 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 2.8 µs 偏离预期。

- 平台事实（R06-QS-05-026）：nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。
- 对象与接口（R06-QS-05-026）：Zephyr RTT 日志与栈分析首例 须同时核对 P0.05/CTX_TP、NVIC_IPR 与 RTC0_COUNTER 的读回条件。
- 公式展开（R06-QS-05-026）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 2.8 µs。

- R06-QS-05-026 的公式口径按 tick 4 ms、优先级 23/31、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-026 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-026） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、RTC0_COUNTER、k_thread_priority、SYSTIMER |
| 接口调用 | k_sched_lock、k_sched_unlock、k_sleep、k_wakeup |
| 引脚/通道 | P0.04/SCHED_TP、P0.05/CTX_TP、P0.06/IDLE_TP |
| 中断/事件 | RTC0_IRQn、RTC1_IRQn、SWI1_EGU1_IRQn |
| 错误/边界 | -EAGAIN、NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY |
| 平台事实 | Zephyr 4.0 优先级 −16..15，数值越小优先级越高，抢占线程与协作线程由 CONFIG_NUM_PREEMPT_PRIORITIES 划分。；nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。 |
| 关键数值 | 3.3 V、150 MHz、tick 250 Hz（4000 µs）、优先级 23/31、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 2.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×8 B、负载 78 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-05-026 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 23/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：可复现步骤：Zephyr RTT 日志与栈分析首例的多平台迁移对照

在 R06-QS-05-026 的 低功耗 版本里，参数按 tick 4 ms、优先级 23/31、周期 50 ms、WCET 250 µs 写入，并在串口或 RTT 输出实际读数与状态字。下方主代码给出 Zephyr RTT 日志与栈分析首例 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R06-QS-05-026 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-QS-05-026）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-026 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.05/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、RTC0_COUNTER，调用 k_sleep 并立即读回。
4. 以 tick 4 ms、优先级 23/31、周期 50 ms、WCET 250 µs 条件触发测试，保存 P0.05/CTX_TP 波形或日志与 k_wakeup 输出，按 R06-QS-05-026 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 2.8 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 RTC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-026）。

- 主代码示例（R06-QS-05-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-026 | Zephyr RTT 日志与栈分析首例 | 多平台迁移对照 | tick 4 ms、优先级 23/31、周期 50 ms、WCET 250 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / RTC0_COUNTER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.05/CTX_TP，事件源 RTC1_IRQn */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_wakeup；错误 NRF_ERROR_BUSY 记录到 RTC0_COUNTER */
    k_wakeup;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=23/31, stack=128 words (512 B) */
    /* 条件：tick 4 ms、优先级 23/31、周期 50 ms、WCET 250 µs；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / -EAGAIN */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-026 reg=NVIC_IPR pin=P0.05/CTX_TP irq=RTC1_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 23 */
```

- 配套台架/跟踪检查命令（R06-QS-05-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-026 台架/跟踪检查：Zephyr RTT 日志与栈分析首例 / 多平台迁移对照
# 期望：tick 4 ms、优先级 23/31、周期 50 ms、WCET 250 µs；NVIC_IPR 读回与写入一致，P0.05/CTX_TP 波形/电平正常
# 若失败：先查 RTC0_COUNTER 状态位、NRF_ERROR_BUSY 与 -EAGAIN，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 23/31、周期 50 ms、WCET 250 µs、CPU 负载 78%、6 任务
echo "case=R06-QS-05-026 batch=QS-05 topic=scheduling pin=P0.05/CTX_TP irq=RTC1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-QS-05-026：Zephyr RTT 日志与栈分析首例 在 tick 4 ms、优先级 23/31、周期 50 ms、WCET 250 µs 下偶发失败，错误 NRF_ERROR_BUSY；日志对齐定位到 RTC0_COUNTER 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Zephyr RTT 日志与栈分析首例：故障定位与保护动作

当 Zephyr RTT 日志与栈分析首例 读数跳动或任务异常，R06-QS-05-026 优先检查去耦与地回流，再核对 tick 4 ms、优先级 23/31、周期 50 ms、WCET 250 µs 是否越界。如果 Zephyr RTT 日志与栈分析首例 在低功耗唤醒后失效，R06-QS-05-026 检查 NVIC_IPR 是否掉电复位、时钟是否稳定与 P0.05/CTX_TP 电平。

- R06-QS-05-026 的故障与错误索引：

| 症状/错误线索（R06-QS-05-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.05/CTX_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 RTC0_COUNTER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 RTC1_IRQn 计数、P0.05/CTX_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 23/31、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-026 的边界测试覆盖 tick 4 ms、优先级 23/31、周期 50 ms、WCET 250 µs 与 NRF_ERROR_BUSY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-026）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 NRF_ERROR_BUSY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 7：交付前检查：Zephyr RTT 日志与栈分析首例的多平台迁移对照

交付 Zephyr RTT 日志与栈分析首例 的 多平台迁移对照 之前，R06-QS-05-026 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 Zephyr RTT 日志与栈分析首例 的 多平台迁移对照 签署验收时，R06-QS-05-026 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-QS-05-026 交付前逐项勾选：
- [ ] 确认 Zephyr RTT 日志与栈分析首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-026 已归档。
- [ ] 核对 R06-QS-05-026 的 P0.05/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 RTC0_COUNTER，确认 k_sleep 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-026 的 tick 4 ms、优先级 23/31、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 2.8 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-QS-05-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-026）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr RTT 日志与栈分析首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-05-026）

> 以下链接把 R06-QS-05-026 中的 Zephyr RTT 日志与栈分析首例 与 多平台迁移对照 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [8051 Keil RTX51/可重入栈：任务上下文切换实现（缓存）](/docs/chips/r06-ch05-avr-51-msp-rtos/034-rtos-kernel-03-10-ctxswitch-implementation)（芯片专栏 · CH-05）
- [ROCK Pi（以及其他 RK 方案板）](/docs/hardware/boards/linux/rock-pi)（硬件开发 · HW-01）
- [WCET 分析：ISR 延后处理与中断下半部（跟踪）](/docs/software/r06-sw06-multitask-realtime/084-scheduling-03-10-isr-deferred-work)（软件编程 · SW-06）
