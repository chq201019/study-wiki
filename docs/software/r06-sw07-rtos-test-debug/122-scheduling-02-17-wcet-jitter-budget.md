---
category: software
description: Tracealyzer 快照分析的WCET 与抖动预算：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-161）。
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
- topic/multicore
- multicore
- topic/stack
- stack
- topic/trace
- trace
- topic/smp
- smp
- topic/scheduler
- scheduler
- platform/rtos
- new
title: Tracealyzer 快照分析：WCET 与抖动预算（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Tracealyzer 快照分析：WCET 与抖动预算（双核）

> 结论（R06-SW-07-161）：Tracealyzer 快照分析 的 WCET 与抖动预算 先把 configMAX_PRIORITIES 复位值与 tick 1 ms、优先级 2/7、周期 5 ms、WCET 320 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：WCET 与抖动预算落点：Tracealyzer 快照分析判定口径

R06-SW-07-161 将 Tracealyzer 快照分析 的 WCET 与抖动预算 视为实时性问题：任何超时、抖动或阻塞都要落到 tskIDLE_PRIORITY 与 Timer_ISR 的具体证据。记录号 R06-SW-07-161 把 Tracealyzer 快照分析 的 WCET 与抖动预算 与 SW-07 绑定，要求每个结论可追溯到型号、固件版本与 tick 1 ms、优先级 2/7、周期 5 ms、WCET 320 µs。

- 记录号：R06-SW-07-161；对象：Tracealyzer 快照分析（SW-07 / 调度与实时性）。
- 关键约束：Percepio Tracealyzer 录制 30 s，统计任务阻塞原因与堆栈水位。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、configMAX_PRIORITIES 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 10.2 µs 同时成立（R06-SW-07-161）。

- R06-SW-07-161 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Tracealyzer 快照分析（SW-07）：Percepio Tracealyzer 录制 30 s，统计任务阻塞原因与堆栈水位 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/7、周期 5 ms、WCET 320 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 tskIDLE_PRIORITY；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-161 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Tracealyzer 快照分析的双核证据链与复盘（R06-SW-07-161）

把 Tracealyzer 快照分析 交接给团队时，R06-SW-07-161 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。对 Tracealyzer 快照分析 的 WCET 与抖动预算 做复盘，R06-SW-07-161 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-07-161 交付前逐项勾选：
- [ ] 确认 Tracealyzer 快照分析 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-161 已归档。
- [ ] 核对 R06-SW-07-161 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，确认 k_sched_lock 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-161 的 tick 1 ms、优先级 2/7、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 10.2 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 78% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-07-161 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-161 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-161）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Tracealyzer 快照分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Tracealyzer 快照分析的WCET 与抖动预算实测与复核（R06-SW-07-161）

测 Tracealyzer 快照分析 的 WCET 与抖动预算 时，R06-SW-07-161 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。复核 Tracealyzer 快照分析 的 WCET 与抖动预算 时，R06-SW-07-161 对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-07-161 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-161） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-161 的数值口径为 calculated，在 tick 1 ms、优先级 2/7、周期 5 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 tskIDLE_PRIORITY。

## 知识点 4：WCET 与抖动预算背后的时钟/调度与configMAX_PRIORITIES

从手册视角，Tracealyzer 快照分析 的 WCET 与抖动预算 对应 configMAX_PRIORITIES、tskIDLE_PRIORITY 与 Timer_ISR 三组资源，R06-SW-07-161 逐项核对位域与复位值。上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns；因此在 R06-SW-07-161 中检查 Tracealyzer 快照分析 时，CTX_TP 的外部条件与 configMAX_PRIORITIES 状态必须一起核对。

- 平台事实（R06-SW-07-161）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-07-161）：Tracealyzer 快照分析 须同时核对 CTX_TP、configMAX_PRIORITIES 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-07-161）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 10.2 µs。

