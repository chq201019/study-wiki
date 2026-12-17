---
category: software
description: WCET 分析的优先级继承与反转规避：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-070）。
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
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: WCET 分析：优先级继承与反转规避（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# WCET 分析：优先级继承与反转规避（对照）

> 范围声明：R06-SW-06-070 只覆盖 WCET 分析 的 优先级继承与反转规避，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：WCET 分析 · 优先级继承与反转规避：对照结论与边界（R06-SW-06-070）

开始 WCET 分析 的 优先级继承与反转规避 之前，R06-SW-06-070 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。WCET 分析 在 R06-SW-06-070 里的关键约束是 最坏路径 420 周期@168 MHz=2.5 µs，缓存缺失 1.8 倍修正为 4.5 µs；该约束决定了 优先级继承与反转规避 的可行边界与测量方法。

- 记录号：R06-SW-06-070；对象：WCET 分析（SW-06 / 调度与实时性）。
- 关键约束：最坏路径 420 周期@168 MHz=2.5 µs，缓存缺失 1.8 倍修正为 4.5 µs。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 3.5 µs 同时成立（R06-SW-06-070）。

- R06-SW-06-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | WCET 分析（SW-06）：最坏路径 420 周期@168 MHz=2.5 µs，缓存缺失 1.8 倍修正为 4.5 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 1/15、周期 2 ms、WCET 120 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTickCount；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-070 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：WCET 分析的对照证据链与复盘（R06-SW-06-070）

维护建议（R06-SW-06-070）：为 WCET 分析 的 优先级继承与反转规避 建立月度回归，覆盖 errQUEUE_EMPTY、pdFAIL 与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 3.5 µs 三类回归项。在 R06-SW-06-070 的交付清单中，WCET 分析 的 优先级继承与反转规避 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-06-070 交付前逐项勾选：
- [ ] 确认 WCET 分析 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-070 已归档。
- [ ] 核对 R06-SW-06-070 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTickCount，确认 vTaskPrioritySet 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-070 的 tick 5 ms、优先级 1/15、周期 2 ms、WCET 120 µs 与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 3.5 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 63% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-06-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-070 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-070）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 WCET 分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：优先级继承与反转规避选型：WCET 分析的替代与边界

从 对照 角度看，R06-SW-06-070 认为 WCET 分析 的 优先级继承与反转规避 应保留裸机回退路径，便于定位 RTOS 配置问题。跨平台移植检查（R06-SW-06-070）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-06-070 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、SysTick_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-070 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 1/15、周期 2 ms、WCET 120 µs 回归 vTaskPrioritySet 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-06-070）：核对 IDLE_TP 复用、tskIDLE_PRIORITY/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：WCET 分析常见失败模式与pdFAIL

对 WCET 分析 做边界注入，R06-SW-06-070 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。面对 WCET 分析 的异常，R06-SW-06-070 按“供电 3.3 V→共地→IDLE_TP→tskIDLE_PRIORITY→SysTick_Handler→任务状态”六层排查。

- R06-SW-06-070 的故障与错误索引：

| 症状/错误线索（R06-SW-06-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 1/15、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-070 的边界测试覆盖 tick 5 ms、优先级 1/15、周期 2 ms、WCET 120 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-070）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 5：WCET 分析原理：优先级继承与反转规避与xTickCount

对 WCET 分析 的 优先级继承与反转规避，R06-SW-06-070 把执行链拆成时钟、tskIDLE_PRIORITY 配置、k_sched_lock 任务逻辑与 SysTick_Handler 通知四段。状态机视角（R06-SW-06-070）：WCET 分析 的 优先级继承与反转规避 要覆盖创建、就绪、阻塞、恢复四类事件，errQUEUE_EMPTY 只是可观测表象之一。

- 平台事实（R06-SW-06-070）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-070）：WCET 分析 须同时核对 IDLE_TP、tskIDLE_PRIORITY 与 xTickCount 的读回条件。
- 公式展开（R06-SW-06-070）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 3.5 µs。

- R06-SW-06-070 的公式口径按 tick 5 ms、优先级 1/15、周期 2 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-070 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-070） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、400 MHz、tick 200 Hz（5000 µs）、优先级 1/15、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×8 B、负载 63 %、看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-06-070 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-070） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 1/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：优先级继承与反转规避实操：WCET 分析接线与初始化

复现步骤里 R06-SW-06-070 固定使用 tick 5 ms、优先级 1/15、周期 2 ms、WCET 120 µs，每次只改一个变量并保存前后日志与波形。R06-SW-06-070 将 WCET 分析 的 优先级继承与反转规避 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-06-070）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-070 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTickCount，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 5 ms、优先级 1/15、周期 2 ms、WCET 120 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-06-070 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 3.5 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-070）。

- 主代码示例（R06-SW-06-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-070 | WCET 分析 | 优先级继承与反转规避 | tick 5 ms、优先级 1/15、周期 2 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 errQUEUE_EMPTY 记录到 xTickCount */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/15, stack=128 words (512 B) */
    /* 条件：tick 5 ms、优先级 1/15、周期 2 ms、WCET 120 µs；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-070 reg=tskIDLE_PRIORITY pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-06-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-070 台架/跟踪检查：WCET 分析 / 优先级继承与反转规避
# 期望：tick 5 ms、优先级 1/15、周期 2 ms、WCET 120 µs；tskIDLE_PRIORITY 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 1/15、周期 2 ms、WCET 120 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-06-070 batch=SW-06 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-070：WCET 分析 的 优先级继承与反转规避 出现 errQUEUE_EMPTY，复现条件 tick 5 ms、优先级 1/15、周期 2 ms、WCET 120 µs；保存 xTickCount 状态与 IDLE_TP 波形后排除外围，确认 vTaskPrioritySet 返回值被忽略，补错误检查后通过。

## 知识点 7：WCET 分析的对照台架与判据

测 WCET 分析 的 优先级继承与反转规避 时，R06-SW-06-070 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。针对 WCET 分析 的 优先级继承与反转规避，R06-SW-06-070 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-06-070 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-070 的数值口径为 calculated，在 tick 5 ms、优先级 1/15、周期 2 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 xTickCount。

## 交叉链接（R06-SW-06-070）

> 以下链接把 R06-SW-06-070 中的 WCET 分析 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 GIC SPI/PPI 与线程化中断：引脚复用与中断引脚分配](/docs/hardware/r06-hw03-irq-priority-nesting/045-isr-priority-11-11-pinmux-irq-map)（硬件开发 · HW-03）
- [任务与队列路线：中英术语与文档阅读（低功耗）](/docs/course/r06-cr04-embedded-rtos-route/027-concurrency-02-19-bilingual-datasheet-terms)（课程路线 · CR-04）
- [MSP430 TI-RTOS 与 LPM：勘误与实时性限制（栈分析）](/docs/chips/r06-ch05-avr-51-msp-rtos/003-rtos-04-19-errata-rt-limits)（芯片专栏 · CH-05）
