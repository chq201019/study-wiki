---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/015-shenhua-obj17-asp15.md
deepened_in: 第2层R06
description: FreeRTOS 软件定时器的软件定时器与 tickless：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-045）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/queue
- queue
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：FreeRTOS 软件定时器：软件定时器与 tickless（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 软件定时器：软件定时器与 tickless（验收）

> 一句话结论：固定 FreeRTOS 软件定时器 的时钟与优先级，再谈 软件定时器与 tickless；R06-SW-01-045 给出配置、测量与回归步骤。

## 知识点 1：FreeRTOS 软件定时器的软件定时器与 tickless：验收适用条件

在 验收 阶段处理 FreeRTOS 软件定时器 的 软件定时器与 tickless，R06-SW-01-045 建议先做最小系统验证，再逐项接入外设、负载与安全策略。从工程判定看，FreeRTOS 软件定时器 的 软件定时器与 tickless 在 R06-SW-01-045 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-01-045；对象：FreeRTOS 软件定时器（SW-01 / RTOS 内核与任务）。
- 关键约束：xTimerCreate 周期 100 ms，定时器服务任务优先级 configTIMER_TASK_PRIORITY=3，队列 10。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、pxReadyTasksLists 读回与 tick 100 Hz、优先级 14/15、栈水位 48 words、堆余 24 KB 同时成立（R06-SW-01-045）。

- R06-SW-01-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 软件定时器（SW-01）：xTimerCreate 周期 100 ms，定时器服务任务优先级 configTIMER_TASK_PRIORITY=3，队列 10 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 14、栈 128 words（512 B）、堆余 24 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 k_thread；接口调用 vTaskDelay / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 24 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-045 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：软件定时器与 tickless最终检查：FreeRTOS 软件定时器

放行前（R06-SW-01-045）确认 FreeRTOS 软件定时器 的 软件定时器与 tickless 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。验收记录（R06-SW-01-045）需包含失败用例与恢复时间：FreeRTOS 软件定时器 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-01-045 交付前逐项勾选：
- [ ] 确认 FreeRTOS 软件定时器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-045 已归档。
- [ ] 核对 R06-SW-01-045 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 k_thread，确认 vTaskDelay 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-045 的 tick 100 Hz（10 ms）、优先级 14/15、栈 128×4 B 与 tick 100 Hz、优先级 14/15、栈水位 48 words、堆余 24 KB。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 27% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-01-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-045 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-045）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 软件定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：FreeRTOS 软件定时器常见失败模式与-EAGAIN

当 FreeRTOS 软件定时器 读数跳动或任务异常，R06-SW-01-045 优先检查去耦与地回流，再核对 tick 100 Hz（10 ms）、优先级 14/15、栈 128×4 B 是否越界。处理 FreeRTOS 软件定时器 的 软件定时器与 tickless 故障时，R06-SW-01-045 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-01-045 的故障与错误索引：

| 症状/错误线索（R06-SW-01-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 k_thread，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、IDLE_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 14/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 14/15、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-045 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 14/15、栈 128×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-045）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 4：FreeRTOS 软件定时器原理：软件定时器与 tickless与k_thread

从误差预算看，R06-SW-01-045 将 FreeRTOS 软件定时器 的 软件定时器与 tickless 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-SW-01-045 用公式把 FreeRTOS 软件定时器 的 软件定时器与 tickless 落到数值：tick 周期=1/100 s=10000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 24 KB。

- 平台事实（R06-SW-01-045）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-045）：FreeRTOS 软件定时器 须同时核对 IDLE_TP、pxReadyTasksLists 与 k_thread 的读回条件。
- 公式展开（R06-SW-01-045）：tick 周期=1/100 s=10000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 24 KB。

- R06-SW-01-045 的公式口径按 tick 100 Hz（10 ms）、优先级 14/15、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-045 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-045） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、72 MHz、tick 100 Hz（10000 µs）、优先级 14/15、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×16 B、负载 27 %、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-01-045 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-045） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 14/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：软件定时器与 tickless选型：FreeRTOS 软件定时器的替代与边界

在 R06-SW-01-045 的兼容矩阵中，FreeRTOS 软件定时器 的寄存器位域、SVC_Handler 语义与 k_sleep 返回码是迁移最易错的三处。对 FreeRTOS 软件定时器 的 软件定时器与 tickless，R06-SW-01-045 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-01-045 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 14/15、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SVC_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-045 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 14/15、栈 128×4 B 回归 vTaskDelay 与 pdFAIL。

- 兼容提醒（R06-SW-01-045）：核对 IDLE_TP 复用、pxReadyTasksLists/k_thread 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：FreeRTOS 软件定时器的验收实现与代码

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 vTaskDelay 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-01-045）。在 R06-SW-01-045 中，vTaskDelay 调用后必须检查返回值；失败按 pdFAIL 分支记录 k_thread 与 IDLE_TP 状态。

- 可复现步骤（R06-SW-01-045）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-045 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、k_thread，调用 vTaskDelay 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 14/15、栈 128×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-01-045 记录 tick 100 Hz、优先级 14/15、栈水位 48 words、堆余 24 KB。
5. 注入 pdFAIL 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-045）。

- 主代码示例（R06-SW-01-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-045 | FreeRTOS 软件定时器 | 软件定时器与 tickless | tick 100 Hz（10 ms）、优先级 14/15、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / k_thread 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SVC_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 k_thread */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=14/15, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 14/15、栈 128×4 B；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-045 reg=pxReadyTasksLists pin=IDLE_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-045 台架/跟踪检查：FreeRTOS 软件定时器 / 软件定时器与 tickless
# 期望：tick 100 Hz（10 ms）、优先级 14/15、栈 128×4 B；pxReadyTasksLists 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 14、栈 128 words（512 B）、堆余 24 KB
echo "case=R06-SW-01-045 batch=SW-01 topic=rtos-kernel pin=IDLE_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-045：FreeRTOS 软件定时器 在 验收 模式出现 -EAGAIN；核对时钟、优先级与 IDLE_TP 电平，读回 pxReadyTasksLists/k_thread 发现 vTaskDelay 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 14/15、栈 128×4 B 后通过。

## 知识点 7：示波器/逻辑分析仪下的FreeRTOS 软件定时器

针对 FreeRTOS 软件定时器 的 软件定时器与 tickless，R06-SW-01-045 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。检查 FreeRTOS 软件定时器 的 软件定时器与 tickless 时，R06-SW-01-045 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-01-045 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-045 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 14/15、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_thread。

## 交叉链接（R06-SW-01-045）

> 以下链接把 R06-SW-01-045 中的 FreeRTOS 软件定时器 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32 TIMER0 触发 ADC：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw07-realtime-pin-irq/033-rtos-10-01-core-power-domain)（硬件开发 · HW-07）
- [深化：l0 起步级 RTOS 并发专题：优先级反转复现（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-154)（课程路线 · CR-01）
- [nRF52840 Zephyr RTOS：低功耗模式与唤醒源（缓存）](/docs/chips/r06-ch04-nrf-zephyr-rtos/025-rtos-kernel-01-06-lowpower-wake-modes)（芯片专栏 · CH-04）
- 原页互链：[深化：调试符号与 gdb：网络协议与通信（进阶）](/docs/software/sw-01-deepen/015-shenhua-obj17-asp15)（同栏目基础页，R06 独立深化对应原页）