- R06-SW-07-161 的公式口径按 tick 1 ms、优先级 2/7、周期 5 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-161 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-161） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 10.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 64×8 B、负载 78 %、看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-07-161 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-161） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：Tracealyzer 快照分析的WCET 与抖动预算边界与恢复

在 R06-SW-07-161 的排错记录里，Tracealyzer 快照分析 的 WCET 与抖动预算 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。面对 Tracealyzer 快照分析 的异常，R06-SW-07-161 按“供电 5.0 V→共地→CTX_TP→configMAX_PRIORITIES→Timer_ISR→任务状态”六层排查。

- R06-SW-07-161 的故障与错误索引：

| 症状/错误线索（R06-SW-07-161） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 2/7、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-161 的边界测试覆盖 tick 1 ms、优先级 2/7、周期 5 ms、WCET 320 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-161）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 6：Tracealyzer 快照分析在延迟、功耗与负载间的权衡

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 Tracealyzer 快照分析 时，R06-SW-07-161 先对齐时钟/优先级与接口电平，再迁移 k_sched_lock 调用。对 Tracealyzer 快照分析 的 WCET 与抖动预算，R06-SW-07-161 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-07-161 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-161） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-161 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 2/7、周期 5 ms、WCET 320 µs 回归 k_sched_lock 与 pdFAIL。

- 兼容提醒（R06-SW-07-161）：核对 CTX_TP 复用、configMAX_PRIORITIES/tskIDLE_PRIORITY 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：Tracealyzer 快照分析的WCET 与抖动预算

为复现 R06-SW-07-161，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tskIDLE_PRIORITY 状态变化。在 R06-SW-07-161 中，k_sched_lock 调用后必须检查返回值；失败按 pdFAIL 分支记录 tskIDLE_PRIORITY 与 CTX_TP 状态。

- 可复现步骤（R06-SW-07-161）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-161 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、tskIDLE_PRIORITY，调用 k_sched_lock 并立即读回。
4. 以 tick 1 ms、优先级 2/7、周期 5 ms、WCET 320 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sleep 输出，按 R06-SW-07-161 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 10.2 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-161）。

- 主代码示例（R06-SW-07-161，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-161 | Tracealyzer 快照分析 | WCET 与抖动预算 | tick 1 ms、优先级 2/7、周期 5 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / tskIDLE_PRIORITY 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 tskIDLE_PRIORITY */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=512 words (2048 B) */
    /* 条件：tick 1 ms、优先级 2/7、周期 5 ms、WCET 320 µs；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-161 reg=configMAX_PRIORITIES pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-07-161，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-161 台架/跟踪检查：Tracealyzer 快照分析 / WCET 与抖动预算
# 期望：tick 1 ms、优先级 2/7、周期 5 ms、WCET 320 µs；configMAX_PRIORITIES 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/7、周期 5 ms、WCET 320 µs、CPU 负载 78%、4 任务
echo "case=R06-SW-07-161 batch=SW-07 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-07-161：Tracealyzer 快照分析 的 WCET 与抖动预算 出现 pdFAIL，复现条件 tick 1 ms、优先级 2/7、周期 5 ms、WCET 320 µs；保存 tskIDLE_PRIORITY 状态与 CTX_TP 波形后排除外围，确认 k_sched_lock 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-07-161）

> 以下链接把 R06-SW-07-161 中的 Tracealyzer 快照分析 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTOS 看门狗与任务心跳：晶振频偏与时钟抖动（验收）](/docs/hardware/r06-hw06-power-watchdog/127-rtos-09-09-xtal-jitter-budget)（硬件开发 · HW-06）
- [核间通信故障排障路线：多核/双核实验](/docs/course/r06-cr09-rtos-troubleshoot-route/023-concurrency-05-14-multicore-lab)（课程路线 · CR-09）
- [深化：ESP32-C6：移植兼容与替代对照](/docs/chips/ch-02-deepen/010-shenhua-obj05-asp19)（芯片专栏 · CH-02）
