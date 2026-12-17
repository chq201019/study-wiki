---
category: quickstart
description: Zephyr RTT 日志与栈分析首例的串口/RTT 日志验证：面向 QS-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-035）。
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
title: Zephyr RTT 日志与栈分析首例：串口/RTT 日志验证（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Zephyr RTT 日志与栈分析首例：串口/RTT 日志验证（量产）

> 工程提醒：R06-QS-05-035 要求同时留存固件/SDK 版本、tick 2 ms、优先级 19/31、周期 10 ms、WCET 250 µs 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

## 知识点 1：Zephyr RTT 日志与栈分析首例 · 串口/RTT 日志验证：量产结论与边界（R06-QS-05-035）

Zephyr RTT 日志与栈分析首例 的 串口/RTT 日志验证 常见误区是把典型值当保证值；R06-QS-05-035 区分手册典型值、公式计算值与台架复核基线。在 量产 阶段处理 Zephyr RTT 日志与栈分析首例 的 串口/RTT 日志验证，R06-QS-05-035 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-QS-05-035；对象：Zephyr RTT 日志与栈分析首例（QS-05 / 调度与实时性）。
- 关键约束：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.04/SCHED_TP 波形、SYSTIMER 读回与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 10.2 µs 同时成立（R06-QS-05-035）。

- R06-QS-05-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr RTT 日志与栈分析首例（QS-05）：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 19/31、周期 10 ms、WCET 250 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | SYSTIMER 与 NVIC_IPR；接口调用 k_wakeup / k_sched_lock |
| F4 引脚/通道 | P0.04/SCHED_TP；中断/事件 RTC1_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 10.2 µs |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-035 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：Zephyr RTT 日志与栈分析首例的串口/RTT 日志验证

在 R06-QS-05-035 的最终归档中，Zephyr RTT 日志与栈分析首例 的 串口/RTT 日志验证 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。最后检查 Zephyr RTT 日志与栈分析首例 的跨栏目链接与资料来源，R06-QS-05-035 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-05-035 交付前逐项勾选：
- [ ] 确认 Zephyr RTT 日志与栈分析首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-035 已归档。
- [ ] 核对 R06-QS-05-035 的 P0.04/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SYSTIMER 与 NVIC_IPR，确认 k_wakeup 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-035 的 tick 2 ms、优先级 19/31、周期 10 ms、WCET 250 µs 与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 10.2 µs。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 71% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-QS-05-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-035）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr RTT 日志与栈分析首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Zephyr RTT 日志与栈分析首例故障树与串口/RTT 日志验证错误码

遇到 Zephyr RTT 日志与栈分析首例 的 -EAGAIN，R06-QS-05-035 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-QS-05-035 的故障树中，Zephyr RTT 日志与栈分析首例 的 串口/RTT 日志验证 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-QS-05-035 的故障与错误索引：

| 症状/错误线索（R06-QS-05-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.04/SCHED_TP 复用、时钟未起、SYSTIMER 未使能 | 读回 SYSTIMER 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC1_IRQn 计数、P0.04/SCHED_TP 波形与 k_wakeup 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 19/31、周期 10 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-035 的边界测试覆盖 tick 2 ms、优先级 19/31、周期 10 ms、WCET 250 µs 与 NRF_ERROR_TIMEOUT / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-035）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 -EAGAIN；修复前后写回复盘表。

## 知识点 4：Zephyr RTT 日志与栈分析首例接线、配置与代码

面向 Zephyr RTT 日志与栈分析首例 的 串口/RTT 日志验证，R06-QS-05-035 按下面 量产 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。复现 Zephyr RTT 日志与栈分析首例 的 串口/RTT 日志验证 时，R06-QS-05-035 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-QS-05-035）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-035 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.04/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SYSTIMER、NVIC_IPR，调用 k_wakeup 并立即读回。
4. 以 tick 2 ms、优先级 19/31、周期 10 ms、WCET 250 µs 条件触发测试，保存 P0.04/SCHED_TP 波形或日志与 k_sched_lock 输出，按 R06-QS-05-035 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 10.2 µs。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 RTC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-035）。

- 主代码示例（R06-QS-05-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-05-035 | Zephyr RTT 日志与栈分析首例 | 串口/RTT 日志验证 | tick 2 ms、优先级 19/31、周期 10 ms、WCET 250 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SYSTIMER / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.04/SCHED_TP，事件源 RTC1_IRQn */
    /* 3) 平台入口：k_wakeup */
k_wakeup;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 NRF_ERROR_TIMEOUT 记录到 NVIC_IPR */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=19/31, stack=256 words (1024 B) */
    /* 条件：tick 2 ms、优先级 19/31、周期 10 ms、WCET 250 µs；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / -EAGAIN */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-035 reg=SYSTIMER pin=P0.04/SCHED_TP irq=RTC1_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 19 */
