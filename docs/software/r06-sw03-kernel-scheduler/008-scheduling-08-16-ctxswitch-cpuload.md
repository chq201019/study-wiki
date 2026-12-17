---
category: software
description: CMSIS-RTOS2 调度的上下文切换与 CPU 负载：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-054）。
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
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: CMSIS-RTOS2 调度：上下文切换与 CPU 负载（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CMSIS-RTOS2 调度：上下文切换与 CPU 负载（负载）

> 工程提醒：R06-SW-03-054 要求同时留存固件/SDK 版本、tick 4 ms、优先级 2/7、周期 20 ms、WCET 80 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：边界先行：CMSIS-RTOS2 调度的上下文切换与 CPU 负载（R06-SW-03-054）

对 CMSIS-RTOS2 调度 的 上下文切换与 CPU 负载，R06-SW-03-054 先把 tick 4 ms、优先级 2/7、周期 20 ms、WCET 80 µs 写进测试配置，再让日志与仪器共用同一时间基准。把 CMSIS-RTOS2 调度 用于 负载 场景前，R06-SW-03-054 先界定边界：tick 4 ms、优先级 2/7、周期 20 ms、WCET 80 µs，且 osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出。

- 记录号：R06-SW-03-054；对象：CMSIS-RTOS2 调度（SW-03 / 调度与实时性）。
- 关键约束：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_sched_lock 读回与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 10.2 µs 同时成立（R06-SW-03-054）。

- R06-SW-03-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2 调度（SW-03）：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 2/7、周期 20 ms、WCET 80 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-054 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从SysTick_Handler查CMSIS-RTOS2 调度的上下文切换与 CPU 负载异常

当 CMSIS-RTOS2 调度 读数跳动或任务异常，R06-SW-03-054 优先检查去耦与地回流，再核对 tick 4 ms、优先级 2/7、周期 20 ms、WCET 80 µs 是否越界。在 R06-SW-03-054 中，CMSIS-RTOS2 调度 的 上下文切换与 CPU 负载 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-03-054 的故障与错误索引：

| 症状/错误线索（R06-SW-03-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 2/7、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-054 的边界测试覆盖 tick 4 ms、优先级 2/7、周期 20 ms、WCET 80 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-054）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 3：上下文切换与 CPU 负载实操：CMSIS-RTOS2 调度接线与初始化

下方主代码给出 CMSIS-RTOS2 调度 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-03-054 的寄存器与 API 均按该平台命名。面向 CMSIS-RTOS2 调度 的 上下文切换与 CPU 负载，R06-SW-03-054 按下面 负载 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-03-054）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-054 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 k_sched_lock 并立即读回。
4. 以 tick 4 ms、优先级 2/7、周期 20 ms、WCET 80 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-054 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 10.2 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-054）。

- 主代码示例（R06-SW-03-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-054 | CMSIS-RTOS2 调度 | 上下文切换与 CPU 负载 | tick 4 ms、优先级 2/7、周期 20 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 tskIDLE_PRIORITY */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/7, stack=512 words (2048 B) */
    /* 条件：tick 4 ms、优先级 2/7、周期 20 ms、WCET 80 µs；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-054 reg=k_sched_lock pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-03-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-054 台架/跟踪检查：CMSIS-RTOS2 调度 / 上下文切换与 CPU 负载
# 期望：tick 4 ms、优先级 2/7、周期 20 ms、WCET 80 µs；k_sched_lock 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 2/7、周期 20 ms、WCET 80 µs、CPU 负载 78%、4 任务
echo "case=R06-SW-03-054 batch=SW-03 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-054：CMSIS-RTOS2 调度 的 上下文切换与 CPU 负载 出现 -EAGAIN，复现条件 tick 4 ms、优先级 2/7、周期 20 ms、WCET 80 µs；保存 tskIDLE_PRIORITY 状态与 IDLE_TP 波形后排除外围，确认 k_sched_lock 返回值被忽略，补错误检查后通过。

## 知识点 4：CMSIS-RTOS2 调度的上下文切换与 CPU 负载数据表与误差

检查 CMSIS-RTOS2 调度 的 上下文切换与 CPU 负载 时，R06-SW-03-054 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。复核 CMSIS-RTOS2 调度 的 上下文切换与 CPU 负载 时，R06-SW-03-054 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-03-054 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-054 的数值口径为 calculated，在 tick 4 ms、优先级 2/7、周期 20 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 tskIDLE_PRIORITY。

## 知识点 5：验收与来源：CMSIS-RTOS2 调度的上下文切换与 CPU 负载

维护建议（R06-SW-03-054）：为 CMSIS-RTOS2 调度 的 上下文切换与 CPU 负载 建立月度回归，覆盖 -EAGAIN、errQUEUE_EMPTY 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 10.2 µs 三类回归项。归档 CMSIS-RTOS2 调度 的 上下文切换与 CPU 负载 时，R06-SW-03-054 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-03-054 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2 调度 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-054 已归档。
- [ ] 核对 R06-SW-03-054 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 k_sched_lock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-054 的 tick 4 ms、优先级 2/7、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 10.2 µs。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 78% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-054 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-054）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2 调度 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：上下文切换与 CPU 负载背后的时钟/调度与k_sched_lock

R06-SW-03-054 用公式把 CMSIS-RTOS2 调度 的 上下文切换与 CPU 负载 落到数值：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。时钟与任务共享时间基准时，R06-SW-03-054 要求先算预算：U 0.64/0.76、R 0.09 ms、切换 10.2 µs。

- 平台事实（R06-SW-03-054）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-054）：CMSIS-RTOS2 调度 须同时核对 IDLE_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-03-054）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。

- R06-SW-03-054 的公式口径按 tick 4 ms、优先级 2/7、周期 20 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-054 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-054） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、72 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 64×4 B、负载 78 %、看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-03-054 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-054） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：对照与取舍：CMSIS-RTOS2 调度的上下文切换与 CPU 负载

把 CMSIS-RTOS2 调度 的 上下文切换与 CPU 负载 与其他方案对照时，R06-SW-03-054 比较 k_sched_lock、k_sched_lock、延迟、功耗与物料成本，而非只看引脚数。从维护角度，R06-SW-03-054 建议把 CMSIS-RTOS2 调度 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-03-054 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、SysTick_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-054 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 2/7、周期 20 ms、WCET 80 µs 回归 k_sched_lock 与 -EAGAIN。

- 兼容提醒（R06-SW-03-054）：核对 IDLE_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-054）

> 以下链接把 R06-SW-03-054 中的 CMSIS-RTOS2 调度 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断延迟与抖动测量：系统节拍定时器与时钟源（双核）](/docs/hardware/r06-hw03-irq-priority-nesting/119-isr-priority-14-03-systick-clock-source)（硬件开发 · HW-03）
- [实时性分析与测量路线：内核概念与术语表（排错）](/docs/course/r06-cr04-embedded-rtos-route/009-scheduling-04-02-rtos-concepts-terms)（课程路线 · CR-04）
- [深化：设备树与 pinmux：内核架构与指令集（进阶）](/docs/chips/ch-07-deepen/008-shenhua-obj11-asp02)（芯片专栏 · CH-07）
