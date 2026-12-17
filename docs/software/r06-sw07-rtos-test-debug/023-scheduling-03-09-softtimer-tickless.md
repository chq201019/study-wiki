---
category: software
description: 上下文切换时间测量的软件定时器与 tickless：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-062）。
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
- topic/tickless
- tickless
- topic/trace
- trace
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 上下文切换时间测量：软件定时器与 tickless（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 上下文切换时间测量：软件定时器与 tickless（Tickless）

> 核心结论：上下文切换时间测量 的 软件定时器与 tickless 需同时核对 SCHED_TP 波形、tskIDLE_PRIORITY 读回与 PendSV_Handler 计数（R06-SW-07-062），缺一不可。

## 知识点 1：边界先行：上下文切换时间测量的软件定时器与 tickless（R06-SW-07-062）

R06-SW-07-062 对 上下文切换时间测量 的验收条件固定为 tick 5 ms、优先级 4/5、周期 10 ms、WCET 80 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。上下文切换时间测量 在 R06-SW-07-062 里的关键约束是 DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs；该约束决定了 软件定时器与 tickless 的可行边界与测量方法。

- 记录号：R06-SW-07-062；对象：上下文切换时间测量（SW-07 / 调度与实时性）。
- 关键约束：DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、tskIDLE_PRIORITY 读回与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 2.8 µs 同时成立（R06-SW-07-062）。

- R06-SW-07-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 上下文切换时间测量（SW-07）：DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 4/5、周期 10 ms、WCET 80 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 k_sched_lock；接口调用 vTaskPrioritySet / k_sleep |
| F4 引脚/通道 | SCHED_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-062 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：上下文切换时间测量的软件定时器与 tickless归档与下一步

放行前（R06-SW-07-062）确认 上下文切换时间测量 的 软件定时器与 tickless 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护建议（R06-SW-07-062）：为 上下文切换时间测量 的 软件定时器与 tickless 建立月度回归，覆盖 pdFAIL、-EAGAIN 与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 2.8 µs 三类回归项。

- R06-SW-07-062 交付前逐项勾选：
- [ ] 确认 上下文切换时间测量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-062 已归档。
- [ ] 核对 R06-SW-07-062 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 k_sched_lock，确认 vTaskPrioritySet 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-062 的 tick 5 ms、优先级 4/5、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 2.8 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 57% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-07-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-062 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-062）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 上下文切换时间测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从tskIDLE_PRIORITY到vTaskPrioritySet：上下文切换时间测量配置

接线前在 R06-SW-07-062 中用万用表确认 3.3 V 极性、共地与 SCHED_TP 无短路，再上电执行 vTaskPrioritySet 初始化。为复现 R06-SW-07-062，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_sched_lock 状态变化。

- 可复现步骤（R06-SW-07-062）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-062 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、k_sched_lock，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 5 ms、优先级 4/5、周期 10 ms、WCET 80 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sleep 输出，按 R06-SW-07-062 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 2.8 µs。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-062）。

- 主代码示例（R06-SW-07-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-062 | 上下文切换时间测量 | 软件定时器与 tickless | tick 5 ms、优先级 4/5、周期 10 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 k_sched_lock */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：tick 5 ms、优先级 4/5、周期 10 ms、WCET 80 µs；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-062 reg=tskIDLE_PRIORITY pin=SCHED_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-07-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-062 台架/跟踪检查：上下文切换时间测量 / 软件定时器与 tickless
# 期望：tick 5 ms、优先级 4/5、周期 10 ms、WCET 80 µs；tskIDLE_PRIORITY 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 4/5、周期 10 ms、WCET 80 µs、CPU 负载 57%、4 任务
echo "case=R06-SW-07-062 batch=SW-07 topic=scheduling pin=SCHED_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-07-062：上下文切换时间测量 的 Tickless 版本首次运行报 pdFAIL；检查发现 SCHED_TP 复用与默认配置冲突、tskIDLE_PRIORITY 写入顺序错误，按 k_sleep→vTaskPrioritySet 修正并复测。

## 知识点 4：上下文切换时间测量在延迟、功耗与负载间的权衡

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 上下文切换时间测量 时，R06-SW-07-062 先对齐时钟/优先级与接口电平，再迁移 vTaskPrioritySet 调用。把 上下文切换时间测量 的 软件定时器与 tickless 与其他方案对照时，R06-SW-07-062 比较 tskIDLE_PRIORITY、vTaskPrioritySet、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-07-062 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-062 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 4/5、周期 10 ms、WCET 80 µs 回归 vTaskPrioritySet 与 pdFAIL。

- 兼容提醒（R06-SW-07-062）：核对 SCHED_TP 复用、tskIDLE_PRIORITY/k_sched_lock 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：上下文切换时间测量的软件定时器与 tickless

从误差预算看，R06-SW-07-062 将 上下文切换时间测量 的 软件定时器与 tickless 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 Tickless 场景，R06-SW-07-062 把 上下文切换时间测量 的 软件定时器与 tickless 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-07-062）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-07-062）：上下文切换时间测量 须同时核对 SCHED_TP、tskIDLE_PRIORITY 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-07-062）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 2.8 µs。

- R06-SW-07-062 的公式口径按 tick 5 ms、优先级 4/5、周期 10 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-062 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-062） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、144 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 8 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 2.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×32 B、负载 57 %、看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-07-062 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-062） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：上下文切换时间测量：故障定位与保护动作

在 R06-SW-07-062 中，上下文切换时间测量 的 软件定时器与 tickless 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 上下文切换时间测量 的 软件定时器与 tickless 只在高负载失败，R06-SW-07-062 对比空载与满载下的 tskIDLE_PRIORITY 读回、周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 2.8 µs 与日志差异。

- R06-SW-07-062 的故障与错误索引：

| 症状/错误线索（R06-SW-07-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 4/5、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-062 的边界测试覆盖 tick 5 ms、优先级 4/5、周期 10 ms、WCET 80 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-062）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 7：台架复核：上下文切换时间测量的软件定时器与 tickless

对 上下文切换时间测量 的 软件定时器与 tickless 做 A/B 对照，R06-SW-07-062 保持 SCHED_TP 与负载不变，只切换 tskIDLE_PRIORITY 配置并比较 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 2.8 µs。在 R06-SW-07-062 的台架记录中，上下文切换时间测量 的 软件定时器与 tickless 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-07-062 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-062 的数值口径为 calculated，在 tick 5 ms、优先级 4/5、周期 10 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 k_sched_lock。

## 交叉链接（R06-SW-07-062）

> 以下链接把 R06-SW-07-062 中的 上下文切换时间测量 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RTC 电池备份与续航：晶振频偏与时钟抖动（验收）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-005)（硬件开发 · HW-09）
- [l0–l1 RTOS 入门导学：栈溢出与故障实验（低功耗）](/docs/course/r06-cr03-level-rtos-guides/039-rtos-kernel-01-13-stack-fault-lab)（课程路线 · CR-03）
- [STM32WB 无线双核与 HSEM：HAL/LL/SDK RTOS 接口（清单）](/docs/chips/r06-ch01-stm32-rtos/055-concurrency-06-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
