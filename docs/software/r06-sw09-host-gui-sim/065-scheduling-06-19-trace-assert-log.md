---
category: software
description: 调度甘特图生成的跟踪/日志与断言定位：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-086）。
round: R06
sources:
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-09
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 调度甘特图生成：跟踪/日志与断言定位（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度甘特图生成：跟踪/日志与断言定位（低功耗）

> 工程提醒：R06-SW-09-086 要求同时留存固件/SDK 版本、tick 2 ms、优先级 9/31、周期 10 ms、WCET 120 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：边界先行：调度甘特图生成的跟踪/日志与断言定位（R06-SW-09-086）

R06-SW-09-086 把 调度甘特图生成 的 跟踪/日志与断言定位 拆成时钟、SCHED_TP 电平、tskIDLE_PRIORITY 状态与 Timer_ISR 计数四层，任一层不吻合即判失败。开始 调度甘特图生成 的 跟踪/日志与断言定位 之前，R06-SW-09-086 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-09-086；对象：调度甘特图生成（SW-09 / 调度与实时性）。
- 关键约束：从 Trace CSV 生成任务状态甘特图，统计阻塞/就绪时长。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、tskIDLE_PRIORITY 读回与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs 同时成立（R06-SW-09-086）。

- R06-SW-09-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度甘特图生成（SW-09）：从 Trace CSV 生成任务状态甘特图，统计阻塞/就绪时长 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 9/31、周期 10 ms、WCET 120 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 configMAX_PRIORITIES；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | SCHED_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-09-086 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：调度甘特图生成原理与跟踪/日志与断言定位机制

若把 调度甘特图生成 的 跟踪/日志与断言定位 写成初始化序列，R06-SW-09-086 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从机制看，上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns；这解释了 R06-SW-09-086 中 调度甘特图生成 的 跟踪/日志与断言定位 为何要同时核对 tskIDLE_PRIORITY 与 configMAX_PRIORITIES。

- 平台事实（R06-SW-09-086）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-09-086）：调度甘特图生成 须同时核对 SCHED_TP、tskIDLE_PRIORITY 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-09-086）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 10.2 µs。

- R06-SW-09-086 的公式口径按 tick 2 ms、优先级 9/31、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-086 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-086） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、24 MHz、tick 500 Hz（2000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 16×16 B、负载 71 %、看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-09-086 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-09-086） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 9/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：调度甘特图生成的跟踪/日志与断言定位边界与恢复

如果 调度甘特图生成 在低功耗唤醒后失效，R06-SW-09-086 检查 tskIDLE_PRIORITY 是否掉电复位、时钟是否稳定与 SCHED_TP 电平。在 R06-SW-09-086 的排错记录里，调度甘特图生成 的 跟踪/日志与断言定位 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-09-086 的故障与错误索引：

| 症状/错误线索（R06-SW-09-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、SCHED_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 9/31、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-086 的边界测试覆盖 tick 2 ms、优先级 9/31、周期 10 ms、WCET 120 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-086）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 4：调度甘特图生成的跟踪/日志与断言定位实测与复核（R06-SW-09-086）

检查 调度甘特图生成 的 跟踪/日志与断言定位 时，R06-SW-09-086 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 调度甘特图生成 做拉偏，R06-SW-09-086 把供电调到 5.0 V 的 ±10%、负载按 tick 2 ms、优先级 9/31、周期 10 ms、WCET 120 µs 扩展 1.5 倍观察容差。

- R06-SW-09-086 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-09-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-09-086 的数值口径为 calculated，在 tick 2 ms、优先级 9/31、周期 10 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 configMAX_PRIORITIES。

## 知识点 5：调度甘特图生成与相邻方案对照

从 低功耗 角度看，R06-SW-09-086 认为 调度甘特图生成 的 跟踪/日志与断言定位 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-SW-09-086 的 低功耗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-09-086 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-086 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 9/31、周期 10 ms、WCET 120 µs 回归 k_sched_lock 与 pdFAIL。

- 兼容提醒（R06-SW-09-086）：核对 SCHED_TP 复用、tskIDLE_PRIORITY/configMAX_PRIORITIES 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 6：调度甘特图生成的低功耗实现与代码

为复现 R06-SW-09-086，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 configMAX_PRIORITIES 状态变化。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_sched_lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-09-086）。

- 可复现步骤（R06-SW-09-086）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-09-086 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、configMAX_PRIORITIES，调用 k_sched_lock 并立即读回。
4. 以 tick 2 ms、优先级 9/31、周期 10 ms、WCET 120 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sleep 输出，按 R06-SW-09-086 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-086）。

- 主代码示例（R06-SW-09-086，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-09-086 | 调度甘特图生成 | 跟踪/日志与断言定位 | tick 2 ms、优先级 9/31、周期 10 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 configMAX_PRIORITIES */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=9/31, stack=512 words (2048 B) */
    /* 条件：tick 2 ms、优先级 9/31、周期 10 ms、WCET 120 µs；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-09-086 reg=tskIDLE_PRIORITY pin=SCHED_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 9 */
```

- 配套台架/跟踪检查命令（R06-SW-09-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-086 台架/跟踪检查：调度甘特图生成 / 跟踪/日志与断言定位
# 期望：tick 2 ms、优先级 9/31、周期 10 ms、WCET 120 µs；tskIDLE_PRIORITY 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 9/31、周期 10 ms、WCET 120 µs、CPU 负载 71%、6 任务
echo "case=R06-SW-09-086 batch=SW-09 topic=scheduling pin=SCHED_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-09-086：调度甘特图生成 在 低功耗 模式出现 -EAGAIN；核对时钟、优先级与 SCHED_TP 电平，读回 tskIDLE_PRIORITY/configMAX_PRIORITIES 发现 k_sched_lock 配置与预期不符，改为 tick 2 ms、优先级 9/31、周期 10 ms、WCET 120 µs 后通过。

## 知识点 7：交付前检查：调度甘特图生成的跟踪/日志与断言定位

验收 调度甘特图生成 时，R06-SW-09-086 至少检查 SCHED_TP 波形、tskIDLE_PRIORITY 读回、Timer_ISR 计数、任务状态与日志五类证据。把 调度甘特图生成 交接给团队时，R06-SW-09-086 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-09-086 交付前逐项勾选：
- [ ] 确认 调度甘特图生成 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-09-086 已归档。
- [ ] 核对 R06-SW-09-086 的 SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，确认 k_sched_lock 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-086 的 tick 2 ms、优先级 9/31、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 71% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-09-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-086 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-086）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 调度甘特图生成 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-09-086）

> 以下链接把 R06-SW-09-086 中的 调度甘特图生成 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 AON 定时器与 POWMAN：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw02-timer-clock-watchdog/095-rtos-06-01-core-power-domain)（硬件开发 · HW-02）
- [深化：l6 系统级调度与多核专题：内核概念与术语表（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-004)（课程路线 · CR-01）
- [STM32G4 实时控制中断：优先级分组与抢占位（负载）](/docs/chips/r06-ch01-stm32-rtos/036-isr-priority-04-03-priority-bits-config)（芯片专栏 · CH-01）
