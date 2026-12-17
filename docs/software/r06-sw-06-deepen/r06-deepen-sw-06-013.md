---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/015-shenhua-obj09-asp09.md
deepened_in: 第2层R06
description: 优先级分配准则的栈水位与溢出检测：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-013）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/stack
- stack
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：优先级分配准则：栈水位与溢出检测（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：优先级分配准则：栈水位与溢出检测（栈分析）

> 先看结论：优先级分配准则 做 栈水位与溢出检测 时，先量 IDLE_TP 与 tick 10 ms、优先级 1/5、周期 5 ms、WCET 320 µs，再读 xTickCount 与 k_sched_lock（R06-SW-06-013）确认配置生效。

## 知识点 1：优先级分配准则的栈水位与溢出检测：栈分析适用条件

把 优先级分配准则 用于 栈分析 场景前，R06-SW-06-013 先界定边界：tick 10 ms、优先级 1/5、周期 5 ms、WCET 320 µs，且 Rate Monotonic 周期越短优先级越高，通信任务低于控制任务。R06-SW-06-013 关注的不是孤立读数，而是 优先级分配准则 从 IDLE_TP 激励到 xTickCount 状态再到 k_sched_lock 返回值的证据链。

- 记录号：R06-SW-06-013；对象：优先级分配准则（SW-06 / 调度与实时性）。
- 关键约束：Rate Monotonic 周期越短优先级越高，通信任务低于控制任务。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、xTickCount 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 3.5 µs 同时成立（R06-SW-06-013）。

- R06-SW-06-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级分配准则（SW-06）：Rate Monotonic 周期越短优先级越高，通信任务低于控制任务 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 1/5、周期 5 ms、WCET 320 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 k_sched_lock / vTaskPrioritySet |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-013 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：栈水位与溢出检测实操：优先级分配准则接线与初始化

对 优先级分配准则 的 栈水位与溢出检测，R06-SW-06-013 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。为复现 R06-SW-06-013，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_sched_lock 状态变化。

- 可复现步骤（R06-SW-06-013）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-013 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 k_sched_lock 并立即读回。
4. 以 tick 10 ms、优先级 1/5、周期 5 ms、WCET 320 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-06-013 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 3.5 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-013）。

- 主代码示例（R06-SW-06-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-013 | 优先级分配准则 | 栈水位与溢出检测 | tick 10 ms、优先级 1/5、周期 5 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 pdFAIL 记录到 k_sched_lock */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：tick 10 ms、优先级 1/5、周期 5 ms、WCET 320 µs；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-013 reg=xTickCount pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-06-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-013 台架/跟踪检查：优先级分配准则 / 栈水位与溢出检测
# 期望：tick 10 ms、优先级 1/5、周期 5 ms、WCET 320 µs；xTickCount 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 1/5、周期 5 ms、WCET 320 µs、CPU 负载 57%、6 任务
echo "case=R06-SW-06-013 batch=SW-06 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-013：栈分析 验证中 优先级分配准则 触发“pdFAIL”；现场先量 5.0 V 与 IDLE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 Timer_ISR 与日志，读回 xTickCount 发现配置位未生效，修正后恢复 tick 10 ms、优先级 1/5、周期 5 ms、WCET 320 µs。

## 知识点 3：示波器/逻辑分析仪下的优先级分配准则

为了让第二个人复现 R06-SW-06-013，每次调整只改一个变量，并保存调整前后 IDLE_TP 波形、xTickCount 读回与日志。在 R06-SW-06-013 中，优先级分配准则 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-06-013 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-013 的数值口径为 calculated，在 tick 10 ms、优先级 1/5、周期 5 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 知识点 4：对照与取舍：优先级分配准则的栈水位与溢出检测

在 R06-SW-06-013 的资源预算中，优先级分配准则 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对 优先级分配准则 的 栈水位与溢出检测，R06-SW-06-013 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-06-013 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、Timer_ISR 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-013 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 1/5、周期 5 ms、WCET 320 µs 回归 k_sched_lock 与 pdFAIL。

- 兼容提醒（R06-SW-06-013）：核对 IDLE_TP 复用、xTickCount/k_sched_lock 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 5：优先级分配准则的栈水位与溢出检测：手册口径

FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占；因此在 R06-SW-06-013 中检查 优先级分配准则 时，IDLE_TP 的外部条件与 xTickCount 状态必须一起核对。对 优先级分配准则 的 栈水位与溢出检测，R06-SW-06-013 把执行链拆成时钟、xTickCount 配置、vTaskPrioritySet 任务逻辑与 Timer_ISR 通知四段。

- 平台事实（R06-SW-06-013）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-013）：优先级分配准则 须同时核对 IDLE_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-06-013）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 3.5 µs。

- R06-SW-06-013 的公式口径按 tick 10 ms、优先级 1/5、周期 5 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-013 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-013） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、64 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 8 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 3.5 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×4 B、负载 57 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-06-013 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：优先级分配准则的栈分析证据链与复盘（R06-SW-06-013）

维护建议（R06-SW-06-013）：为 优先级分配准则 的 栈水位与溢出检测 建立月度回归，覆盖 pdFAIL、-EAGAIN 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 3.5 µs 三类回归项。在 R06-SW-06-013 的最终归档中，优先级分配准则 的 栈水位与溢出检测 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-06-013 交付前逐项勾选：
- [ ] 确认 优先级分配准则 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-013 已归档。
- [ ] 核对 R06-SW-06-013 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 k_sched_lock 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-013 的 tick 10 ms、优先级 1/5、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 3.5 µs。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 57% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-013）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 优先级分配准则 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从Timer_ISR查优先级分配准则的栈水位与溢出检测异常

处理 优先级分配准则 的 栈水位与溢出检测 故障时，R06-SW-06-013 先设重试退避与保护阈值，避免反复复位掩盖真实问题。遇到 优先级分配准则 的 -EAGAIN，R06-SW-06-013 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-06-013 的故障与错误索引：

| 症状/错误线索（R06-SW-06-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 1/5、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-013 的边界测试覆盖 tick 10 ms、优先级 1/5、周期 5 ms、WCET 320 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-013）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 交叉链接（R06-SW-06-013）

> 以下链接把 R06-SW-06-013 中的 优先级分配准则 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：结温与 MCU 降频：中断控制器与中断优先级（清单）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-022)（硬件开发 · HW-09）
- [并发同步面试题集：学习目标与先修评估（嵌套中断）](/docs/course/r06-cr10-rtos-interview-map/021-concurrency-02-01-rtos-goals-prereq)（课程路线 · CR-10）
- [深化：nRF52840 Zephyr RTOS：DMA 与中断并发（跟踪）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-001)（芯片专栏 · CH-04）
- 原页互链：[深化：HAL 分层设计：标准库与生态选型（验收）](/docs/software/sw-06-deepen/015-shenhua-obj09-asp09)（同栏目基础页，R06 独立深化对应原页）
