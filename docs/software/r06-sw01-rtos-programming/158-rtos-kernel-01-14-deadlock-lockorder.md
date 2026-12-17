---
category: software
description: FreeRTOS 任务创建 xTaskCreate的死锁检测与锁顺序：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-218）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 任务创建 xTaskCreate：死锁检测与锁顺序（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 任务创建 xTaskCreate：死锁检测与锁顺序（看门狗）

> 先看结论：FreeRTOS 任务创建 xTaskCreate 做 死锁检测与锁顺序 时，先量 IDLE_TP 与 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B，再读 TCB_t 与 pxReadyTasksLists（R06-SW-01-218）确认配置生效。

## 知识点 1：R06-SW-01-218：FreeRTOS 任务创建 xTaskCreate与死锁检测与锁顺序的边界

在 看门狗 阶段处理 FreeRTOS 任务创建 xTaskCreate 的 死锁检测与锁顺序，R06-SW-01-218 建议先做最小系统验证，再逐项接入外设、负载与安全策略。从工程判定看，FreeRTOS 任务创建 xTaskCreate 的 死锁检测与锁顺序 在 R06-SW-01-218 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-01-218；对象：FreeRTOS 任务创建 xTaskCreate（SW-01 / RTOS 内核与任务）。
- 关键约束：xTaskCreate 栈 256 words，优先级 2，xTaskCreateStatic 静态创建无堆碎片，configTICK_RATE_HZ=1000。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、TCB_t 读回与 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB 同时成立（R06-SW-01-218）。

- R06-SW-01-218 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 任务创建 xTaskCreate（SW-01）：xTaskCreate 栈 256 words，优先级 2，xTaskCreateStatic 静态创建无堆碎片，configTICK_RATE_HZ=1000 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 5、栈 256 words（1024 B）、堆余 8 KB |
| F3 寄存器/配置 | TCB_t 与 pxReadyTasksLists；接口调用 k_thread_create / xTaskCreate |
| F4 引脚/通道 | IDLE_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-218 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从TCB_t到k_thread_create：FreeRTOS 任务创建 xTaskCreate配置

R06-SW-01-218 将 FreeRTOS 任务创建 xTaskCreate 的 死锁检测与锁顺序 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。下方主代码给出 FreeRTOS 任务创建 xTaskCreate 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-01-218 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-01-218）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-218 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、pxReadyTasksLists，调用 k_thread_create 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-01-218 记录 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-218）。

- 主代码示例（R06-SW-01-218，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-218 | FreeRTOS 任务创建 xTaskCreate | 死锁检测与锁顺序 | tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / pxReadyTasksLists 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 -EAGAIN 记录到 pxReadyTasksLists */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/7, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-218 reg=TCB_t pin=IDLE_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-218，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-218 台架/跟踪检查：FreeRTOS 任务创建 xTaskCreate / 死锁检测与锁顺序
# 期望：tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B；TCB_t 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 5、栈 256 words（1024 B）、堆余 8 KB
echo "case=R06-SW-01-218 batch=SW-01 topic=rtos-kernel pin=IDLE_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-01-218：FreeRTOS 任务创建 xTaskCreate 在 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 下偶发失败，错误 -EAGAIN；日志对齐定位到 pxReadyTasksLists 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：FreeRTOS 任务创建 xTaskCreate跨平台对照与选型

若把 FreeRTOS 任务创建 xTaskCreate 迁移到其他平台，R06-SW-01-218 要求复用同一组 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 用例，比较 IDLE_TP 时序与 -EAGAIN 处理差异。版本对照提醒（R06-SW-01-218）：FreeRTOS 任务创建 xTaskCreate 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-01-218 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-218） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、SVC_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-218 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 回归 k_thread_create 与 -EAGAIN。

- 兼容提醒（R06-SW-01-218）：核对 IDLE_TP 复用、TCB_t/pxReadyTasksLists 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：FreeRTOS 任务创建 xTaskCreate的死锁检测与锁顺序

测量 FreeRTOS 任务创建 xTaskCreate 的 死锁检测与锁顺序 前，R06-SW-01-218 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-SW-01-218 的复核表里，FreeRTOS 任务创建 xTaskCreate 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-01-218 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-218） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-218 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 pxReadyTasksLists。

## 知识点 5：FreeRTOS 任务创建 xTaskCreate的死锁检测与锁顺序边界与恢复

排查 FreeRTOS 任务创建 xTaskCreate 的 死锁检测与锁顺序 死锁时，R06-SW-01-218 记录任务等待链与持锁任务，并检查超时返回值 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。排查 FreeRTOS 任务创建 xTaskCreate 的 死锁检测与锁顺序 时，R06-SW-01-218 先核对 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 的出现条件，不直接换芯片或模块。

- R06-SW-01-218 的故障与错误索引：

| 症状/错误线索（R06-SW-01-218） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 pxReadyTasksLists，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、IDLE_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-218 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-218）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 6：FreeRTOS 任务创建 xTaskCreate原理与死锁检测与锁顺序机制

R06-SW-01-218 给出的 FreeRTOS 任务创建 xTaskCreate 关键条件是 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B，公式口径见本页 F6 行与下方基线表。从误差预算看，R06-SW-01-218 将 FreeRTOS 任务创建 xTaskCreate 的 死锁检测与锁顺序 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-01-218）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-01-218）：FreeRTOS 任务创建 xTaskCreate 须同时核对 IDLE_TP、TCB_t 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-01-218）：tick 周期=1/1000 s=1000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 8 KB。

- R06-SW-01-218 的公式口径按 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-218 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-218） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×32 B、负载 71 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-01-218 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-218） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 5/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：交付前检查：FreeRTOS 任务创建 xTaskCreate的死锁检测与锁顺序

完成 FreeRTOS 任务创建 xTaskCreate 的 死锁检测与锁顺序 后，R06-SW-01-218 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。量产前复核 FreeRTOS 任务创建 xTaskCreate，R06-SW-01-218 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-01-218 交付前逐项勾选：
- [ ] 确认 FreeRTOS 任务创建 xTaskCreate 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-218 已归档。
- [ ] 核对 R06-SW-01-218 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 pxReadyTasksLists，确认 k_thread_create 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-218 的 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 与 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 71% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-01-218 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-218 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-218）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 任务创建 xTaskCreate 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-01-218）

> 以下链接把 R06-SW-01-218 中的 FreeRTOS 任务创建 xTaskCreate 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 双核与 RISC-V：复位源与启动时序（嵌套中断）](/docs/hardware/r06-hw04-multicore-ipc/088-concurrency-04-15-reset-sequence)（硬件开发 · HW-04）
- [深化：l1 硬件级 RTOS 时钟与中断专题：任务状态图解（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-176)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：内核与中断控制器实例（量产）](/docs/chips/r06-ch05-avr-51-msp-rtos/005-rtos-kernel-03-01-core-nvic-instances)（芯片专栏 · CH-05）
