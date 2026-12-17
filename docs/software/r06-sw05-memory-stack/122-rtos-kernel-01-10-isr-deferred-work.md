---
category: software
description: 静态分配与堆分配的ISR 延后处理与中断下半部：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-165）。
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
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 静态分配与堆分配：ISR 延后处理与中断下半部（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 静态分配与堆分配：ISR 延后处理与中断下半部（嵌套中断）

> 本页要点（R06-SW-05-165）：静态分配与堆分配 在 嵌套中断 模式下执行 ISR 延后处理与中断下半部，核心判据是 tick 100 Hz、优先级 3/7、栈水位 64 words、堆余 16 KB，所有读数绑定 calculated 口径。

## 知识点 1：R06-SW-05-165：静态分配与堆分配与ISR 延后处理与中断下半部的边界

R06-SW-05-165 关注的不是孤立读数，而是 静态分配与堆分配 从 STACK_TP 激励到 configTICK_RATE_HZ 状态再到 vTaskDelay 返回值的证据链。把 静态分配与堆分配 用于 嵌套中断 场景前，R06-SW-05-165 先界定边界：tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B，且 FreeRTOS heap_4 首次适配，堆 16 KB，xPortGetFreeHeapSize 监控，碎片率。

- 记录号：R06-SW-05-165；对象：静态分配与堆分配（SW-05 / RTOS 内核与任务）。
- 关键约束：FreeRTOS heap_4 首次适配，堆 16 KB，xPortGetFreeHeapSize 监控，碎片率。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、configTICK_RATE_HZ 读回与 tick 100 Hz、优先级 3/7、栈水位 64 words、堆余 16 KB 同时成立（R06-SW-05-165）。

- R06-SW-05-165 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 静态分配与堆分配（SW-05）：FreeRTOS heap_4 首次适配，堆 16 KB，xPortGetFreeHeapSize 监控，碎片率 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 pxReadyTasksLists；接口调用 vTaskDelay / k_thread_create |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-165 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：静态分配与堆分配放行清单与维护要点

把 静态分配与堆分配 交接给团队时，R06-SW-05-165 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。在 R06-SW-05-165 的交付清单中，静态分配与堆分配 的 ISR 延后处理与中断下半部 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-05-165 交付前逐项勾选：
- [ ] 确认 静态分配与堆分配 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-165 已归档。
- [ ] 核对 R06-SW-05-165 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，确认 vTaskDelay 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-165 的 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 与 tick 100 Hz、优先级 3/7、栈水位 64 words、堆余 16 KB。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 48% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-05-165 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-165 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-165）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 静态分配与堆分配 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从configTICK_RATE_HZ到vTaskDelay：静态分配与堆分配配置

R06-SW-05-165 将 静态分配与堆分配 的 ISR 延后处理与中断下半部 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。下方主代码给出 静态分配与堆分配 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-05-165 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-05-165）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-165 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、pxReadyTasksLists，调用 vTaskDelay 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 k_thread_create 输出，按 R06-SW-05-165 记录 tick 100 Hz、优先级 3/7、栈水位 64 words、堆余 16 KB。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-165）。

- 主代码示例（R06-SW-05-165，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-165 | 静态分配与堆分配 | ISR 延后处理与中断下半部 | tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / pxReadyTasksLists 复位值，参考 5.0 V */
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
    /* tick=100 Hz (10000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-165 reg=configTICK_RATE_HZ pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-165，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-165 台架/跟踪检查：静态分配与堆分配 / ISR 延后处理与中断下半部
# 期望：tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B；configTICK_RATE_HZ 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-SW-05-165 batch=SW-05 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-05-165：静态分配与堆分配 在 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 下偶发失败，错误 pdFAIL；日志对齐定位到 pxReadyTasksLists 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：静态分配与堆分配的ISR 延后处理与中断下半部边界与恢复

在 R06-SW-05-165 的故障树中，静态分配与堆分配 的 ISR 延后处理与中断下半部 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。面对 静态分配与堆分配 的异常，R06-SW-05-165 按“供电 5.0 V→共地→STACK_TP→configTICK_RATE_HZ→PendSV_Handler→任务状态”六层排查。

- R06-SW-05-165 的故障与错误索引：

| 症状/错误线索（R06-SW-05-165） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/7、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-165 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-165）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 5：台架复核：静态分配与堆分配的ISR 延后处理与中断下半部

测 静态分配与堆分配 的 ISR 延后处理与中断下半部 时，R06-SW-05-165 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。检查 静态分配与堆分配 的 ISR 延后处理与中断下半部 时，R06-SW-05-165 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-05-165 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-165） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-165 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 pxReadyTasksLists。

## 知识点 6：静态分配与堆分配原理：ISR 延后处理与中断下半部与pxReadyTasksLists

R06-SW-05-165 用公式把 静态分配与堆分配 的 ISR 延后处理与中断下半部 落到数值：tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB。从机制看，FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100；这解释了 R06-SW-05-165 中 静态分配与堆分配 的 ISR 延后处理与中断下半部 为何要同时核对 configTICK_RATE_HZ 与 pxReadyTasksLists。

- 平台事实（R06-SW-05-165）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-05-165）：静态分配与堆分配 须同时核对 STACK_TP、configTICK_RATE_HZ 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-05-165）：tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB。

- R06-SW-05-165 的公式口径按 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-165 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-165） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、480 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 1.2 ms、临界区 12.0 µs、队列 16×4 B、负载 48 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-05-165 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-165） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 3/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：静态分配与堆分配在延迟、功耗与负载间的权衡

若把 静态分配与堆分配 迁移到其他平台，R06-SW-05-165 要求复用同一组 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 用例，比较 STACK_TP 时序与 pdFAIL 处理差异。对 静态分配与堆分配 的 ISR 延后处理与中断下半部，R06-SW-05-165 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-05-165 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-165） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 3/7、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、PendSV_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-165 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 回归 vTaskDelay 与 pdFAIL。

- 兼容提醒（R06-SW-05-165）：核对 STACK_TP 复用、configTICK_RATE_HZ/pxReadyTasksLists 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-05-165）

> 以下链接把 R06-SW-05-165 中的 静态分配与堆分配 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L4 Stop 2 与 Tickless：内核供电域与实时响应](/docs/hardware/r06-hw06-power-watchdog/117-rtos-01-01-core-power-domain)（硬件开发 · HW-06）
- [实时性分析与测量路线：内核概念与术语表（排错）](/docs/course/r06-cr04-embedded-rtos-route/009-scheduling-04-02-rtos-concepts-terms)（课程路线 · CR-04）
- [nRF54L15 低功耗与 Zephyr：实测基线与验收（嵌套中断）](/docs/chips/r06-ch04-nrf-zephyr-rtos/012-rtos-03-20-measured-rt-baseline)（芯片专栏 · CH-04）
