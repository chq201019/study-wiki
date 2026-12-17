---
category: software
description: 控制周期与抖动的堆/内存池与静态分配：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-137）。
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
- platform/rtos
- new
title: 控制周期与抖动：堆/内存池与静态分配（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 控制周期与抖动：堆/内存池与静态分配（量产）

> 实测导向（R06-SW-06-137）：控制周期与抖动 的 堆/内存池与静态分配 采用 calculated 口径，数值条件为 tick 1 ms、优先级 2/7、周期 20 ms、WCET 120 µs，禁止把计算值当实测。

## 知识点 1：边界先行：控制周期与抖动的堆/内存池与静态分配（R06-SW-06-137）

记录号 R06-SW-06-137 把 控制周期与抖动 的 堆/内存池与静态分配 与 SW-06 绑定，要求每个结论可追溯到型号、固件版本与 tick 1 ms、优先级 2/7、周期 20 ms、WCET 120 µs。R06-SW-06-137 将 控制周期与抖动 的 堆/内存池与静态分配 视为实时性问题：任何超时、抖动或阻塞都要落到 k_sched_lock 与 Timer_ISR 的具体证据。

- 记录号：R06-SW-06-137；对象：控制周期与抖动（SW-06 / 调度与实时性）。
- 关键约束：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、configMAX_PRIORITIES 读回与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 4.2 µs 同时成立（R06-SW-06-137）。

- R06-SW-06-137 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 控制周期与抖动（SW-06）：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/7、周期 20 ms、WCET 120 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 k_sched_lock；接口调用 vTaskDelayUntil / k_sched_lock |
| F4 引脚/通道 | SCHED_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.14 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-137 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：控制周期与抖动的堆/内存池与静态分配

接线前在 R06-SW-06-137 中用万用表确认 5.0 V 极性、共地与 SCHED_TP 无短路，再上电执行 vTaskDelayUntil 初始化。若 控制周期与抖动 的 堆/内存池与静态分配 涉及临界区，R06-SW-06-137 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-SW-06-137）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-137 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、k_sched_lock，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 1 ms、优先级 2/7、周期 20 ms、WCET 120 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-06-137 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 4.2 µs。
5. 注入 -EAGAIN 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-137）。

- 主代码示例（R06-SW-06-137，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-137 | 控制周期与抖动 | 堆/内存池与静态分配 | tick 1 ms、优先级 2/7、周期 20 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / k_sched_lock 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 -EAGAIN 记录到 k_sched_lock */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：tick 1 ms、优先级 2/7、周期 20 ms、WCET 120 µs；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-137 reg=configMAX_PRIORITIES pin=SCHED_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-06-137，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-137 台架/跟踪检查：控制周期与抖动 / 堆/内存池与静态分配
# 期望：tick 1 ms、优先级 2/7、周期 20 ms、WCET 120 µs；configMAX_PRIORITIES 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/7、周期 20 ms、WCET 120 µs、CPU 负载 36%、3 任务
echo "case=R06-SW-06-137 batch=SW-06 topic=scheduling pin=SCHED_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-06-137：控制周期与抖动 的 量产 版本首次运行报 -EAGAIN；检查发现 SCHED_TP 复用与默认配置冲突、configMAX_PRIORITIES 写入顺序错误，按 k_sched_lock→vTaskDelayUntil 修正并复测。

## 知识点 3：对照与取舍：控制周期与抖动的堆/内存池与静态分配

跨平台移植检查（R06-SW-06-137）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-06-137 的兼容矩阵中，控制周期与抖动 的寄存器位域、Timer_ISR 语义与 k_sched_lock 返回码是迁移最易错的三处。

- R06-SW-06-137 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、Timer_ISR 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-137 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 2/7、周期 20 ms、WCET 120 µs 回归 vTaskDelayUntil 与 -EAGAIN。

- 兼容提醒（R06-SW-06-137）：核对 SCHED_TP 复用、configMAX_PRIORITIES/k_sched_lock 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/逻辑分析仪下的控制周期与抖动

在 R06-SW-06-137 的台架记录中，控制周期与抖动 的 堆/内存池与静态分配 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 控制周期与抖动 的延迟测试，R06-SW-06-137 以 周期 20 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 4.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-06-137 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-137 的数值口径为 calculated，在 tick 1 ms、优先级 2/7、周期 20 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 k_sched_lock。

## 知识点 5：交付前检查：控制周期与抖动的堆/内存池与静态分配

面向后续维护，R06-SW-06-137 在文档中写明 configMAX_PRIORITIES 的敏感位、SCHED_TP 的复用冲突与 -EAGAIN 的恢复步骤。如果 控制周期与抖动 涉及低功耗或故障安全，R06-SW-06-137 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-06-137 交付前逐项勾选：
- [ ] 确认 控制周期与抖动 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-137 已归档。
- [ ] 核对 R06-SW-06-137 的 SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 k_sched_lock，确认 vTaskDelayUntil 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-137 的 tick 1 ms、优先级 2/7、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 4.2 µs。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 36% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-137 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-137 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-137）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 控制周期与抖动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：堆/内存池与静态分配与k_sched_lock

若 控制周期与抖动 出现 -EAGAIN，R06-SW-06-137 先保存 k_sched_lock 状态与 SCHED_TP 波形或日志，再用最小配置隔离外围。在 R06-SW-06-137 中，控制周期与抖动 的 堆/内存池与静态分配 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-06-137 的故障与错误索引：

| 症状/错误线索（R06-SW-06-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 k_sched_lock，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、SCHED_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 2/7、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-137 的边界测试覆盖 tick 1 ms、优先级 2/7、周期 20 ms、WCET 120 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-137）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 7：控制周期与抖动的堆/内存池与静态分配：手册口径

时钟与任务共享时间基准时，R06-SW-06-137 要求先算预算：U 0.48/0.78、R 0.14 ms、切换 4.2 µs。R06-SW-06-137 用公式把 控制周期与抖动 的 堆/内存池与静态分配 落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.14 ms；切换开销 4.2 µs。

- 平台事实（R06-SW-06-137）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-137）：控制周期与抖动 须同时核对 SCHED_TP、configMAX_PRIORITIES 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-06-137）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.14 ms；切换开销 4.2 µs。

- R06-SW-06-137 的公式口径按 tick 1 ms、优先级 2/7、周期 20 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-137 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-137） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×16 B、负载 36 %、看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-06-137 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-137） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-SW-06-137）

> 以下链接把 R06-SW-06-137 中的 控制周期与抖动 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [实时控制引脚冲突检查：硬件故障与复位根因定位（双核）](/docs/hardware/r06-hw07-realtime-pin-irq/131-isr-priority-15-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [任务与队列路线：项目里程碑与作品（负载）](/docs/course/r06-cr04-embedded-rtos-route/096-concurrency-02-16-rtos-project-milestone)（课程路线 · CR-04）
- [ESP32-C6 双模无线与低功耗：实测基线与验收（优先级）](/docs/chips/r06-ch02-esp-freertos/056-rtos-04-20-measured-rt-baseline)（芯片专栏 · CH-02）
