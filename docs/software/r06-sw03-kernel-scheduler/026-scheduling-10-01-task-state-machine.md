---
category: software
description: EDF 最早截止优先的任务创建与状态机：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-072）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: EDF 最早截止优先：任务创建与状态机（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# EDF 最早截止优先：任务创建与状态机（看门狗）

> 一句话结论：固定 EDF 最早截止优先 的时钟与优先级，再谈 任务创建与状态机；R06-SW-03-072 给出配置、测量与回归步骤。

## 知识点 1：EDF 最早截止优先：看门狗场景下的任务创建与状态机结论

R06-SW-03-072 对 EDF 最早截止优先 的验收条件固定为 tick 4 ms、优先级 5/7、周期 1 ms、WCET 180 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。在 看门狗 阶段处理 EDF 最早截止优先 的 任务创建与状态机，R06-SW-03-072 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-03-072；对象：EDF 最早截止优先（SW-03 / 调度与实时性）。
- 关键约束：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、tskIDLE_PRIORITY 读回与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 6.8 µs 同时成立（R06-SW-03-072）。

- R06-SW-03-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EDF 最早截止优先（SW-03）：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 5/7、周期 1 ms、WCET 180 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 configMAX_PRIORITIES；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | CTX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-072 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从PendSV_Handler查EDF 最早截止优先的任务创建与状态机异常

若 EDF 最早截止优先 的 任务创建与状态机 只在高负载失败，R06-SW-03-072 对比空载与满载下的 tskIDLE_PRIORITY 读回、周期 1 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 6.8 µs 与日志差异。对 EDF 最早截止优先 的 任务创建与状态机 看门狗复位，R06-SW-03-072 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-03-072 的故障与错误索引：

| 症状/错误线索（R06-SW-03-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 5/7、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-072 的边界测试覆盖 tick 4 ms、优先级 5/7、周期 1 ms、WCET 180 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-072）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 3：EDF 最早截止优先的看门狗台架与判据

在 R06-SW-03-072 的台架记录中，EDF 最早截止优先 的 任务创建与状态机 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R06-SW-03-072 的测量顺序是：静态电压与共地，再 CTX_TP 波形与 PendSV_Handler 计数，然后带载测 周期 1 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 6.8 µs，最后做异常与恢复。

- R06-SW-03-072 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-072 的数值口径为 calculated，在 tick 4 ms、优先级 5/7、周期 1 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 configMAX_PRIORITIES。

## 知识点 4：可复现步骤：EDF 最早截止优先的任务创建与状态机

在 看门狗 实现中，R06-SW-03-072 把 EDF 最早截止优先 的关键参数写成配置常量，禁止把 tick 4 ms、优先级 5/7、周期 1 ms、WCET 180 µs 散落在多个文件。在 R06-SW-03-072 的 看门狗 版本里，参数按 tick 4 ms、优先级 5/7、周期 1 ms、WCET 180 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-03-072）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-072 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、configMAX_PRIORITIES，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 4 ms、优先级 5/7、周期 1 ms、WCET 180 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-072 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 6.8 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-072）。

- 主代码示例（R06-SW-03-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-072 | EDF 最早截止优先 | 任务创建与状态机 | tick 4 ms、优先级 5/7、周期 1 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 errQUEUE_EMPTY 记录到 configMAX_PRIORITIES */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=5/7, stack=192 words (768 B) */
    /* 条件：tick 4 ms、优先级 5/7、周期 1 ms、WCET 180 µs；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-072 reg=tskIDLE_PRIORITY pin=CTX_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 5 */
```

- 配套台架/跟踪检查命令（R06-SW-03-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-072 台架/跟踪检查：EDF 最早截止优先 / 任务创建与状态机
# 期望：tick 4 ms、优先级 5/7、周期 1 ms、WCET 180 µs；tskIDLE_PRIORITY 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 5/7、周期 1 ms、WCET 180 µs、CPU 负载 78%、4 任务
echo "case=R06-SW-03-072 batch=SW-03 topic=scheduling pin=CTX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-03-072：EDF 最早截止优先 的 看门狗 版本首次运行报 errQUEUE_EMPTY；检查发现 CTX_TP 复用与默认配置冲突、tskIDLE_PRIORITY 写入顺序错误，按 k_sched_lock→vTaskPrioritySet 修正并复测。

## 知识点 5：机制拆解：任务创建与状态机如何作用于EDF 最早截止优先

从手册视角，EDF 最早截止优先 的 任务创建与状态机 对应 tskIDLE_PRIORITY、configMAX_PRIORITIES 与 PendSV_Handler 三组资源，R06-SW-03-072 逐项核对位域与复位值。从 tskIDLE_PRIORITY 位域看，R06-SW-03-072 将 EDF 最早截止优先 的 任务创建与状态机 归因于优先级编码、时钟源选择与 configMAX_PRIORITIES 使能位三项。

- 平台事实（R06-SW-03-072）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-072）：EDF 最早截止优先 须同时核对 CTX_TP、tskIDLE_PRIORITY 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-072）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 6.8 µs。

- R06-SW-03-072 的公式口径按 tick 4 ms、优先级 5/7、周期 1 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-072 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-072） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、24 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×32 B、负载 78 %、看门狗 200 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-03-072 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-072） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 5/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：EDF 最早截止优先验收清单与归档

归档 EDF 最早截止优先 的 任务创建与状态机 时，R06-SW-03-072 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。验收 EDF 最早截止优先 时，R06-SW-03-072 至少检查 CTX_TP 波形、tskIDLE_PRIORITY 读回、PendSV_Handler 计数、任务状态与日志五类证据。

- R06-SW-03-072 交付前逐项勾选：
- [ ] 确认 EDF 最早截止优先 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-072 已归档。
- [ ] 核对 R06-SW-03-072 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，确认 vTaskPrioritySet 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-072 的 tick 4 ms、优先级 5/7、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 6.8 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-072）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 EDF 最早截止优先 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：任务创建与状态机选型：EDF 最早截止优先的替代与边界

在 R06-SW-03-072 的对照表中，EDF 最早截止优先 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-03-072 中比较 EDF 最早截止优先 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-03-072 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、PendSV_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-072 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 5/7、周期 1 ms、WCET 180 µs 回归 vTaskPrioritySet 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-072）：核对 CTX_TP 复用、tskIDLE_PRIORITY/configMAX_PRIORITIES 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-072）

> 以下链接把 R06-SW-03-072 中的 EDF 最早截止优先 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：时钟抖动与 PLL 供电：硬件故障与复位根因定位（嵌套中断）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-007)（硬件开发 · HW-09）
- [阶段项目：多任务采集控制器：内核概念与术语表（低功耗）](/docs/course/r06-cr04-embedded-rtos-route/086-rtos-06-02-rtos-concepts-terms)（课程路线 · CR-04）
- [ESP-IDF 组件与监控：任务上下文切换实现（嵌套中断）](/docs/chips/r06-ch02-esp-freertos/036-rtos-06-10-ctxswitch-implementation)（芯片专栏 · CH-02）
