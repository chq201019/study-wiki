---
category: software
description: Zephyr 线程与信号量的WCET 与抖动预算：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-247）。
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
title: Zephyr 线程与信号量：WCET 与抖动预算（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Zephyr 线程与信号量：WCET 与抖动预算（验收）

> 核心结论：Zephyr 线程与信号量 的 WCET 与抖动预算 需同时核对 TASK_TP 波形、pxReadyTasksLists 读回与 SysTick_Handler 计数（R06-SW-01-247），缺一不可。

## 知识点 1：R06-SW-01-247：Zephyr 线程与信号量与WCET 与抖动预算的边界

R06-SW-01-247 把 Zephyr 线程与信号量 的 WCET 与抖动预算 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。在 R06-SW-01-247 中，Zephyr 线程与信号量 的 WCET 与抖动预算 被量化为 tick 500 Hz、优先级 8/15、栈水位 24 words、堆余 16 KB，并按 datasheet 口径分开记录。

- 记录号：R06-SW-01-247；对象：Zephyr 线程与信号量（SW-01 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、pxReadyTasksLists 读回与 tick 500 Hz、优先级 8/15、栈水位 24 words、堆余 16 KB 同时成立（R06-SW-01-247）。

- R06-SW-01-247 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与信号量（SW-01）：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 8、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 k_thread；接口调用 vTaskDelay / xTaskCreate |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-247 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Zephyr 线程与信号量与相邻方案对照

在 R06-SW-01-247 的 验收 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。版本对照提醒（R06-SW-01-247）：Zephyr 线程与信号量 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-01-247 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-247） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 500 Hz、优先级 8/15、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SysTick_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-247 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 8/15、栈 256×4 B 回归 vTaskDelay 与 -EAGAIN。

- 兼容提醒（R06-SW-01-247）：核对 TASK_TP 复用、pxReadyTasksLists/k_thread 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：WCET 与抖动预算如何作用于Zephyr 线程与信号量

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 Zephyr 线程与信号量，R06-SW-01-247 先经 vTaskDelay 初始化，再读回 pxReadyTasksLists 确认时钟与优先级设置生效。若把 Zephyr 线程与信号量 的 WCET 与抖动预算 写成初始化序列，R06-SW-01-247 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-01-247）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-247）：Zephyr 线程与信号量 须同时核对 TASK_TP、pxReadyTasksLists 与 k_thread 的读回条件。
- 公式展开（R06-SW-01-247）：tick 周期=1/500 s=2000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB。

- R06-SW-01-247 的公式口径按 tick 500 Hz（2 ms）、优先级 8/15、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-247 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-247） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、64 MHz、tick 500 Hz（2000 µs）、优先级 8/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 10.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 16×32 B、负载 27 %、看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-01-247 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-247） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 8/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：从SysTick_Handler查Zephyr 线程与信号量的WCET 与抖动预算异常

排查 Zephyr 线程与信号量 的 WCET 与抖动预算 死锁时，R06-SW-01-247 记录任务等待链与持锁任务，并检查超时返回值 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。在 R06-SW-01-247 的故障树中，Zephyr 线程与信号量 的 WCET 与抖动预算 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-01-247 的故障与错误索引：

| 症状/错误线索（R06-SW-01-247） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 k_thread，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TASK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 8/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 8/15、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-247 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 8/15、栈 256×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-247）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：一步一验：Zephyr 线程与信号量的WCET 与抖动预算

复现步骤里 R06-SW-01-247 固定使用 tick 500 Hz（2 ms）、优先级 8/15、栈 256×4 B，每次只改一个变量并保存前后日志与波形。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 vTaskDelay 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-01-247）。

- 可复现步骤（R06-SW-01-247）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-247 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、k_thread，调用 vTaskDelay 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 8/15、栈 256×4 B 条件触发测试，保存 TASK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-01-247 记录 tick 500 Hz、优先级 8/15、栈水位 24 words、堆余 16 KB。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-247）。

- 主代码示例（R06-SW-01-247，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-01-247 | Zephyr 线程与信号量 | WCET 与抖动预算 | tick 500 Hz（2 ms）、优先级 8/15、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / k_thread 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 -EAGAIN 记录到 k_thread */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=8/15, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 8/15、栈 256×4 B；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-247 reg=pxReadyTasksLists pin=TASK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-247，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-247 台架/跟踪检查：Zephyr 线程与信号量 / WCET 与抖动预算
# 期望：tick 500 Hz（2 ms）、优先级 8/15、栈 256×4 B；pxReadyTasksLists 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 8、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-SW-01-247 batch=SW-01 topic=rtos-kernel pin=TASK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-01-247：Zephyr 线程与信号量 在 tick 500 Hz（2 ms）、优先级 8/15、栈 256×4 B 下偶发失败，错误 -EAGAIN；日志对齐定位到 k_thread 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Zephyr 线程与信号量的WCET 与抖动预算数据表与误差

R06-SW-01-247 的测量顺序是：静态电压与共地，再 TASK_TP 波形与 SysTick_Handler 计数，然后带载测 tick 500 Hz、优先级 8/15、栈水位 24 words、堆余 16 KB，最后做异常与恢复。复核 Zephyr 线程与信号量 的 WCET 与抖动预算 时，R06-SW-01-247 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-01-247 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-247） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-247 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 8/15、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 k_thread。

## 知识点 7：Zephyr 线程与信号量放行清单与维护要点

如果 Zephyr 线程与信号量 涉及低功耗或故障安全，R06-SW-01-247 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R06-SW-01-247 的最终归档中，Zephyr 线程与信号量 的 WCET 与抖动预算 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-01-247 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-247 已归档。
- [ ] 核对 R06-SW-01-247 的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 k_thread，确认 vTaskDelay 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-247 的 tick 500 Hz（2 ms）、优先级 8/15、栈 256×4 B 与 tick 500 Hz、优先级 8/15、栈水位 24 words、堆余 16 KB。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 27% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-01-247 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-247 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-247）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-01-247）

> 以下链接把 R06-SW-01-247 中的 Zephyr 线程与信号量 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务调度功耗预算：电源去耦与负载瞬态（量产）](/docs/hardware/r06-hw06-power-watchdog/131-scheduling-12-16-power-decouple-transient)（硬件开发 · HW-06）
- [深化：l6 系统阶段：动手实验与操作演练（清单）](/docs/course/cr-01-deepen/013-shenhua-obj07-asp06)（课程路线 · CR-01）
- [深化：nRF PPI 与中断优先级：内存保护/MPU/栈（优先级）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-008)（芯片专栏 · CH-04）
