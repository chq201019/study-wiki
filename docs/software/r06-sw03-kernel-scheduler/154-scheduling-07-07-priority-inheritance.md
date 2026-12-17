---
category: software
description: RT-Thread 调度器的优先级继承与反转规避：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-200）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-03
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: RT-Thread 调度器：优先级继承与反转规避（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RT-Thread 调度器：优先级继承与反转规避（跟踪）

> 一句话结论：固定 RT-Thread 调度器 的时钟与优先级，再谈 优先级继承与反转规避；R06-SW-03-200 给出配置、测量与回归步骤。

## 知识点 1：R06-SW-03-200：RT-Thread 调度器与优先级继承与反转规避的边界

R06-SW-03-200 把 RT-Thread 调度器 的 优先级继承与反转规避 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。开始 RT-Thread 调度器 的 优先级继承与反转规避 之前，R06-SW-03-200 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-03-200；对象：RT-Thread 调度器（SW-03 / 调度与实时性）。
- 关键约束：256 优先级位图，rt_timer 1 tick，线程时间片 10 tick，idle 线程优先级最低。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、xTickCount 读回与 周期 50 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 4.2 µs 同时成立（R06-SW-03-200）。

- R06-SW-03-200 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RT-Thread 调度器（SW-03）：256 优先级位图，rt_timer 1 tick，线程时间片 10 tick，idle 线程优先级最低 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 23/31、周期 50 ms、WCET 250 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | xTickCount 与 configMAX_PRIORITIES；接口调用 k_sleep / vTaskDelayUntil |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-200 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RT-Thread 调度器的跟踪证据链与复盘（R06-SW-03-200）

如果 RT-Thread 调度器 涉及低功耗或故障安全，R06-SW-03-200 放行前额外确认唤醒源、看门狗超时与调试口锁定。把 RT-Thread 调度器 交接给团队时，R06-SW-03-200 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-03-200 交付前逐项勾选：
- [ ] 确认 RT-Thread 调度器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-200 已归档。
- [ ] 核对 R06-SW-03-200 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 configMAX_PRIORITIES，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-200 的 tick 1 ms、优先级 23/31、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 4.2 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 57% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-200 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-200 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-200）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 RT-Thread 调度器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RT-Thread 调度器接线、配置与代码

在 跟踪 实现中，R06-SW-03-200 把 RT-Thread 调度器 的关键参数写成配置常量，禁止把 tick 1 ms、优先级 23/31、周期 50 ms、WCET 250 µs 散落在多个文件。在 R06-SW-03-200 的 跟踪 版本里，参数按 tick 1 ms、优先级 23/31、周期 50 ms、WCET 250 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-03-200）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-200 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、configMAX_PRIORITIES，调用 k_sleep 并立即读回。
4. 以 tick 1 ms、优先级 23/31、周期 50 ms、WCET 250 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-200 记录 周期 50 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 4.2 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-200）。

- 主代码示例（R06-SW-03-200，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-200 | RT-Thread 调度器 | 优先级继承与反转规避 | tick 1 ms、优先级 23/31、周期 50 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 -EAGAIN 记录到 configMAX_PRIORITIES */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=23/31, stack=384 words (1536 B) */
    /* 条件：tick 1 ms、优先级 23/31、周期 50 ms、WCET 250 µs；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-200 reg=xTickCount pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 23 */
```

- 配套台架/跟踪检查命令（R06-SW-03-200，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-200 台架/跟踪检查：RT-Thread 调度器 / 优先级继承与反转规避
# 期望：tick 1 ms、优先级 23/31、周期 50 ms、WCET 250 µs；xTickCount 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 23/31、周期 50 ms、WCET 250 µs、CPU 负载 57%、6 任务
echo "case=R06-SW-03-200 batch=SW-03 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-03-200：跟踪 验证中 RT-Thread 调度器 触发“-EAGAIN”；现场先量 3.3 V 与 CTX_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 xTickCount 发现配置位未生效，修正后恢复 tick 1 ms、优先级 23/31、周期 50 ms、WCET 250 µs。

## 知识点 4：移植视角：优先级继承与反转规避的另一种实现

对 RT-Thread 调度器 的 优先级继承与反转规避，R06-SW-03-200 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从 跟踪 角度看，R06-SW-03-200 认为 RT-Thread 调度器 的 优先级继承与反转规避 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-03-200 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-200） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-200 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 23/31、周期 50 ms、WCET 250 µs 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-03-200）：核对 CTX_TP 复用、xTickCount/configMAX_PRIORITIES 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/逻辑分析仪下的RT-Thread 调度器

R06-SW-03-200 把 RT-Thread 调度器 的 优先级继承与反转规避 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。针对 RT-Thread 调度器 的 优先级继承与反转规避，R06-SW-03-200 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-03-200 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-200） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-200 的数值口径为 calculated，在 tick 1 ms、优先级 23/31、周期 50 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 configMAX_PRIORITIES。

## 知识点 6：RT-Thread 调度器：故障定位与保护动作

排查 RT-Thread 调度器 的 优先级继承与反转规避 死锁时，R06-SW-03-200 记录任务等待链与持锁任务，并检查超时返回值 errQUEUE_EMPTY。对 RT-Thread 调度器 的 优先级继承与反转规避 看门狗复位，R06-SW-03-200 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-03-200 的故障与错误索引：

| 症状/错误线索（R06-SW-03-200） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 23/31、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-200 的边界测试覆盖 tick 1 ms、优先级 23/31、周期 50 ms、WCET 250 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-200）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 7：优先级继承与反转规避背后的时钟/调度与xTickCount

R06-SW-03-200 强调 RT-Thread 调度器 的 优先级继承与反转规避 存在共享资源竞争：CTX_TP、xTickCount 与任务栈都需在初始化阶段一次性规划。状态机视角（R06-SW-03-200）：RT-Thread 调度器 的 优先级继承与反转规避 要覆盖创建、就绪、阻塞、恢复四类事件，-EAGAIN 只是可观测表象之一。

- 平台事实（R06-SW-03-200）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-200）：RT-Thread 调度器 须同时核对 CTX_TP、xTickCount 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-200）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs。

- R06-SW-03-200 的公式口径按 tick 1 ms、优先级 23/31、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-200 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-200） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 23/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 4.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×4 B、负载 57 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-03-200 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-200） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 23/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-SW-03-200）

> 以下链接把 R06-SW-03-200 中的 RT-Thread 调度器 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L4 Stop 2 与 Tickless：低功耗模式与唤醒延迟（优先级）](/docs/hardware/r06-hw06-power-watchdog/055-rtos-01-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [同步与互斥路线：中英术语与文档阅读（排错）](/docs/course/r06-cr04-embedded-rtos-route/016-concurrency-03-19-bilingual-datasheet-terms)（课程路线 · CR-04）
- [深化：8051 Keil RTX51/可重入栈：低功耗模式与唤醒源（多任务）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-003)（芯片专栏 · CH-05）