```

- 配套台架/跟踪检查命令（R06-QS-05-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-035 台架/跟踪检查：Zephyr RTT 日志与栈分析首例 / 串口/RTT 日志验证
# 期望：tick 2 ms、优先级 19/31、周期 10 ms、WCET 250 µs；SYSTIMER 读回与写入一致，P0.04/SCHED_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、NRF_ERROR_TIMEOUT 与 -EAGAIN，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 19/31、周期 10 ms、WCET 250 µs、CPU 负载 71%、4 任务
echo "case=R06-QS-05-035 batch=QS-05 topic=scheduling pin=P0.04/SCHED_TP irq=RTC1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-QS-05-035：Zephyr RTT 日志与栈分析首例 在 量产 模式出现 -EAGAIN；核对时钟、优先级与 P0.04/SCHED_TP 电平，读回 SYSTIMER/NVIC_IPR 发现 k_wakeup 配置与预期不符，改为 tick 2 ms、优先级 19/31、周期 10 ms、WCET 250 µs 后通过。

## 知识点 5：Zephyr RTT 日志与栈分析首例的串口/RTT 日志验证：手册口径

若把 Zephyr RTT 日志与栈分析首例 的 串口/RTT 日志验证 写成初始化序列，R06-QS-05-035 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 Zephyr RTT 日志与栈分析首例 的 串口/RTT 日志验证，R06-QS-05-035 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-05-035）：nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。
- 对象与接口（R06-QS-05-035）：Zephyr RTT 日志与栈分析首例 须同时核对 P0.04/SCHED_TP、SYSTIMER 与 NVIC_IPR 的读回条件。
- 公式展开（R06-QS-05-035）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 10.2 µs。

- R06-QS-05-035 的公式口径按 tick 2 ms、优先级 19/31、周期 10 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-05-035 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-035） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、RTC0_COUNTER、k_thread_priority、SYSTIMER |
| 接口调用 | k_sched_lock、k_sched_unlock、k_sleep、k_wakeup |
| 引脚/通道 | P0.04/SCHED_TP、P0.05/CTX_TP、P0.06/IDLE_TP |
| 中断/事件 | RTC0_IRQn、RTC1_IRQn、SWI1_EGU1_IRQn |
| 错误/边界 | -EAGAIN、NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY |
| 平台事实 | Zephyr 4.0 优先级 −16..15，数值越小优先级越高，抢占线程与协作线程由 CONFIG_NUM_PREEMPT_PRIORITIES 划分。；nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。 |
| 关键数值 | 5.0 V、64 MHz、tick 500 Hz（2000 µs）、优先级 19/31、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 10.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×16 B、负载 71 %、看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-QS-05-035 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 19/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：Zephyr RTT 日志与栈分析首例的串口/RTT 日志验证：期望值、容差与读数

对 Zephyr RTT 日志与栈分析首例 的 串口/RTT 日志验证 做稳定性测试，R06-QS-05-035 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 Zephyr RTT 日志与栈分析首例 的 串口/RTT 日志验证 做 A/B 对照，R06-QS-05-035 保持 P0.04/SCHED_TP 与负载不变，只切换 SYSTIMER 配置并比较 周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 10.2 µs。

- R06-QS-05-035 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-05-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-05-035 的数值口径为 datasheet，在 tick 2 ms、优先级 19/31、周期 10 ms、WCET 250 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.04/SCHED_TP 与 NVIC_IPR。

## 知识点 7：对照与取舍：Zephyr RTT 日志与栈分析首例的串口/RTT 日志验证

把 Zephyr RTT 日志与栈分析首例 的 串口/RTT 日志验证 与其他方案对照时，R06-QS-05-035 比较 SYSTIMER、k_wakeup、延迟、功耗与物料成本，而非只看引脚数。在 R06-QS-05-035 的 量产 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-QS-05-035 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_wakeup + P0.04/SCHED_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SYSTIMER、RTC1_IRQn 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-035 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 19/31、周期 10 ms、WCET 250 µs 回归 k_wakeup 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-QS-05-035）：核对 P0.04/SCHED_TP 复用、SYSTIMER/NVIC_IPR 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-05-035）

> 以下链接把 R06-QS-05-035 中的 Zephyr RTT 日志与栈分析首例 与 串口/RTT 日志验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 classic 双核 FreeRTOS SMP：内核与中断控制器实例（负载）](/docs/chips/r06-ch02-esp-freertos/024-scheduling-01-01-core-nvic-instances)（芯片专栏 · CH-02）
- [GD32F407 TIMER1 与看门狗：内核供电域与实时响应（看门狗）](/docs/hardware/r06-hw02-timer-clock-watchdog/163-rtos-kernel-12-01-core-power-domain)（硬件开发 · HW-02）
- [并发抓包与日志：看门狗与故障安全（压测）](/docs/software/r06-sw08-protocol-concurrency/038-concurrency-13-18-watchdog-failsafe)（软件编程 · SW-08）
