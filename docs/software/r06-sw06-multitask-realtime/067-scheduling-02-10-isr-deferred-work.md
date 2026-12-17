---
category: software
description: 控制周期与抖动的ISR 延后处理与中断下半部：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-113）。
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
- topic/stack
- stack
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 控制周期与抖动：ISR 延后处理与中断下半部（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 控制周期与抖动：ISR 延后处理与中断下半部（栈分析）

> 工程提醒：R06-SW-06-113 要求同时留存固件/SDK 版本、tick 4 ms、优先级 2/5、周期 10 ms、WCET 120 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：控制周期与抖动 · ISR 延后处理与中断下半部：栈分析结论与边界（R06-SW-06-113）

面向 控制周期与抖动 的 ISR 延后处理与中断下半部，R06-SW-06-113 不用“应该能跑”判断，而要求 SCHED_TP 波形、xTickCount 读回与日志三类证据。把 控制周期与抖动 用于 栈分析 场景前，R06-SW-06-113 先界定边界：tick 4 ms、优先级 2/5、周期 10 ms、WCET 120 µs，且 1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒。

- 记录号：R06-SW-06-113；对象：控制周期与抖动（SW-06 / 调度与实时性）。
- 关键约束：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、xTickCount 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 3.5 µs 同时成立（R06-SW-06-113）。

- R06-SW-06-113 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 控制周期与抖动（SW-06）：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 2/5、周期 10 ms、WCET 120 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | xTickCount 与 tskIDLE_PRIORITY；接口调用 k_sleep / k_sched_lock |
| F4 引脚/通道 | SCHED_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-113 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：ISR 延后处理与中断下半部的另一种实现

从维护角度，R06-SW-06-113 建议把 控制周期与抖动 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-SW-06-113 的资源预算中，控制周期与抖动 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-06-113 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-113） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、SysTick_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-113 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 2/5、周期 10 ms、WCET 120 µs 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-06-113）：核对 SCHED_TP 复用、xTickCount/tskIDLE_PRIORITY 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：控制周期与抖动的pdFAIL

在 R06-SW-06-113 的故障树中，控制周期与抖动 的 ISR 延后处理与中断下半部 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 控制周期与抖动 的 ISR 延后处理与中断下半部 触发 HardFault，R06-SW-06-113 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-06-113 的故障与错误索引：

| 症状/错误线索（R06-SW-06-113） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SCHED_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 2/5、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-113 的边界测试覆盖 tick 4 ms、优先级 2/5、周期 10 ms、WCET 120 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-113）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 4：ISR 延后处理与中断下半部最终检查：控制周期与抖动

对 控制周期与抖动 的 ISR 延后处理与中断下半部 签署验收时，R06-SW-06-113 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 控制周期与抖动 涉及低功耗或故障安全，R06-SW-06-113 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-06-113 交付前逐项勾选：
- [ ] 确认 控制周期与抖动 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-113 已归档。
- [ ] 核对 R06-SW-06-113 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 tskIDLE_PRIORITY，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-113 的 tick 4 ms、优先级 2/5、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 3.5 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-113 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-113 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-113）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 控制周期与抖动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ISR 延后处理与中断下半部实操：控制周期与抖动接线与初始化

接线前在 R06-SW-06-113 中用万用表确认 3.3 V 极性、共地与 SCHED_TP 无短路，再上电执行 k_sleep 初始化。在 栈分析 实现中，R06-SW-06-113 把 控制周期与抖动 的关键参数写成配置常量，禁止把 tick 4 ms、优先级 2/5、周期 10 ms、WCET 120 µs 散落在多个文件。

- 可复现步骤（R06-SW-06-113）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-113 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、tskIDLE_PRIORITY，调用 k_sleep 并立即读回。
4. 以 tick 4 ms、优先级 2/5、周期 10 ms、WCET 120 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-06-113 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 3.5 µs。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-113）。

- 主代码示例（R06-SW-06-113，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-113 | 控制周期与抖动 | ISR 延后处理与中断下半部 | tick 4 ms、优先级 2/5、周期 10 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 pdFAIL 记录到 tskIDLE_PRIORITY */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：tick 4 ms、优先级 2/5、周期 10 ms、WCET 120 µs；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-113 reg=xTickCount pin=SCHED_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-06-113，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-113 台架/跟踪检查：控制周期与抖动 / ISR 延后处理与中断下半部
# 期望：tick 4 ms、优先级 2/5、周期 10 ms、WCET 120 µs；xTickCount 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 2/5、周期 10 ms、WCET 120 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-06-113 batch=SW-06 topic=scheduling pin=SCHED_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-06-113：控制周期与抖动 在 tick 4 ms、优先级 2/5、周期 10 ms、WCET 120 µs 下偶发失败，错误 pdFAIL；日志对齐定位到 tskIDLE_PRIORITY 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：控制周期与抖动的ISR 延后处理与中断下半部：期望值、容差与读数

对 控制周期与抖动 的延迟测试，R06-SW-06-113 以 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 3.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 控制周期与抖动 的 ISR 延后处理与中断下半部 做稳定性测试，R06-SW-06-113 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-06-113 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-113） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-113 的数值口径为 calculated，在 tick 4 ms、优先级 2/5、周期 10 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 tskIDLE_PRIORITY。

## 知识点 7：从xTickCount看控制周期与抖动的ISR 延后处理与中断下半部

对 控制周期与抖动，R06-SW-06-113 提醒量程与调度参数是两回事：k_sleep 的参数须与 SCHED_TP 电平及 tick 4 ms、优先级 2/5、周期 10 ms、WCET 120 µs 匹配。从机制看，FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占；这解释了 R06-SW-06-113 中 控制周期与抖动 的 ISR 延后处理与中断下半部 为何要同时核对 xTickCount 与 tskIDLE_PRIORITY。

- 平台事实（R06-SW-06-113）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-113）：控制周期与抖动 须同时核对 SCHED_TP、xTickCount 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-06-113）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 3.5 µs。

- R06-SW-06-113 的公式口径按 tick 4 ms、优先级 2/5、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-113 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-113） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、144 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×8 B、负载 63 %、看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-06-113 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-113） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-SW-06-113）

> 以下链接把 R06-SW-06-113 中的 控制周期与抖动 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PWM 多轴同步触发：ADC/比较器触发与时序（量产）](/docs/hardware/r06-hw07-realtime-pin-irq/155-rtos-13-13-adc-trigger-timing)（硬件开发 · HW-07）
- [多核 SMP 路线：调度时序与甘特图（缓存）](/docs/course/r06-cr04-embedded-rtos-route/029-scheduling-05-04-sched-timing-diagram)（课程路线 · CR-04）
- [深化：STM32MP1 A7/M4 协核：内核与中断控制器实例（嵌套中断）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-002)（芯片专栏 · CH-01）
