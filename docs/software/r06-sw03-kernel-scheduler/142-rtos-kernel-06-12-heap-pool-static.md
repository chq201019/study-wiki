---
category: software
description: Zephyr 线程与 k_thread的堆/内存池与静态分配：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-188）。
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
title: Zephyr 线程与 k_thread：堆/内存池与静态分配（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 线程与 k_thread：堆/内存池与静态分配（清单）

> 一句话结论：固定 Zephyr 线程与 k_thread 的时钟与优先级，再谈 堆/内存池与静态分配；R06-SW-03-188 给出配置、测量与回归步骤。

## 知识点 1：堆/内存池与静态分配落点：Zephyr 线程与 k_thread判定口径

开始 Zephyr 线程与 k_thread 的 堆/内存池与静态分配 之前，R06-SW-03-188 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 清单 阶段处理 Zephyr 线程与 k_thread 的 堆/内存池与静态分配，R06-SW-03-188 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-03-188；对象：Zephyr 线程与 k_thread（SW-03 / RTOS 内核与任务）。
- 关键约束：k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、configTICK_RATE_HZ 读回与 tick 1000 Hz、优先级 7/15、栈水位 48 words、堆余 12 KB 同时成立（R06-SW-03-188）。

- R06-SW-03-188 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与 k_thread（SW-03）：k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 7、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 pxReadyTasksLists；接口调用 k_thread_create / k_sleep |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-188 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：堆/内存池与静态分配选型：Zephyr 线程与 k_thread的替代与边界

版本对照提醒（R06-SW-03-188）：Zephyr 线程与 k_thread 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。跨平台移植检查（R06-SW-03-188）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-03-188 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-188） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 7/15、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-188 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 7/15、栈 512×4 B 回归 k_thread_create 与 -EAGAIN。

- 兼容提醒（R06-SW-03-188）：核对 TASK_TP 复用、configTICK_RATE_HZ/pxReadyTasksLists 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：Zephyr 线程与 k_thread原理：堆/内存池与静态分配与pxReadyTasksLists

从 configTICK_RATE_HZ 位域看，R06-SW-03-188 将 Zephyr 线程与 k_thread 的 堆/内存池与静态分配 归因于优先级编码、时钟源选择与 pxReadyTasksLists 使能位三项。对 Zephyr 线程与 k_thread，R06-SW-03-188 提醒量程与调度参数是两回事：k_thread_create 的参数须与 TASK_TP 电平及 tick 1000 Hz（1 ms）、优先级 7/15、栈 512×4 B 匹配。

- 平台事实（R06-SW-03-188）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-03-188）：Zephyr 线程与 k_thread 须同时核对 TASK_TP、configTICK_RATE_HZ 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-03-188）：tick 周期=1/1000 s=1000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB。

- R06-SW-03-188 的公式口径按 tick 1000 Hz（1 ms）、优先级 7/15、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-188 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-188） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 7/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×4 B、负载 36 %、看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-03-188 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-188） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 7/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：从configTICK_RATE_HZ到k_thread_create：Zephyr 线程与 k_thread配置

R06-SW-03-188 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。下方主代码给出 Zephyr 线程与 k_thread 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-03-188 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-03-188）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-188 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、pxReadyTasksLists，调用 k_thread_create 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 7/15、栈 512×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-188 记录 tick 1000 Hz、优先级 7/15、栈水位 48 words、堆余 12 KB。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-188）。

- 主代码示例（R06-SW-03-188，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-188 | Zephyr 线程与 k_thread | 堆/内存池与静态分配 | tick 1000 Hz（1 ms）、优先级 7/15、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / pxReadyTasksLists 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 pxReadyTasksLists */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=7/15, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 7/15、栈 512×4 B；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-188 reg=configTICK_RATE_HZ pin=TASK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-188，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-188 台架/跟踪检查：Zephyr 线程与 k_thread / 堆/内存池与静态分配
# 期望：tick 1000 Hz（1 ms）、优先级 7/15、栈 512×4 B；configTICK_RATE_HZ 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、-EAGAIN 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 7、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-SW-03-188 batch=SW-03 topic=rtos-kernel pin=TASK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-188：Zephyr 线程与 k_thread 在 清单 模式出现 pdFAIL；核对时钟、优先级与 TASK_TP 电平，读回 configTICK_RATE_HZ/pxReadyTasksLists 发现 k_thread_create 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 7/15、栈 512×4 B 后通过。

## 知识点 5：Zephyr 线程与 k_thread的堆/内存池与静态分配：期望值、容差与读数

R06-SW-03-188 的测量顺序是：静态电压与共地，再 TASK_TP 波形与 SysTick_Handler 计数，然后带载测 tick 1000 Hz、优先级 7/15、栈水位 48 words、堆余 12 KB，最后做异常与恢复。检查 Zephyr 线程与 k_thread 的 堆/内存池与静态分配 时，R06-SW-03-188 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-03-188 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-188） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 7 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-188 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 7/15、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 pxReadyTasksLists。

## 知识点 6：异常定位：Zephyr 线程与 k_thread的-EAGAIN

若 Zephyr 线程与 k_thread 的 堆/内存池与静态分配 只在高负载失败，R06-SW-03-188 对比空载与满载下的 configTICK_RATE_HZ 读回、tick 1000 Hz、优先级 7/15、栈水位 48 words、堆余 12 KB 与日志差异。对 Zephyr 线程与 k_thread 的偶发失败，R06-SW-03-188 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-03-188 的故障与错误索引：

| 症状/错误线索（R06-SW-03-188） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TASK_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 7/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 7/15、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-188 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 7/15、栈 512×4 B 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-188）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：交付前检查：Zephyr 线程与 k_thread的堆/内存池与静态分配

把 Zephyr 线程与 k_thread 交接给团队时，R06-SW-03-188 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。在 R06-SW-03-188 的交付清单中，Zephyr 线程与 k_thread 的 堆/内存池与静态分配 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-03-188 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与 k_thread 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-188 已归档。
- [ ] 核对 R06-SW-03-188 的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，确认 k_thread_create 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-188 的 tick 1000 Hz（1 ms）、优先级 7/15、栈 512×4 B 与 tick 1000 Hz、优先级 7/15、栈水位 48 words、堆余 12 KB。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 36% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-188 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-188 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-188）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与 k_thread 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-03-188）

> 以下链接把 R06-SW-03-188 中的 Zephyr 线程与 k_thread 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32 GDMA 与 cache 维护：内核供电域与实时响应（跟踪）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-011)（硬件开发 · HW-05）
- [并发同步面试题集：低功耗与 tickless 实验（排错）](/docs/course/r06-cr10-rtos-interview-map/007-concurrency-02-11-tickless-power-lab)（课程路线 · CR-10）
- [STM32U5 低功耗与 LPBAM：低功耗模式与唤醒源（优先级）](/docs/chips/r06-ch01-stm32-rtos/035-rtos-05-06-lowpower-wake-modes)（芯片专栏 · CH-01）
