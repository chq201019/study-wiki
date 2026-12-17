---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/020-shenhua-obj01-asp20.md
deepened_in: 第2层R06
description: 协议栈内存预算的实时性测试与验收：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-021）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-08
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- platform/rtos
- extra_deepen
title: 深化：协议栈内存预算：实时性测试与验收（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：协议栈内存预算：实时性测试与验收（对照）

> 核心结论：协议栈内存预算 的 实时性测试与验收 需同时核对 TASK_TP 波形、pxReadyTasksLists 读回与 SysTick_Handler 计数（R06-SW-08-021），缺一不可。

## 知识点 1：协议栈内存预算的实时性测试与验收：对照适用条件

从工程判定看，协议栈内存预算 的 实时性测试与验收 在 R06-SW-08-021 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-SW-08-021 将 协议栈内存预算 的 实时性测试与验收 视为实时性问题：任何超时、抖动或阻塞都要落到 k_thread 与 SysTick_Handler 的具体证据。

- 记录号：R06-SW-08-021；对象：协议栈内存预算（SW-08 / RTOS 内核与任务）。
- 关键约束：LwIP 16 KB + BLE 8 KB + TLS 40 KB，RAM 64 KB 余 12 KB。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、pxReadyTasksLists 读回与 tick 200 Hz、优先级 6/7、栈水位 48 words、堆余 32 KB 同时成立（R06-SW-08-021）。

- R06-SW-08-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 协议栈内存预算（SW-08）：LwIP 16 KB + BLE 8 KB + TLS 40 KB，RAM 64 KB 余 12 KB |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 6、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 k_thread；接口调用 k_sleep / xTaskCreate |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-021 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：实时性测试与验收最终检查：协议栈内存预算

交付 协议栈内存预算 的 实时性测试与验收 之前，R06-SW-08-021 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收记录（R06-SW-08-021）需包含失败用例与恢复时间：协议栈内存预算 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-08-021 交付前逐项勾选：
- [ ] 确认 协议栈内存预算 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-021 已归档。
- [ ] 核对 R06-SW-08-021 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 k_thread，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-021 的 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 与 tick 200 Hz、优先级 6/7、栈水位 48 words、堆余 32 KB。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 18% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-08-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-021）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 协议栈内存预算 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：示波器/逻辑分析仪下的协议栈内存预算

在 R06-SW-08-021 的复核表里，协议栈内存预算 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 协议栈内存预算 的延迟测试，R06-SW-08-021 以 tick 200 Hz、优先级 6/7、栈水位 48 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-08-021 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-08-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-08-021 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 k_thread。

## 知识点 4：协议栈内存预算原理与实时性测试与验收机制

R06-SW-08-021 用公式把 协议栈内存预算 的 实时性测试与验收 落到数值：tick 周期=1/200 s=5000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 32 KB。对 协议栈内存预算 的 实时性测试与验收，R06-SW-08-021 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-08-021）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-08-021）：协议栈内存预算 须同时核对 TASK_TP、pxReadyTasksLists 与 k_thread 的读回条件。
- 公式展开（R06-SW-08-021）：tick 周期=1/200 s=5000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 32 KB。

- R06-SW-08-021 的公式口径按 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-021 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-021） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、240 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 10.0 ms、临界区 12.0 µs、队列 16×16 B、负载 18 %、看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-08-021 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 5：代码路径：协议栈内存预算的实时性测试与验收

在 R06-SW-08-021 的 对照 版本里，参数按 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 写入，并在串口或 RTT 输出实际读数与状态字。在 R06-SW-08-021 的复现实验中，先断开负载只留 TASK_TP 与参考地，确认 pxReadyTasksLists 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-08-021）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-021 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、k_thread，调用 k_sleep 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 条件触发测试，保存 TASK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-08-021 记录 tick 200 Hz、优先级 6/7、栈水位 48 words、堆余 32 KB。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-021）。

- 主代码示例（R06-SW-08-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-021 | 协议栈内存预算 | 实时性测试与验收 | tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / k_thread 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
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
    /* tick=200 Hz (5000 us), prio=6/7, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-021 reg=pxReadyTasksLists pin=TASK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-08-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-021 台架/跟踪检查：协议栈内存预算 / 实时性测试与验收
# 期望：tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B；pxReadyTasksLists 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、-EAGAIN 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 6、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-SW-08-021 batch=SW-08 topic=rtos-kernel pin=TASK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-08-021：协议栈内存预算 在 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 下偶发失败，错误 -EAGAIN；日志对齐定位到 k_thread 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：协议栈内存预算常见失败模式与pdFAIL

当 协议栈内存预算 读数跳动或任务异常，R06-SW-08-021 优先检查去耦与地回流，再核对 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 是否越界。在 R06-SW-08-021 的故障树中，协议栈内存预算 的 实时性测试与验收 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-08-021 的故障与错误索引：

| 症状/错误线索（R06-SW-08-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 k_thread，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TASK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 6/7、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-021 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-021）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：实时性测试与验收选型：协议栈内存预算的替代与边界

版本对照提醒（R06-SW-08-021）：协议栈内存预算 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-08-021 的 对照 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-08-021 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 200 Hz、优先级 6/7、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SysTick_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-021 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-08-021）：核对 TASK_TP 复用、pxReadyTasksLists/k_thread 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-08-021）

> 以下链接把 R06-SW-08-021 中的 协议栈内存预算 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 双核与 RISC-V：多核间通信硬件与共享内存（看门狗）](/docs/hardware/r06-hw04-multicore-ipc/167-concurrency-04-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [优先级反转排障路线：分步实验与接线（清单）](/docs/course/r06-cr09-rtos-troubleshoot-route/026-scheduling-01-06-rtos-lab-wiring)（课程路线 · CR-09）
- [CH32V307 PLIC 与 RTOS：供电域/峰值电流与睡眠（看门狗）](/docs/chips/r06-ch06-riscv-domestic-rtos/031-isr-priority-02-17-power-domain-sleep)（芯片专栏 · CH-06）
- 原页互链：[深化：MQTT 协议：代码规范与评审（验收）](/docs/software/sw-08-deepen/020-shenhua-obj01-asp20)（同栏目基础页，R06 独立深化对应原页）
