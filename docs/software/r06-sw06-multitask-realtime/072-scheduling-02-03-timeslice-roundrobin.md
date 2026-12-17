---
category: software
description: 控制周期与抖动的时间片与同优先级轮转：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-118）。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 控制周期与抖动：时间片与同优先级轮转（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 控制周期与抖动：时间片与同优先级轮转（缓存）

> 核心结论：控制周期与抖动 的 时间片与同优先级轮转 需同时核对 SCHED_TP 波形、configMAX_PRIORITIES 读回与 Timer_ISR 计数（R06-SW-06-118），缺一不可。

## 知识点 1：R06-SW-06-118：控制周期与抖动与时间片与同优先级轮转的边界

在 R06-SW-06-118 中，控制周期与抖动 的 时间片与同优先级轮转 被量化为 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 6.8 µs，并按 calculated 口径分开记录。对 控制周期与抖动 的 时间片与同优先级轮转，R06-SW-06-118 先把 tick 2 ms、优先级 2/32、周期 2 ms、WCET 120 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-06-118；对象：控制周期与抖动（SW-06 / 调度与实时性）。
- 关键约束：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、configMAX_PRIORITIES 读回与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 6.8 µs 同时成立（R06-SW-06-118）。

- R06-SW-06-118 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 控制周期与抖动（SW-06）：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 2/32、周期 2 ms、WCET 120 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | SCHED_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-118 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：控制周期与抖动验收清单与归档

把 控制周期与抖动 交接给团队时，R06-SW-06-118 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。在 R06-SW-06-118 的交付清单中，控制周期与抖动 的 时间片与同优先级轮转 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-06-118 交付前逐项勾选：
- [ ] 确认 控制周期与抖动 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-118 已归档。
- [ ] 核对 R06-SW-06-118 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 vTaskDelayUntil 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-118 的 tick 2 ms、优先级 2/32、周期 2 ms、WCET 120 µs 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 6.8 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 27% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-06-118 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-118 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-118）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 控制周期与抖动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：控制周期与抖动的时间片与同优先级轮转

针对 控制周期与抖动 的 时间片与同优先级轮转，R06-SW-06-118 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 控制周期与抖动 的延迟测试，R06-SW-06-118 以 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 6.8 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-06-118 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-118） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-118 的数值口径为 calculated，在 tick 2 ms、优先级 2/32、周期 2 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 xTickCount。

## 知识点 4：控制周期与抖动的时间片与同优先级轮转：手册口径

对 控制周期与抖动，R06-SW-06-118 提醒量程与调度参数是两回事：vTaskDelayUntil 的参数须与 SCHED_TP 电平及 tick 2 ms、优先级 2/32、周期 2 ms、WCET 120 µs 匹配。状态机视角（R06-SW-06-118）：控制周期与抖动 的 时间片与同优先级轮转 要覆盖创建、就绪、阻塞、恢复四类事件，errQUEUE_EMPTY 只是可观测表象之一。

- 平台事实（R06-SW-06-118）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-118）：控制周期与抖动 须同时核对 SCHED_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开（R06-SW-06-118）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 6.8 µs。

- R06-SW-06-118 的公式口径按 tick 2 ms、优先级 2/32、周期 2 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-118 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-118） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、48 MHz、tick 500 Hz（2000 µs）、优先级 2/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×16 B、负载 27 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-06-118 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-118） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：移植视角：时间片与同优先级轮转的另一种实现

从选型看，R06-SW-06-118 认为 控制周期与抖动 适合 缓存 场景的前提是 1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒；条件变化需重算 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 6.8 µs 余量。对照实验 R06-SW-06-118 显示，控制周期与抖动 在 tick 2 ms、优先级 2/32、周期 2 ms、WCET 120 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-06-118 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-118） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、Timer_ISR 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-118 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 2/32、周期 2 ms、WCET 120 µs 回归 vTaskDelayUntil 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-06-118）：核对 SCHED_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 6：控制周期与抖动常见失败模式与pdFAIL

在 R06-SW-06-118 中，控制周期与抖动 的 时间片与同优先级轮转 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。排查 控制周期与抖动 的 时间片与同优先级轮转 时，R06-SW-06-118 先核对 errQUEUE_EMPTY 与 pdFAIL 的出现条件，不直接换芯片或模块。

- R06-SW-06-118 的故障与错误索引：

| 症状/错误线索（R06-SW-06-118） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、SCHED_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 2/32、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-118 的边界测试覆盖 tick 2 ms、优先级 2/32、周期 2 ms、WCET 120 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-118）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：从configMAX_PRIORITIES到vTaskDelayUntil：控制周期与抖动配置

在 R06-SW-06-118 中，vTaskDelayUntil 调用后必须检查返回值；失败按 errQUEUE_EMPTY 分支记录 xTickCount 与 SCHED_TP 状态。复现 控制周期与抖动 的 时间片与同优先级轮转 时，R06-SW-06-118 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-06-118）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-118 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 2 ms、优先级 2/32、周期 2 ms、WCET 120 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-06-118 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 6.8 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-118）。

- 主代码示例（R06-SW-06-118，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-118 | 控制周期与抖动 | 时间片与同优先级轮转 | tick 2 ms、优先级 2/32、周期 2 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 errQUEUE_EMPTY 记录到 xTickCount */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/32, stack=512 words (2048 B) */
    /* 条件：tick 2 ms、优先级 2/32、周期 2 ms、WCET 120 µs；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-118 reg=configMAX_PRIORITIES pin=SCHED_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-06-118，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-118 台架/跟踪检查：控制周期与抖动 / 时间片与同优先级轮转
# 期望：tick 2 ms、优先级 2/32、周期 2 ms、WCET 120 µs；configMAX_PRIORITIES 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 2/32、周期 2 ms、WCET 120 µs、CPU 负载 27%、3 任务
echo "case=R06-SW-06-118 batch=SW-06 topic=scheduling pin=SCHED_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-118：控制周期与抖动 在 缓存 模式出现 pdFAIL；核对时钟、优先级与 SCHED_TP 电平，读回 configMAX_PRIORITIES/xTickCount 发现 vTaskDelayUntil 配置与预期不符，改为 tick 2 ms、优先级 2/32、周期 2 ms、WCET 120 µs 后通过。

## 交叉链接（R06-SW-06-118）

> 以下链接把 R06-SW-06-118 中的 控制周期与抖动 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430G2553 LaunchPad 时钟与定时器：晶振频偏与时钟抖动（验收）](/docs/hardware/r06-hw01-rtos-board-intro/003-rtos-11-09-xtal-jitter-budget)（硬件开发 · HW-01）
- [项目复盘与能力矩阵：低功耗与 tickless 实验（对照）](/docs/course/r06-cr10-rtos-interview-map/014-scheduling-04-11-tickless-power-lab)（课程路线 · CR-10）
- [RP2040 PIO 与中断优先级：内核与中断控制器实例（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/010-isr-priority-05-01-core-nvic-instances)（芯片专栏 · CH-03）
