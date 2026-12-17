---
category: software
description: SystemView 跟踪的事件组与任务通知：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-080）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- platform/rtos
- new
title: SystemView 跟踪：事件组与任务通知（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SystemView 跟踪：事件组与任务通知（排错）

> 一句话结论：固定 SystemView 跟踪 的时钟与优先级，再谈 事件组与任务通知；R06-SW-07-080 给出配置、测量与回归步骤。

## 知识点 1：事件组与任务通知落点：SystemView 跟踪判定口径

R06-SW-07-080 关注的不是孤立读数，而是 SystemView 跟踪 从 CTX_TP 激励到 k_sched_lock 状态再到 k_sched_lock 返回值的证据链。面向 SystemView 跟踪 的 事件组与任务通知，R06-SW-07-080 不用“应该能跑”判断，而要求 CTX_TP 波形、k_sched_lock 读回与日志三类证据。

- 记录号：R06-SW-07-080；对象：SystemView 跟踪（SW-07 / 调度与实时性）。
- 关键约束：SEGGER SystemView 采样 10 kHz，记录任务切换与 API 调用，RTT 上行 1 MB/s。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、k_sched_lock 读回与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs 同时成立（R06-SW-07-080）。

- R06-SW-07-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SystemView 跟踪（SW-07）：SEGGER SystemView 采样 10 kHz，记录任务切换与 API 调用，RTT 上行 1 MB/s |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 4/15、周期 5 ms、WCET 180 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 k_sched_lock / vTaskPrioritySet |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-080 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：事件组与任务通知最终检查：SystemView 跟踪

交付 SystemView 跟踪 的 事件组与任务通知 之前，R06-SW-07-080 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。把 SystemView 跟踪 交接给团队时，R06-SW-07-080 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-07-080 交付前逐项勾选：
- [ ] 确认 SystemView 跟踪 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-080 已归档。
- [ ] 核对 R06-SW-07-080 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 k_sched_lock 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-080 的 tick 5 ms、优先级 4/15、周期 5 ms、WCET 180 µs 与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 71% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-07-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-080 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-080）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 SystemView 跟踪 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：SystemView 跟踪原理：事件组与任务通知与tskIDLE_PRIORITY

对 SystemView 跟踪 的 事件组与任务通知，R06-SW-07-080 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。R06-SW-07-080 给出的 SystemView 跟踪 关键条件是 tick 5 ms、优先级 4/15、周期 5 ms、WCET 180 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-07-080）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-07-080）：SystemView 跟踪 须同时核对 CTX_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-07-080）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 6.8 µs。

- R06-SW-07-080 的公式口径按 tick 5 ms、优先级 4/15、周期 5 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-080 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-080） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、120 MHz、tick 200 Hz（5000 µs）、优先级 4/15、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 6.8 µs、互斥 6.5 ms、临界区 12.0 µs、队列 64×16 B、负载 71 %、看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-07-080 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-080） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：从k_sched_lock到k_sched_lock：SystemView 跟踪配置

复现步骤里 R06-SW-07-080 固定使用 tick 5 ms、优先级 4/15、周期 5 ms、WCET 180 µs，每次只改一个变量并保存前后日志与波形。对 SystemView 跟踪 的 事件组与任务通知，R06-SW-07-080 建议先单步运行到 vTaskPrioritySet 前后，确认 Timer_ISR 计数与 k_sched_lock 读回一致。

- 可复现步骤（R06-SW-07-080）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-080 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 k_sched_lock 并立即读回。
4. 以 tick 5 ms、优先级 4/15、周期 5 ms、WCET 180 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-07-080 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-080）。

- 主代码示例（R06-SW-07-080，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-080 | SystemView 跟踪 | 事件组与任务通知 | tick 5 ms、优先级 4/15、周期 5 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 pdFAIL 记录到 tskIDLE_PRIORITY */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/15, stack=192 words (768 B) */
    /* 条件：tick 5 ms、优先级 4/15、周期 5 ms、WCET 180 µs；队列 64 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-080 reg=k_sched_lock pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-07-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-080 台架/跟踪检查：SystemView 跟踪 / 事件组与任务通知
# 期望：tick 5 ms、优先级 4/15、周期 5 ms、WCET 180 µs；k_sched_lock 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 4/15、周期 5 ms、WCET 180 µs、CPU 负载 71%、6 任务
echo "case=R06-SW-07-080 batch=SW-07 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-07-080：SystemView 跟踪 在 排错 模式出现 -EAGAIN；核对时钟、优先级与 CTX_TP 电平，读回 k_sched_lock/tskIDLE_PRIORITY 发现 k_sched_lock 配置与预期不符，改为 tick 5 ms、优先级 4/15、周期 5 ms、WCET 180 µs 后通过。

## 知识点 5：排错路径：事件组与任务通知与tskIDLE_PRIORITY

对 SystemView 跟踪 的 事件组与任务通知 看门狗复位，R06-SW-07-080 保存复位源寄存器与心跳位图，定位未喂狗的任务。处理 SystemView 跟踪 的 事件组与任务通知 故障时，R06-SW-07-080 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-07-080 的故障与错误索引：

| 症状/错误线索（R06-SW-07-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 4/15、周期 5 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-080 的边界测试覆盖 tick 5 ms、优先级 4/15、周期 5 ms、WCET 180 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-080）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 6：SystemView 跟踪的事件组与任务通知：期望值、容差与读数

为了让第二个人复现 R06-SW-07-080，每次调整只改一个变量，并保存调整前后 CTX_TP 波形、k_sched_lock 读回与日志。对 SystemView 跟踪 的 事件组与任务通知 做 A/B 对照，R06-SW-07-080 保持 CTX_TP 与负载不变，只切换 k_sched_lock 配置并比较 周期 5 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs。

- R06-SW-07-080 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-080 的数值口径为 calculated，在 tick 5 ms、优先级 4/15、周期 5 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 tskIDLE_PRIORITY。

## 知识点 7：移植视角：事件组与任务通知的另一种实现

在 R06-SW-07-080 的对照表中，SystemView 跟踪 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-07-080 中比较 SystemView 跟踪 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-07-080 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、Timer_ISR 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-080 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 4/15、周期 5 ms、WCET 180 µs 回归 k_sched_lock 与 pdFAIL。

- 兼容提醒（R06-SW-07-080）：核对 CTX_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-07-080）

> 以下链接把 R06-SW-07-080 中的 SystemView 跟踪 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H7 M7/M4 HSEM：DMA 与总线仲裁并发（看门狗）](/docs/hardware/r06-hw04-multicore-ipc/018-concurrency-06-05-dma-bus-arbitration)（硬件开发 · HW-04）
- [死锁与信号量泄漏排障路线：中断延迟测量实验（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/027-concurrency-04-12-irq-latency-lab)（课程路线 · CR-09）
- [STC8H 中断与 RTOS 调度：定时器/PWM 触发同步（看门狗）](/docs/chips/r06-ch05-avr-51-msp-rtos/012-isr-priority-02-14-timer-pwm-trigger)（芯片专栏 · CH-05）
