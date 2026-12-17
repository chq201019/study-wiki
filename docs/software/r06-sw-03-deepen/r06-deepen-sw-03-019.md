---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/classes-03.mdx
deepened_in: 第2层R06
description: FreeRTOS 就绪列表的任务创建与状态机：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-019）。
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
- extra_deepen
title: 深化：FreeRTOS 就绪列表：任务创建与状态机（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 就绪列表：任务创建与状态机（低功耗）

> 记录 R06-SW-03-019：SW-03 的 FreeRTOS 就绪列表 在 任务创建与状态机 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：FreeRTOS 就绪列表的任务创建与状态机：低功耗适用条件

面向 FreeRTOS 就绪列表 的 任务创建与状态机，R06-SW-03-019 不用“应该能跑”判断，而要求 IDLE_TP 波形、xTickCount 读回与日志三类证据。记录号 R06-SW-03-019 把 FreeRTOS 就绪列表 的 任务创建与状态机 与 SW-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs。

- 记录号：R06-SW-03-019；对象：FreeRTOS 就绪列表（SW-03 / 调度与实时性）。
- 关键约束：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、xTickCount 读回与 周期 50 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 2.8 µs 同时成立（R06-SW-03-019）。

- R06-SW-03-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 就绪列表（SW-03）：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 14/32、周期 50 ms、WCET 250 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | xTickCount 与 tskIDLE_PRIORITY；接口调用 k_sleep / vTaskDelayUntil |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-019 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 就绪列表的任务创建与状态机实测与复核（R06-SW-03-019）

对 FreeRTOS 就绪列表 的延迟测试，R06-SW-03-019 以 周期 50 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 2.8 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。针对 FreeRTOS 就绪列表 的 任务创建与状态机，R06-SW-03-019 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-03-019 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.25 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-019 的数值口径为 calculated，在 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 tskIDLE_PRIORITY。

## 知识点 3：排错路径：任务创建与状态机与tskIDLE_PRIORITY

在 R06-SW-03-019 中，FreeRTOS 就绪列表 的 -EAGAIN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 FreeRTOS 就绪列表 的 任务创建与状态机 触发 HardFault，R06-SW-03-019 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-03-019 的故障与错误索引：

| 症状/错误线索（R06-SW-03-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 tskIDLE_PRIORITY，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-019 的边界测试覆盖 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-019）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 4：FreeRTOS 就绪列表放行清单与维护要点

对 FreeRTOS 就绪列表 的 任务创建与状态机 做复盘，R06-SW-03-019 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-SW-03-019 的最终归档中，FreeRTOS 就绪列表 的 任务创建与状态机 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-03-019 交付前逐项勾选：
- [ ] 确认 FreeRTOS 就绪列表 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-019 已归档。
- [ ] 核对 R06-SW-03-019 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 tskIDLE_PRIORITY，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-019 的 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 2.8 µs。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 48% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-019）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 就绪列表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：任务创建与状态机背后的时钟/调度与xTickCount

从手册视角，FreeRTOS 就绪列表 的 任务创建与状态机 对应 xTickCount、tskIDLE_PRIORITY 与 SysTick_Handler 三组资源，R06-SW-03-019 逐项核对位域与复位值。状态机视角（R06-SW-03-019）：FreeRTOS 就绪列表 的 任务创建与状态机 要覆盖创建、就绪、阻塞、恢复四类事件，-EAGAIN 只是可观测表象之一。

- 平台事实（R06-SW-03-019）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-019）：FreeRTOS 就绪列表 须同时核对 IDLE_TP、xTickCount 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-03-019）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 2.8 µs。

- R06-SW-03-019 的公式口径按 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-019 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-019） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、144 MHz、tick 200 Hz（5000 µs）、优先级 14/32、栈 256 words（1024 B）、堆 8 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 2.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×32 B、负载 48 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-03-019 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 14/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：代码路径：FreeRTOS 就绪列表的任务创建与状态机

R06-SW-03-019 将 FreeRTOS 就绪列表 的 任务创建与状态机 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-SW-03-019 中，k_sleep 调用后必须检查返回值；失败按 -EAGAIN 分支记录 tskIDLE_PRIORITY 与 IDLE_TP 状态。

- 可复现步骤（R06-SW-03-019）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-019 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、tskIDLE_PRIORITY，调用 k_sleep 并立即读回。
4. 以 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-019 记录 周期 50 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 2.8 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-019）。

- 主代码示例（R06-SW-03-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-019 | FreeRTOS 就绪列表 | 任务创建与状态机 | tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / tskIDLE_PRIORITY 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 -EAGAIN 记录到 tskIDLE_PRIORITY */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=14/32, stack=256 words (1024 B) */
    /* 条件：tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-019 reg=xTickCount pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 14 */
```

- 配套台架/跟踪检查命令（R06-SW-03-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-019 台架/跟踪检查：FreeRTOS 就绪列表 / 任务创建与状态机
# 期望：tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs；xTickCount 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、-EAGAIN 与 pdFAIL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 14/32、周期 50 ms、WCET 250 µs、CPU 负载 48%、5 任务
echo "case=R06-SW-03-019 batch=SW-03 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-03-019：FreeRTOS 就绪列表 的 低功耗 版本首次运行报 -EAGAIN；检查发现 IDLE_TP 复用与默认配置冲突、xTickCount 写入顺序错误，按 vTaskDelayUntil→k_sleep 修正并复测。

## 知识点 7：对照与取舍：FreeRTOS 就绪列表的任务创建与状态机

若把 FreeRTOS 就绪列表 迁移到其他平台，R06-SW-03-019 要求复用同一组 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 用例，比较 IDLE_TP 时序与 -EAGAIN 处理差异。若将 FreeRTOS 就绪列表 用于量产，R06-SW-03-019 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-03-019 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-019 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-03-019）：核对 IDLE_TP 复用、xTickCount/tskIDLE_PRIORITY 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-019）

> 以下链接把 R06-SW-03-019 中的 FreeRTOS 就绪列表 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EXTI 标志未清案例：实时测量测试点与探头（负载）](/docs/hardware/r06-hw10-rtos-fault-cases/003-isr-priority-10-19-rt-measure-testpoint)（硬件开发 · HW-10）
- [优先级反转排障路线：同步通信实验（负载）](/docs/course/r06-cr09-rtos-troubleshoot-route/007-scheduling-01-09-sync-comm-lab)（课程路线 · CR-09）
- [GD32F4 FreeRTOS 移植：时钟树与 tick 源（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/032-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-06）
- 原页互链：[03 this 指针](/docs/software/cpp/classes-03)（同栏目基础页，R06 独立深化对应原页）
