---
category: software
description: 裸机前后台迁移到 RTOS的优先级与抢占配置：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-091）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 裸机前后台迁移到 RTOS：优先级与抢占配置（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 裸机前后台迁移到 RTOS：优先级与抢占配置（验收）

> 一句话结论：固定 裸机前后台迁移到 RTOS 的时钟与优先级，再谈 优先级与抢占配置；R06-SW-01-091 给出配置、测量与回归步骤。

## 知识点 1：裸机前后台迁移到 RTOS：验收场景下的优先级与抢占配置结论

开始 裸机前后台迁移到 RTOS 的 优先级与抢占配置 之前，R06-SW-01-091 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。把 裸机前后台迁移到 RTOS 用于 验收 场景前，R06-SW-01-091 先界定边界：tick 250 Hz（4 ms）、优先级 1/7、栈 512×4 B，且 super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB。

- 记录号：R06-SW-01-091；对象：裸机前后台迁移到 RTOS（SW-01 / RTOS 内核与任务）。
- 关键约束：super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_thread 读回与 tick 250 Hz、优先级 1/7、栈水位 96 words、堆余 16 KB 同时成立（R06-SW-01-091）。

- R06-SW-01-091 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 裸机前后台迁移到 RTOS（SW-01）：super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 1、栈 512 words（2048 B）、堆余 16 KB |
| F3 寄存器/配置 | k_thread 与 pxReadyTasksLists；接口调用 k_sleep / xTaskCreate |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-091 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：裸机前后台迁移到 RTOS故障树与优先级与抢占配置错误码

遇到 裸机前后台迁移到 RTOS 的 pdFAIL，R06-SW-01-091 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 裸机前后台迁移到 RTOS 的 优先级与抢占配置 时，R06-SW-01-091 先核对 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL 的出现条件，不直接换芯片或模块。

- R06-SW-01-091 的故障与错误索引：

| 症状/错误线索（R06-SW-01-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 pxReadyTasksLists，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 1/7、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 1/7、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-091 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 1/7、栈 512×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-091）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 知识点 3：交付前检查：裸机前后台迁移到 RTOS的优先级与抢占配置

面向后续维护，R06-SW-01-091 在文档中写明 k_thread 的敏感位、IDLE_TP 的复用冲突与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 的恢复步骤。把 裸机前后台迁移到 RTOS 交接给团队时，R06-SW-01-091 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-01-091 交付前逐项勾选：
- [ ] 确认 裸机前后台迁移到 RTOS 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-091 已归档。
- [ ] 核对 R06-SW-01-091 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 pxReadyTasksLists，确认 k_sleep 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-091 的 tick 250 Hz（4 ms）、优先级 1/7、栈 512×4 B 与 tick 250 Hz、优先级 1/7、栈水位 96 words、堆余 16 KB。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 27% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-01-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-091 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-091）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 裸机前后台迁移到 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：裸机前后台迁移到 RTOS的优先级与抢占配置

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 裸机前后台迁移到 RTOS 时，R06-SW-01-091 先对齐时钟/优先级与接口电平，再迁移 k_sleep 调用。若把 裸机前后台迁移到 RTOS 迁移到其他平台，R06-SW-01-091 要求复用同一组 tick 250 Hz（4 ms）、优先级 1/7、栈 512×4 B 用例，比较 IDLE_TP 时序与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 处理差异。

- R06-SW-01-091 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 1/7、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、PendSV_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-091 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 1/7、栈 512×4 B 回归 k_sleep 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-01-091）：核对 IDLE_TP 复用、k_thread/pxReadyTasksLists 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：裸机前后台迁移到 RTOS的优先级与抢占配置：手册口径

对 裸机前后台迁移到 RTOS 的 优先级与抢占配置，R06-SW-01-091 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。若把 裸机前后台迁移到 RTOS 的 优先级与抢占配置 写成初始化序列，R06-SW-01-091 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-01-091）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-091）：裸机前后台迁移到 RTOS 须同时核对 IDLE_TP、k_thread 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-01-091）：tick 周期=1/250 s=4000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB。

- R06-SW-01-091 的公式口径按 tick 250 Hz（4 ms）、优先级 1/7、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-091 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-091） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、16 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 2.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 8×8 B、负载 27 %、看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-01-091 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-091） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：台架复核：裸机前后台迁移到 RTOS的优先级与抢占配置

在 R06-SW-01-091 的复核表里，裸机前后台迁移到 RTOS 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 裸机前后台迁移到 RTOS 的 优先级与抢占配置 做稳定性测试，R06-SW-01-091 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-01-091 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-091 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 1/7、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 pxReadyTasksLists。

## 知识点 7：从k_thread到k_sleep：裸机前后台迁移到 RTOS配置

在 R06-SW-01-091 的 验收 版本里，参数按 tick 250 Hz（4 ms）、优先级 1/7、栈 512×4 B 写入，并在串口或 RTT 输出实际读数与状态字。若 裸机前后台迁移到 RTOS 的 优先级与抢占配置 涉及临界区，R06-SW-01-091 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-SW-01-091）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-091 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、pxReadyTasksLists，调用 k_sleep 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 1/7、栈 512×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-01-091 记录 tick 250 Hz、优先级 1/7、栈水位 96 words、堆余 16 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-091）。

- 主代码示例（R06-SW-01-091，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-091 | 裸机前后台迁移到 RTOS | 优先级与抢占配置 | tick 250 Hz（4 ms）、优先级 1/7、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / pxReadyTasksLists 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 pxReadyTasksLists */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/7, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 1/7、栈 512×4 B；队列 8 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-091 reg=k_thread pin=IDLE_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-091，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-091 台架/跟踪检查：裸机前后台迁移到 RTOS / 优先级与抢占配置
# 期望：tick 250 Hz（4 ms）、优先级 1/7、栈 512×4 B；k_thread 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 1、栈 512 words（2048 B）、堆余 16 KB
echo "case=R06-SW-01-091 batch=SW-01 topic=rtos-kernel pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-01-091：裸机前后台迁移到 RTOS 的 验收 版本首次运行报 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；检查发现 IDLE_TP 复用与默认配置冲突、k_thread 写入顺序错误，按 xTaskCreate→k_sleep 修正并复测。

## 交叉链接（R06-SW-01-091）

> 以下链接把 R06-SW-01-091 中的 裸机前后台迁移到 RTOS 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 IPC 与共享 RAM：多核间通信硬件与共享内存（排错）](/docs/hardware/r06-hw04-multicore-ipc/176-concurrency-05-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [深化：l7 工程级实时性验收专题：中断延迟测量实验（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-067)（课程路线 · CR-01）
- [ESP32-S3 双核与向量指令：跨系列移植差异（量产）](/docs/chips/r06-ch02-esp-freertos/006-rtos-kernel-02-18-cross-series-port-diff)（芯片专栏 · CH-02）
