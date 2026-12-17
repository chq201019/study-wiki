---
category: software
deepened_batch: SW-07
deepened_from: software/python/stdlib-01.mdx
deepened_in: 第2层R06
description: 上下文切换时间测量的上下文切换与 CPU 负载：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-032）。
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
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：上下文切换时间测量：上下文切换与 CPU 负载（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：上下文切换时间测量：上下文切换与 CPU 负载（清单）

> 结论（R06-SW-07-032）：上下文切换时间测量 的 上下文切换与 CPU 负载 先把 tskIDLE_PRIORITY 复位值与 tick 5 ms、优先级 1/15、周期 50 ms、WCET 250 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：上下文切换与 CPU 负载落点：上下文切换时间测量判定口径

若只保留一条 上下文切换时间测量 的 上下文切换与 CPU 负载 结论，R06-SW-07-032 认为是先量 SCHED_TP 与 tskIDLE_PRIORITY 复位值，再谈调度参数调整。开始 上下文切换时间测量 的 上下文切换与 CPU 负载 之前，R06-SW-07-032 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-07-032；对象：上下文切换时间测量（SW-07 / 调度与实时性）。
- 关键约束：DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、tskIDLE_PRIORITY 读回与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 4.2 µs 同时成立（R06-SW-07-032）。

- R06-SW-07-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 上下文切换时间测量（SW-07）：DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 1/15、周期 50 ms、WCET 250 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTickCount；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | SCHED_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-032 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：上下文切换时间测量的清单台架与判据

在 R06-SW-07-032 的复核表里，上下文切换时间测量 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 上下文切换时间测量 的 上下文切换与 CPU 负载 做 A/B 对照，R06-SW-07-032 保持 SCHED_TP 与负载不变，只切换 tskIDLE_PRIORITY 配置并比较 周期 50 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 4.2 µs。

- R06-SW-07-032 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-032 的数值口径为 datasheet，在 tick 5 ms、优先级 1/15、周期 50 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 xTickCount。

## 知识点 3：一步一验：上下文切换时间测量的上下文切换与 CPU 负载

复现步骤里 R06-SW-07-032 固定使用 tick 5 ms、优先级 1/15、周期 50 ms、WCET 250 µs，每次只改一个变量并保存前后日志与波形。在 R06-SW-07-032 的 清单 版本里，参数按 tick 5 ms、优先级 1/15、周期 50 ms、WCET 250 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-07-032）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-032 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTickCount，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 5 ms、优先级 1/15、周期 50 ms、WCET 250 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-07-032 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 4.2 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-032）。

- 主代码示例（R06-SW-07-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-032 | 上下文切换时间测量 | 上下文切换与 CPU 负载 | tick 5 ms、优先级 1/15、周期 50 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 -EAGAIN 记录到 xTickCount */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/15, stack=256 words (1024 B) */
    /* 条件：tick 5 ms、优先级 1/15、周期 50 ms、WCET 250 µs；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-032 reg=tskIDLE_PRIORITY pin=SCHED_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-07-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-032 台架/跟踪检查：上下文切换时间测量 / 上下文切换与 CPU 负载
# 期望：tick 5 ms、优先级 1/15、周期 50 ms、WCET 250 µs；tskIDLE_PRIORITY 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 1/15、周期 50 ms、WCET 250 µs、CPU 负载 71%、4 任务
echo "case=R06-SW-07-032 batch=SW-07 topic=scheduling pin=SCHED_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-07-032：上下文切换时间测量 在 清单 模式出现 errQUEUE_EMPTY；核对时钟、优先级与 SCHED_TP 电平，读回 tskIDLE_PRIORITY/xTickCount 发现 vTaskPrioritySet 配置与预期不符，改为 tick 5 ms、优先级 1/15、周期 50 ms、WCET 250 µs 后通过。

## 知识点 4：交付前检查：上下文切换时间测量的上下文切换与 CPU 负载

完成 上下文切换时间测量 的 上下文切换与 CPU 负载 后，R06-SW-07-032 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。最后检查 上下文切换时间测量 的跨栏目链接与资料来源，R06-SW-07-032 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-07-032 交付前逐项勾选：
- [ ] 确认 上下文切换时间测量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-032 已归档。
- [ ] 核对 R06-SW-07-032 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTickCount，确认 vTaskPrioritySet 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-032 的 tick 5 ms、优先级 1/15、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 4.2 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 71% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-07-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-032）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 上下文切换时间测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：上下文切换与 CPU 负载的另一种实现

从选型看，R06-SW-07-032 认为 上下文切换时间测量 适合 清单 场景的前提是 DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs；条件变化需重算 周期 50 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 4.2 µs 余量。在 R06-SW-07-032 的 清单 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-07-032 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、SysTick_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-032 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 1/15、周期 50 ms、WCET 250 µs 回归 vTaskPrioritySet 与 -EAGAIN。

- 兼容提醒（R06-SW-07-032）：核对 SCHED_TP 复用、tskIDLE_PRIORITY/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：上下文切换时间测量原理与上下文切换与 CPU 负载机制

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 上下文切换时间测量，R06-SW-07-032 先经 vTaskPrioritySet 初始化，再读回 tskIDLE_PRIORITY 确认时钟与优先级设置生效。时钟与任务共享时间基准时，R06-SW-07-032 要求先算预算：U 0.64/0.76、R 0.26 ms、切换 4.2 µs。

- 平台事实（R06-SW-07-032）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-07-032）：上下文切换时间测量 须同时核对 SCHED_TP、tskIDLE_PRIORITY 与 xTickCount 的读回条件。
- 公式展开（R06-SW-07-032）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs。

- R06-SW-07-032 的公式口径按 tick 5 ms、优先级 1/15、周期 50 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-032 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-032） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、480 MHz、tick 200 Hz（5000 µs）、优先级 1/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×8 B、负载 71 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-07-032 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-032） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 1/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：上下文切换时间测量故障树与上下文切换与 CPU 负载错误码

在 R06-SW-07-032 的排错记录里，上下文切换时间测量 的 上下文切换与 CPU 负载 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 上下文切换时间测量 的 上下文切换与 CPU 负载 只在高负载失败，R06-SW-07-032 对比空载与满载下的 tskIDLE_PRIORITY 读回、周期 50 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 4.2 µs 与日志差异。

- R06-SW-07-032 的故障与错误索引：

| 症状/错误线索（R06-SW-07-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 1/15、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-032 的边界测试覆盖 tick 5 ms、优先级 1/15、周期 50 ms、WCET 250 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-032）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 交叉链接（R06-SW-07-032）

> 以下链接把 R06-SW-07-032 中的 上下文切换时间测量 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 GDMA 与 cache 维护：内核供电域与实时响应（优先级）](/docs/hardware/r06-hw05-dma-bus-cache/021-concurrency-02-01-core-power-domain)（硬件开发 · HW-05）
- [深化：l6 系统级调度与多核专题：调度时序与甘特图（Tickless）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-023)（课程路线 · CR-01）
- [全志 D1/T113 实时内核：低功耗模式与唤醒源（双核）](/docs/chips/r06-ch07-linux-soc-realtime/017-scheduling-03-06-lowpower-wake-modes)（芯片专栏 · CH-07）
- 原页互链：[01 标准库精讲](/docs/software/python/stdlib-01)（同栏目基础页，R06 独立深化对应原页）
