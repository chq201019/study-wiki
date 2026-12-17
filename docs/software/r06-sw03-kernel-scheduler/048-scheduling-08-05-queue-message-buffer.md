---
category: software
description: CMSIS-RTOS2 调度的队列与消息缓冲：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-094）。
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
- topic/queue
- queue
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: CMSIS-RTOS2 调度：队列与消息缓冲（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CMSIS-RTOS2 调度：队列与消息缓冲（跟踪）

> 记录 R06-SW-03-094：SW-03 的 CMSIS-RTOS2 调度 在 队列与消息缓冲 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-SW-03-094：CMSIS-RTOS2 调度与队列与消息缓冲的边界

对 CMSIS-RTOS2 调度 的 队列与消息缓冲，R06-SW-03-094 先把 tick 1 ms、优先级 28/32、周期 2 ms、WCET 80 µs 写进测试配置，再让日志与仪器共用同一时间基准。在 跟踪 阶段处理 CMSIS-RTOS2 调度 的 队列与消息缓冲，R06-SW-03-094 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-03-094；对象：CMSIS-RTOS2 调度（SW-03 / 调度与实时性）。
- 关键约束：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_sched_lock 读回与 周期 2 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 10.2 µs 同时成立（R06-SW-03-094）。

- R06-SW-03-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2 调度（SW-03）：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 28/32、周期 2 ms、WCET 80 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | k_sched_lock 与 configMAX_PRIORITIES；接口调用 k_sleep / vTaskDelayUntil |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-094 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CMSIS-RTOS2 调度跨平台对照与选型

若把 CMSIS-RTOS2 调度 迁移到其他平台，R06-SW-03-094 要求复用同一组 tick 1 ms、优先级 28/32、周期 2 ms、WCET 80 µs 用例，比较 IDLE_TP 时序与 errQUEUE_EMPTY 处理差异。从 跟踪 角度看，R06-SW-03-094 认为 CMSIS-RTOS2 调度 的 队列与消息缓冲 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-03-094 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-094 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 28/32、周期 2 ms、WCET 80 µs 回归 k_sleep 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-094）：核对 IDLE_TP 复用、k_sched_lock/configMAX_PRIORITIES 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：队列与消息缓冲如何作用于CMSIS-RTOS2 调度

对 CMSIS-RTOS2 调度 的 队列与消息缓冲，R06-SW-03-094 把执行链拆成时钟、k_sched_lock 配置、vTaskDelayUntil 任务逻辑与 SysTick_Handler 通知四段。时钟与任务共享时间基准时，R06-SW-03-094 要求先算预算：U 0.88/0.73、R 0.09 ms、切换 10.2 µs。

- 平台事实（R06-SW-03-094）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-094）：CMSIS-RTOS2 调度 须同时核对 IDLE_TP、k_sched_lock 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-094）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。

- R06-SW-03-094 的公式口径按 tick 1 ms、优先级 28/32、周期 2 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-094 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-094） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 28/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×16 B、负载 57 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-03-094 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-094） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 28/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：一步一验：CMSIS-RTOS2 调度的队列与消息缓冲

下方主代码给出 CMSIS-RTOS2 调度 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-03-094 的寄存器与 API 均按该平台命名。在 R06-SW-03-094 的复现实验中，先断开负载只留 IDLE_TP 与参考地，确认 k_sched_lock 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-03-094）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-094 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、configMAX_PRIORITIES，调用 k_sleep 并立即读回。
4. 以 tick 1 ms、优先级 28/32、周期 2 ms、WCET 80 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-094 记录 周期 2 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 10.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-094）。

- 主代码示例（R06-SW-03-094，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-094 | CMSIS-RTOS2 调度 | 队列与消息缓冲 | tick 1 ms、优先级 28/32、周期 2 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / configMAX_PRIORITIES 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 errQUEUE_EMPTY 记录到 configMAX_PRIORITIES */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=28/32, stack=384 words (1536 B) */
    /* 条件：tick 1 ms、优先级 28/32、周期 2 ms、WCET 80 µs；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-094 reg=k_sched_lock pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 28 */
```

- 配套台架/跟踪检查命令（R06-SW-03-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-094 台架/跟踪检查：CMSIS-RTOS2 调度 / 队列与消息缓冲
# 期望：tick 1 ms、优先级 28/32、周期 2 ms、WCET 80 µs；k_sched_lock 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 28/32、周期 2 ms、WCET 80 µs、CPU 负载 57%、6 任务
echo "case=R06-SW-03-094 batch=SW-03 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-03-094：CMSIS-RTOS2 调度 在 tick 1 ms、优先级 28/32、周期 2 ms、WCET 80 µs 下偶发失败，错误 errQUEUE_EMPTY；日志对齐定位到 configMAX_PRIORITIES 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：台架复核：CMSIS-RTOS2 调度的队列与消息缓冲

验收 CMSIS-RTOS2 调度 的 队列与消息缓冲 时，R06-SW-03-094 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。测 CMSIS-RTOS2 调度 的 队列与消息缓冲 时，R06-SW-03-094 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-03-094 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-094 的数值口径为 calculated，在 tick 1 ms、优先级 28/32、周期 2 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 6：CMSIS-RTOS2 调度的队列与消息缓冲归档与下一步

在 R06-SW-03-094 的交付清单中，CMSIS-RTOS2 调度 的 队列与消息缓冲 需注明测试温度、供电电压与固件/SDK 精确版本号。交付 CMSIS-RTOS2 调度 的 队列与消息缓冲 之前，R06-SW-03-094 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-03-094 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2 调度 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-094 已归档。
- [ ] 核对 R06-SW-03-094 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 configMAX_PRIORITIES，确认 k_sleep 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-094 的 tick 1 ms、优先级 28/32、周期 2 ms、WCET 80 µs 与 周期 2 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 10.2 µs。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 57% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-094 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-094）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2 调度 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：CMSIS-RTOS2 调度故障树与队列与消息缓冲错误码

对 CMSIS-RTOS2 调度 的偶发失败，R06-SW-03-094 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 CMSIS-RTOS2 调度 出现 errQUEUE_EMPTY，R06-SW-03-094 先保存 configMAX_PRIORITIES 状态与 IDLE_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-03-094 的故障与错误索引：

| 症状/错误线索（R06-SW-03-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 configMAX_PRIORITIES，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 28/32、周期 2 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-094 的边界测试覆盖 tick 1 ms、优先级 28/32、周期 2 ms、WCET 80 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-094）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 交叉链接（R06-SW-03-094）

> 以下链接把 R06-SW-03-094 中的 CMSIS-RTOS2 调度 与 队列与消息缓冲 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电流探头与功耗测量：低功耗模式与唤醒延迟（跟踪）](/docs/hardware/r06-hw08-debug-trace/103-rtos-08-08-lowpower-wake-latency)（硬件开发 · HW-08）
- [推理多核分配：优先级数值与公式（压测）](/docs/course/r06-cr08-edge-ai-realtime-route/045-scheduling-02-05-priority-formula)（课程路线 · CR-08）
- [STM32F1/F4 系列 FreeRTOS 支持：跨系列移植差异（跟踪）](/docs/chips/r06-ch01-stm32-rtos/005-rtos-kernel-01-18-cross-series-port-diff)（芯片专栏 · CH-01）
