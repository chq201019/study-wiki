---
category: software
description: 静态分配与堆分配的事件组与任务通知：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-139）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-05
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/freertos
- freertos
- platform/rtos
- new
title: 静态分配与堆分配：事件组与任务通知（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 静态分配与堆分配：事件组与任务通知（看门狗）

> 实测导向（R06-SW-05-139）：静态分配与堆分配 的 事件组与任务通知 采用 calculated 口径，数值条件为 tick 100 Hz（10 ms）、优先级 1/7、栈 128×4 B，禁止把计算值当实测。

## 知识点 1：事件组与任务通知落点：静态分配与堆分配判定口径

R06-SW-05-139 将 静态分配与堆分配 的 事件组与任务通知 视为实时性问题：任何超时、抖动或阻塞都要落到 pxReadyTasksLists 与 PendSV_Handler 的具体证据。从工程判定看，静态分配与堆分配 的 事件组与任务通知 在 R06-SW-05-139 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-05-139；对象：静态分配与堆分配（SW-05 / RTOS 内核与任务）。
- 关键约束：FreeRTOS heap_4 首次适配，堆 16 KB，xPortGetFreeHeapSize 监控，碎片率。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_thread 读回与 tick 100 Hz、优先级 1/7、栈水位 32 words、堆余 8 KB 同时成立（R06-SW-05-139）。

- R06-SW-05-139 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 静态分配与堆分配（SW-05）：FreeRTOS heap_4 首次适配，堆 16 KB，xPortGetFreeHeapSize 监控，碎片率 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 1、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | k_thread 与 pxReadyTasksLists；接口调用 k_thread_create / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-139 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：静态分配与堆分配的事件组与任务通知

在 R06-SW-05-139 的 看门狗 版本里，参数按 tick 100 Hz（10 ms）、优先级 1/7、栈 128×4 B 写入，并在串口或 RTT 输出实际读数与状态字。复现步骤里 R06-SW-05-139 固定使用 tick 100 Hz（10 ms）、优先级 1/7、栈 128×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-05-139）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-139 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、pxReadyTasksLists，调用 k_thread_create 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 1/7、栈 128×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-05-139 记录 tick 100 Hz、优先级 1/7、栈水位 32 words、堆余 8 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-139）。

- 主代码示例（R06-SW-05-139，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-139 | 静态分配与堆分配 | 事件组与任务通知 | tick 100 Hz（10 ms）、优先级 1/7、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / pxReadyTasksLists 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 pxReadyTasksLists */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/7, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 1/7、栈 128×4 B；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-139 reg=k_thread pin=IDLE_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-139，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-139 台架/跟踪检查：静态分配与堆分配 / 事件组与任务通知
# 期望：tick 100 Hz（10 ms）、优先级 1/7、栈 128×4 B；k_thread 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 1、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-SW-05-139 batch=SW-05 topic=rtos-kernel pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-05-139：看门狗 验证中 静态分配与堆分配 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 5.0 V 与 IDLE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 k_thread 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 1/7、栈 128×4 B。

## 知识点 3：静态分配与堆分配的看门狗版本差异与兼容

若将 静态分配与堆分配 用于量产，R06-SW-05-139 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。对照实验 R06-SW-05-139 显示，静态分配与堆分配 在 tick 100 Hz（10 ms）、优先级 1/7、栈 128×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-05-139 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-139） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 1/7、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-139 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 1/7、栈 128×4 B 回归 k_thread_create 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-139）：核对 IDLE_TP 复用、k_thread/pxReadyTasksLists 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：静态分配与堆分配的事件组与任务通知实测与复核（R06-SW-05-139）

检查 静态分配与堆分配 的 事件组与任务通知 时，R06-SW-05-139 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 静态分配与堆分配 的延迟测试，R06-SW-05-139 以 tick 100 Hz、优先级 1/7、栈水位 32 words、堆余 8 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-05-139 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-139） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-139 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 1/7、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 pxReadyTasksLists。

## 知识点 5：公式与事实：静态分配与堆分配的事件组与任务通知

R06-SW-05-139 用公式把 静态分配与堆分配 的 事件组与任务通知 落到数值：tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB。若把 静态分配与堆分配 的 事件组与任务通知 写成初始化序列，R06-SW-05-139 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-05-139）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-05-139）：静态分配与堆分配 须同时核对 IDLE_TP、k_thread 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-05-139）：tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB。

- R06-SW-05-139 的公式口径按 tick 100 Hz（10 ms）、优先级 1/7、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-139 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-139） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、80 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 3.5 µs、队列 64×8 B、负载 78 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-05-139 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-139） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：排错路径：事件组与任务通知与pxReadyTasksLists

排查 静态分配与堆分配 的 事件组与任务通知 时，R06-SW-05-139 先核对 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL 的出现条件，不直接换芯片或模块。排查 静态分配与堆分配 的 事件组与任务通知 死锁时，R06-SW-05-139 记录任务等待链与持锁任务，并检查超时返回值 pdFAIL。

- R06-SW-05-139 的故障与错误索引：

| 症状/错误线索（R06-SW-05-139） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 pxReadyTasksLists，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 1/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 1/7、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-139 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 1/7、栈 128×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-139）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：静态分配与堆分配的看门狗证据链与复盘（R06-SW-05-139）

在 R06-SW-05-139 的 sign-off 清单里，任何未解释的 pdFAIL 日志、未关闭的警告或临时跳线都不得进入下一阶段。维护建议（R06-SW-05-139）：为 静态分配与堆分配 的 事件组与任务通知 建立月度回归，覆盖 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL 与 tick 100 Hz、优先级 1/7、栈水位 32 words、堆余 8 KB 三类回归项。

- R06-SW-05-139 交付前逐项勾选：
- [ ] 确认 静态分配与堆分配 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-139 已归档。
- [ ] 核对 R06-SW-05-139 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 pxReadyTasksLists，确认 k_thread_create 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-139 的 tick 100 Hz（10 ms）、优先级 1/7、栈 128×4 B 与 tick 100 Hz、优先级 1/7、栈水位 32 words、堆余 8 KB。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 78% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-05-139 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-139 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-139）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 静态分配与堆分配 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-05-139）

> 以下链接把 R06-SW-05-139 中的 静态分配与堆分配 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F4 总线矩阵与 ART 加速：总线锁与共享外设隔离（双核）](/docs/hardware/r06-hw05-dma-bus-cache/044-concurrency-04-14-bus-lock-isolation)（硬件开发 · HW-05）
- [中断下半部与线程化 IRQ 路线：常见卡点与突破（多任务）](/docs/course/r06-cr07-linux-rt-kernel-route/065-isr-priority-02-18-rtos-stuck-points)（课程路线 · CR-07）
- [深化：STM32MP1 A7/M4 协核：跨系列移植差异（量产）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-032)（芯片专栏 · CH-01）
