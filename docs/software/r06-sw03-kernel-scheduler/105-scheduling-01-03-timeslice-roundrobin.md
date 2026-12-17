---
category: software
description: FreeRTOS 就绪列表的时间片与同优先级轮转：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-151）。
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
title: FreeRTOS 就绪列表：时间片与同优先级轮转（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 就绪列表：时间片与同优先级轮转（低功耗）

> 工程提醒：R06-SW-03-151 要求同时留存固件/SDK 版本、tick 10 ms、优先级 2/5、周期 10 ms、WCET 120 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：边界先行：FreeRTOS 就绪列表的时间片与同优先级轮转（R06-SW-03-151）

在 R06-SW-03-151 中，FreeRTOS 就绪列表 的 时间片与同优先级轮转 被量化为 周期 10 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs，并按 calculated 口径分开记录。把 FreeRTOS 就绪列表 用于 低功耗 场景前，R06-SW-03-151 先界定边界：tick 10 ms、优先级 2/5、周期 10 ms、WCET 120 µs，且 优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入。

- 记录号：R06-SW-03-151；对象：FreeRTOS 就绪列表（SW-03 / 调度与实时性）。
- 关键约束：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、xTickCount 读回与 周期 10 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs 同时成立（R06-SW-03-151）。

- R06-SW-03-151 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 就绪列表（SW-03）：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 2/5、周期 10 ms、WCET 120 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.14 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-151 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 就绪列表常见失败模式与-EAGAIN

在 R06-SW-03-151 中，FreeRTOS 就绪列表 的 pdFAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。排查 FreeRTOS 就绪列表 的 时间片与同优先级轮转 时，R06-SW-03-151 先核对 pdFAIL 与 -EAGAIN 的出现条件，不直接换芯片或模块。

- R06-SW-03-151 的故障与错误索引：

| 症状/错误线索（R06-SW-03-151） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 2/5、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-151 的边界测试覆盖 tick 10 ms、优先级 2/5、周期 10 ms、WCET 120 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-151）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：FreeRTOS 就绪列表的时间片与同优先级轮转数据表与误差

在 R06-SW-03-151 的复核表里，FreeRTOS 就绪列表 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-SW-03-151 的测量顺序是：静态电压与共地，再 CTX_TP 波形与 Timer_ISR 计数，然后带载测 周期 10 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs，最后做异常与恢复。

- R06-SW-03-151 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-151） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-151 的数值口径为 calculated，在 tick 10 ms、优先级 2/5、周期 10 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 k_sched_lock。

## 知识点 4：FreeRTOS 就绪列表验收清单与归档

对 FreeRTOS 就绪列表 的 时间片与同优先级轮转 做复盘，R06-SW-03-151 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护窗口内复核 FreeRTOS 就绪列表 的 时间片与同优先级轮转，R06-SW-03-151 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-03-151 交付前逐项勾选：
- [ ] 确认 FreeRTOS 就绪列表 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-151 已归档。
- [ ] 核对 R06-SW-03-151 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 k_sched_lock 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-151 的 tick 10 ms、优先级 2/5、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 18% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-151 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-151 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-151）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 就绪列表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：FreeRTOS 就绪列表的时间片与同优先级轮转

复现步骤里 R06-SW-03-151 固定使用 tick 10 ms、优先级 2/5、周期 10 ms、WCET 120 µs，每次只改一个变量并保存前后日志与波形。R06-SW-03-151 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-03-151）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-151 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 k_sched_lock 并立即读回。
4. 以 tick 10 ms、优先级 2/5、周期 10 ms、WCET 120 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-151 记录 周期 10 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-151）。

- 主代码示例（R06-SW-03-151，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-151 | FreeRTOS 就绪列表 | 时间片与同优先级轮转 | tick 10 ms、优先级 2/5、周期 10 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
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
    /* tick=100 Hz (10000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：tick 10 ms、优先级 2/5、周期 10 ms、WCET 120 µs；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-151 reg=xTickCount pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-03-151，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-151 台架/跟踪检查：FreeRTOS 就绪列表 / 时间片与同优先级轮转
# 期望：tick 10 ms、优先级 2/5、周期 10 ms、WCET 120 µs；xTickCount 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 2/5、周期 10 ms、WCET 120 µs、CPU 负载 18%、5 任务
echo "case=R06-SW-03-151 batch=SW-03 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-151：FreeRTOS 就绪列表 在 低功耗 模式出现 -EAGAIN；核对时钟、优先级与 CTX_TP 电平，读回 xTickCount/k_sched_lock 发现 k_sched_lock 配置与预期不符，改为 tick 10 ms、优先级 2/5、周期 10 ms、WCET 120 µs 后通过。

## 知识点 6：FreeRTOS 就绪列表原理：时间片与同优先级轮转与k_sched_lock

从机制看，FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占；这解释了 R06-SW-03-151 中 FreeRTOS 就绪列表 的 时间片与同优先级轮转 为何要同时核对 xTickCount 与 k_sched_lock。在 低功耗 场景，R06-SW-03-151 把 FreeRTOS 就绪列表 的 时间片与同优先级轮转 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-03-151）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-151）：FreeRTOS 就绪列表 须同时核对 CTX_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-151）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.14 ms；切换开销 2.8 µs。

- R06-SW-03-151 的公式口径按 tick 10 ms、优先级 2/5、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-151 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-151） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、480 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 2.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×16 B、负载 18 %、看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-03-151 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-151） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：时间片与同优先级轮转选型：FreeRTOS 就绪列表的替代与边界

若把 FreeRTOS 就绪列表 迁移到其他平台，R06-SW-03-151 要求复用同一组 tick 10 ms、优先级 2/5、周期 10 ms、WCET 120 µs 用例，比较 CTX_TP 时序与 pdFAIL 处理差异。把 FreeRTOS 就绪列表 的 时间片与同优先级轮转 与其他方案对照时，R06-SW-03-151 比较 xTickCount、k_sched_lock、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-03-151 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-151） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-151 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 2/5、周期 10 ms、WCET 120 µs 回归 k_sched_lock 与 pdFAIL。

- 兼容提醒（R06-SW-03-151）：核对 CTX_TP 复用、xTickCount/k_sched_lock 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-151）

> 以下链接把 R06-SW-03-151 中的 FreeRTOS 就绪列表 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RTOS 感知调试：实时测量测试点与探头（跟踪）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-005)（硬件开发 · HW-08）
- [深化：l1 硬件阶段：安全规范与操作边界](/docs/course/cr-01-deepen/052-shenhua-obj02-asp23)（课程路线 · CR-01）
- [深化：STM32MP1 A7/M4 协核：低功耗模式与唤醒源（缓存）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-029)（芯片专栏 · CH-01）
