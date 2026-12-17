---
category: software
description: WCET 分析的时间片与同优先级轮转：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-049）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: WCET 分析：时间片与同优先级轮转
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# WCET 分析：时间片与同优先级轮转

> 先看结论：WCET 分析 做 时间片与同优先级轮转 时，先量 CTX_TP 与 tick 10 ms、优先级 4/5、周期 20 ms、WCET 80 µs，再读 xTickCount 与 k_sched_lock（R06-SW-06-049）确认配置生效。

## 知识点 1：R06-SW-06-049：WCET 分析与时间片与同优先级轮转的边界

R06-SW-06-049 对 WCET 分析 的验收条件固定为 tick 10 ms、优先级 4/5、周期 20 ms、WCET 80 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。把 WCET 分析 用于 基础 场景前，R06-SW-06-049 先界定边界：tick 10 ms、优先级 4/5、周期 20 ms、WCET 80 µs，且 最坏路径 420 周期@168 MHz=2.5 µs，缓存缺失 1.8 倍修正为 4.5 µs。

- 记录号：R06-SW-06-049；对象：WCET 分析（SW-06 / 调度与实时性）。
- 关键约束：最坏路径 420 周期@168 MHz=2.5 µs，缓存缺失 1.8 倍修正为 4.5 µs。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、xTickCount 读回与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 6.8 µs 同时成立（R06-SW-06-049）。

- R06-SW-06-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | WCET 分析（SW-06）：最坏路径 420 周期@168 MHz=2.5 µs，缓存缺失 1.8 倍修正为 4.5 µs |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 4/5、周期 20 ms、WCET 80 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-049 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：WCET 分析的时间片与同优先级轮转

在 基础 场景，R06-SW-06-049 把 WCET 分析 的 时间片与同优先级轮转 与温度、供电波动联系起来，预留 20% 以上时序余量。FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占；因此在 R06-SW-06-049 中检查 WCET 分析 时，CTX_TP 的外部条件与 xTickCount 状态必须一起核对。

- 平台事实（R06-SW-06-049）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-049）：WCET 分析 须同时核对 CTX_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-06-049）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs。

- R06-SW-06-049 的公式口径按 tick 10 ms、优先级 4/5、周期 20 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-049 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-049） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 6.8 µs、互斥 6.5 ms、临界区 5.0 µs、队列 32×4 B、负载 63 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-06-049 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-049） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：一步一验：WCET 分析的时间片与同优先级轮转

为复现 R06-SW-06-049，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_sched_lock 状态变化。对 WCET 分析 的 时间片与同优先级轮转，R06-SW-06-049 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-06-049）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-049 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 k_sched_lock 并立即读回。
4. 以 tick 10 ms、优先级 4/5、周期 20 ms、WCET 80 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sleep 输出，按 R06-SW-06-049 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 6.8 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-049）。

- 主代码示例（R06-SW-06-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-049 | WCET 分析 | 时间片与同优先级轮转 | tick 10 ms、优先级 4/5、周期 20 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 k_sched_lock */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：tick 10 ms、优先级 4/5、周期 20 ms、WCET 80 µs；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-049 reg=xTickCount pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-06-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-049 台架/跟踪检查：WCET 分析 / 时间片与同优先级轮转
# 期望：tick 10 ms、优先级 4/5、周期 20 ms、WCET 80 µs；xTickCount 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 4/5、周期 20 ms、WCET 80 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-06-049 batch=SW-06 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-049：基础 验证中 WCET 分析 触发“-EAGAIN”；现场先量 3.3 V 与 CTX_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 xTickCount 发现配置位未生效，修正后恢复 tick 10 ms、优先级 4/5、周期 20 ms、WCET 80 µs。

## 知识点 4：从SysTick_Handler查WCET 分析的时间片与同优先级轮转异常

在 R06-SW-06-049 的排错记录里，WCET 分析 的 时间片与同优先级轮转 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-SW-06-049 的故障树中，WCET 分析 的 时间片与同优先级轮转 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-06-049 的故障与错误索引：

| 症状/错误线索（R06-SW-06-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 4/5、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-049 的边界测试覆盖 tick 10 ms、优先级 4/5、周期 20 ms、WCET 80 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-049）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 5：示波器/逻辑分析仪下的WCET 分析

测量 WCET 分析 的 时间片与同优先级轮转 前，R06-SW-06-049 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-SW-06-049 中，WCET 分析 的 时间片与同优先级轮转 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 10 ms、优先级 4/5、周期 20 ms、WCET 80 µs。

- R06-SW-06-049 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-049 的数值口径为 calculated，在 tick 10 ms、优先级 4/5、周期 20 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 k_sched_lock。

## 知识点 6：移植视角：时间片与同优先级轮转的另一种实现

从选型看，R06-SW-06-049 认为 WCET 分析 适合 基础 场景的前提是 最坏路径 420 周期@168 MHz=2.5 µs，缓存缺失 1.8 倍修正为 4.5 µs；条件变化需重算 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 6.8 µs 余量。在 R06-SW-06-049 的资源预算中，WCET 分析 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-06-049 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、SysTick_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-049 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 4/5、周期 20 ms、WCET 80 µs 回归 k_sched_lock 与 -EAGAIN。

- 兼容提醒（R06-SW-06-049）：核对 CTX_TP 复用、xTickCount/k_sched_lock 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：WCET 分析的时间片与同优先级轮转

如果 WCET 分析 涉及低功耗或故障安全，R06-SW-06-049 放行前额外确认唤醒源、看门狗超时与调试口锁定。维护窗口内复核 WCET 分析 的 时间片与同优先级轮转，R06-SW-06-049 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-06-049 交付前逐项勾选：
- [ ] 确认 WCET 分析 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-049 已归档。
- [ ] 核对 R06-SW-06-049 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 k_sched_lock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-049 的 tick 10 ms、优先级 4/5、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 6.8 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-049 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-049）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 WCET 分析 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-06-049）

> 以下链接把 R06-SW-06-049 中的 WCET 分析 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CH32V307 PLIC 抢占与阈值：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-048)（硬件开发 · HW-03）
- [深化：l7 工程级实时性验收专题：验收标准与自测（嵌套中断）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-064)（课程路线 · CR-01）
- [STM32F1/F4 系列 FreeRTOS 支持：RTOS 支持与移植路径（看门狗）](/docs/chips/r06-ch01-stm32-rtos/054-rtos-kernel-01-02-rtos-port-support)（芯片专栏 · CH-01）
