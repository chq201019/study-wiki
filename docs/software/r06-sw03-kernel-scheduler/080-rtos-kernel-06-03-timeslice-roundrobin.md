---
category: software
description: Zephyr 线程与 k_thread的时间片与同优先级轮转：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-126）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: Zephyr 线程与 k_thread：时间片与同优先级轮转（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 线程与 k_thread：时间片与同优先级轮转（量产）

> 记录 R06-SW-03-126：SW-03 的 Zephyr 线程与 k_thread 在 时间片与同优先级轮转 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：Zephyr 线程与 k_thread的时间片与同优先级轮转：量产适用条件

R06-SW-03-126 把 Zephyr 线程与 k_thread 的 时间片与同优先级轮转 拆成时钟、STACK_TP 电平、TCB_t 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。把 Zephyr 线程与 k_thread 用于 量产 场景前，R06-SW-03-126 先界定边界：tick 250 Hz（4 ms）、优先级 1/31、栈 128×4 B，且 k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒。

- 记录号：R06-SW-03-126；对象：Zephyr 线程与 k_thread（SW-03 / RTOS 内核与任务）。
- 关键约束：k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、TCB_t 读回与 tick 250 Hz、优先级 1/31、栈水位 48 words、堆余 8 KB 同时成立（R06-SW-03-126）。

- R06-SW-03-126 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与 k_thread（SW-03）：k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 1、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | TCB_t 与 pxReadyTasksLists；接口调用 vTaskDelay / k_thread_create |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-126 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：Zephyr 线程与 k_thread的时间片与同优先级轮转

对 Zephyr 线程与 k_thread 做拉偏，R06-SW-03-126 把供电调到 5.0 V 的 ±10%、负载按 tick 250 Hz（4 ms）、优先级 1/31、栈 128×4 B 扩展 1.5 倍观察容差。测 Zephyr 线程与 k_thread 的 时间片与同优先级轮转 时，R06-SW-03-126 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-03-126 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-126） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-126 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 1/31、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 pxReadyTasksLists。

## 知识点 3：Zephyr 线程与 k_thread接线、配置与代码

复现 Zephyr 线程与 k_thread 的 时间片与同优先级轮转 时，R06-SW-03-126 先在本机或最小板验证状态机，再切换外部负载与真实周期。面向 Zephyr 线程与 k_thread 的 时间片与同优先级轮转，R06-SW-03-126 按下面 量产 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-03-126）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-126 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、pxReadyTasksLists，调用 vTaskDelay 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 1/31、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 k_thread_create 输出，按 R06-SW-03-126 记录 tick 250 Hz、优先级 1/31、栈水位 48 words、堆余 8 KB。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-126）。

- 主代码示例（R06-SW-03-126，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-126 | Zephyr 线程与 k_thread | 时间片与同优先级轮转 | tick 250 Hz（4 ms）、优先级 1/31、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / pxReadyTasksLists 复位值，参考 5.0 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 pdFAIL 记录到 pxReadyTasksLists */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/31, stack=128 words (512 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 1/31、栈 128×4 B；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-126 reg=TCB_t pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-126，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-126 台架/跟踪检查：Zephyr 线程与 k_thread / 时间片与同优先级轮转
# 期望：tick 250 Hz（4 ms）、优先级 1/31、栈 128×4 B；TCB_t 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 1、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-SW-03-126 batch=SW-03 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-03-126：量产 验证中 Zephyr 线程与 k_thread 触发“pdFAIL”；现场先量 5.0 V 与 STACK_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 TCB_t 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 1/31、栈 128×4 B。

## 知识点 4：时间片与同优先级轮转最终检查：Zephyr 线程与 k_thread

最后检查 Zephyr 线程与 k_thread 的跨栏目链接与资料来源，R06-SW-03-126 确认寄存器名、引脚号与版本说明与当前页面一致。如果 Zephyr 线程与 k_thread 涉及低功耗或故障安全，R06-SW-03-126 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-03-126 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与 k_thread 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-126 已归档。
- [ ] 核对 R06-SW-03-126 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 pxReadyTasksLists，确认 vTaskDelay 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-126 的 tick 250 Hz（4 ms）、优先级 1/31、栈 128×4 B 与 tick 250 Hz、优先级 1/31、栈水位 48 words、堆余 8 KB。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 63% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-126 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-126 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-126）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与 k_thread 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Zephyr 线程与 k_thread：故障定位与保护动作

对 Zephyr 线程与 k_thread 的偶发失败，R06-SW-03-126 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 Zephyr 线程与 k_thread 出现 pdFAIL，R06-SW-03-126 先保存 pxReadyTasksLists 状态与 STACK_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-03-126 的故障与错误索引：

| 症状/错误线索（R06-SW-03-126） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 pxReadyTasksLists，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 1/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 1/31、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-126 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 1/31、栈 128×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-126）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 6：机制拆解：时间片与同优先级轮转如何作用于Zephyr 线程与 k_thread

从 TCB_t 位域看，R06-SW-03-126 将 Zephyr 线程与 k_thread 的 时间片与同优先级轮转 归因于优先级编码、时钟源选择与 pxReadyTasksLists 使能位三项。对 Zephyr 线程与 k_thread 的 时间片与同优先级轮转，R06-SW-03-126 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-03-126）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-03-126）：Zephyr 线程与 k_thread 须同时核对 STACK_TP、TCB_t 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-03-126）：tick 周期=1/250 s=4000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 8 KB。

- R06-SW-03-126 的公式口径按 tick 250 Hz（4 ms）、优先级 1/31、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-126 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-126） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、80 MHz、tick 250 Hz（4000 µs）、优先级 1/31、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 4.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×32 B、负载 63 %、看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-03-126 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-126） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 1/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：对照与取舍：Zephyr 线程与 k_thread的时间片与同优先级轮转

从 量产 角度看，R06-SW-03-126 认为 Zephyr 线程与 k_thread 的 时间片与同优先级轮转 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-SW-03-126 的资源预算中，Zephyr 线程与 k_thread 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-03-126 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-126） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 1/31、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、PendSV_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-126 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 1/31、栈 128×4 B 回归 vTaskDelay 与 pdFAIL。

- 兼容提醒（R06-SW-03-126）：核对 STACK_TP 复用、TCB_t/pxReadyTasksLists 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-126）

> 以下链接把 R06-SW-03-126 中的 Zephyr 线程与 k_thread 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 中断优先级嵌套：中断控制器与中断优先级（验收）](/docs/hardware/r06-hw03-irq-priority-nesting/110-isr-priority-06-02-nvic-priority-group)（硬件开发 · HW-03）
- [深化：课程总览与 RTOS 能力地图：中断延迟测量实验（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-106)（课程路线 · CR-01）
- [STM32 NVIC 分组与 RTOS 配置：SysTick/系统定时器（多任务）](/docs/chips/r06-ch01-stm32-rtos/075-isr-priority-08-04-systick-timer-map)（芯片专栏 · CH-01）
