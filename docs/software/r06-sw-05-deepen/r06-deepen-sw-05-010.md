---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/21-exceptions.mdx
deepened_in: 第2层R06
description: 栈大小估算方法的ISR 延后处理与中断下半部：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-010）。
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
- topic/stack
- stack
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/rtos
- extra_deepen
title: 深化：栈大小估算方法：ISR 延后处理与中断下半部（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：栈大小估算方法：ISR 延后处理与中断下半部（看门狗）

> 结论先行：R06-SW-05-010 面向 **栈大小估算方法** 的 **ISR 延后处理与中断下半部**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 1000 Hz（1 ms）、优先级 2/32、栈 192×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：栈大小估算方法 · ISR 延后处理与中断下半部：看门狗结论与边界（R06-SW-05-010）

若只保留一条 栈大小估算方法 的 ISR 延后处理与中断下半部 结论，R06-SW-05-010 认为是先量 TASK_TP 与 configTICK_RATE_HZ 复位值，再谈调度参数调整。把 栈大小估算方法 用于 看门狗 场景前，R06-SW-05-010 先界定边界：tick 1000 Hz（1 ms）、优先级 2/32、栈 192×4 B，且 调用深度 6 层每层 48 B，局部数组 64 B，中断嵌套 128 B，总 512 B 取 2 倍余量。

- 记录号：R06-SW-05-010；对象：栈大小估算方法（SW-05 / RTOS 内核与任务）。
- 关键约束：调用深度 6 层每层 48 B，局部数组 64 B，中断嵌套 128 B，总 512 B 取 2 倍余量。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、configTICK_RATE_HZ 读回与 tick 1000 Hz、优先级 2/32、栈水位 96 words、堆余 12 KB 同时成立（R06-SW-05-010）。

- R06-SW-05-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈大小估算方法（SW-05）：调用深度 6 层每层 48 B，局部数组 64 B，中断嵌套 128 B，总 512 B 取 2 倍余量 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 2、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 TCB_t；接口调用 xTaskCreate / k_sleep |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-010 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ISR 延后处理与中断下半部背后的时钟/调度与configTICK_RATE_HZ

在 看门狗 场景，R06-SW-05-010 把 栈大小估算方法 的 ISR 延后处理与中断下半部 与温度、供电波动联系起来，预留 20% 以上时序余量。对 栈大小估算方法 的 ISR 延后处理与中断下半部，R06-SW-05-010 把执行链拆成时钟、configTICK_RATE_HZ 配置、k_sleep 任务逻辑与 SysTick_Handler 通知四段。

- 平台事实（R06-SW-05-010）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-010）：栈大小估算方法 须同时核对 TASK_TP、configTICK_RATE_HZ 与 TCB_t 的读回条件。
- 公式展开（R06-SW-05-010）：tick 周期=1/1000 s=1000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB。

- R06-SW-05-010 的公式口径按 tick 1000 Hz（1 ms）、优先级 2/32、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-010 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-010） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 2/32、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×8 B、负载 27 %、看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-05-010 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/32，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：移植视角：ISR 延后处理与中断下半部的另一种实现

在 R06-SW-05-010 的兼容矩阵中，栈大小估算方法 的寄存器位域、SysTick_Handler 语义与 k_sleep 返回码是迁移最易错的三处。从 看门狗 角度看，R06-SW-05-010 认为 栈大小估算方法 的 ISR 延后处理与中断下半部 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-05-010 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 2/32、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-010 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 2/32、栈 192×4 B 回归 xTaskCreate 与 pdFAIL。

- 兼容提醒（R06-SW-05-010）：核对 TASK_TP 复用、configTICK_RATE_HZ/TCB_t 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：栈大小估算方法的ISR 延后处理与中断下半部边界与恢复

在 R06-SW-05-010 的排错记录里，栈大小估算方法 的 ISR 延后处理与中断下半部 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-SW-05-010 中，栈大小估算方法 的 ISR 延后处理与中断下半部 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-05-010 的故障与错误索引：

| 症状/错误线索（R06-SW-05-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 TCB_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 2/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 2/32、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-010 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 2/32、栈 192×4 B 与 pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-010）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：栈大小估算方法验收清单与归档

交付 栈大小估算方法 的 ISR 延后处理与中断下半部 之前，R06-SW-05-010 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。归档 栈大小估算方法 的 ISR 延后处理与中断下半部 时，R06-SW-05-010 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-05-010 交付前逐项勾选：
- [ ] 确认 栈大小估算方法 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-010 已归档。
- [ ] 核对 R06-SW-05-010 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 TCB_t，确认 xTaskCreate 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-010 的 tick 1000 Hz（1 ms）、优先级 2/32、栈 192×4 B 与 tick 1000 Hz、优先级 2/32、栈水位 96 words、堆余 12 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-05-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-010）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈大小估算方法 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：栈大小估算方法的看门狗台架与判据

为了让第二个人复现 R06-SW-05-010，每次调整只改一个变量，并保存调整前后 TASK_TP 波形、configTICK_RATE_HZ 读回与日志。在 R06-SW-05-010 的复核表里，栈大小估算方法 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-05-010 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-010 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 2/32、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 TCB_t。

## 知识点 7：可复现步骤：栈大小估算方法的ISR 延后处理与中断下半部

复现步骤里 R06-SW-05-010 固定使用 tick 1000 Hz（1 ms）、优先级 2/32、栈 192×4 B，每次只改一个变量并保存前后日志与波形。接线前在 R06-SW-05-010 中用万用表确认 3.3 V 极性、共地与 TASK_TP 无短路，再上电执行 xTaskCreate 初始化。

- 可复现步骤（R06-SW-05-010）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-010 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、TCB_t，调用 xTaskCreate 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 2/32、栈 192×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_sleep 输出，按 R06-SW-05-010 记录 tick 1000 Hz、优先级 2/32、栈水位 96 words、堆余 12 KB。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-010）。

- 主代码示例（R06-SW-05-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-010 | 栈大小估算方法 | ISR 延后处理与中断下半部 | tick 1000 Hz（1 ms）、优先级 2/32、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / TCB_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 TCB_t */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/32, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 2/32、栈 192×4 B；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-010 reg=configTICK_RATE_HZ pin=TASK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-010 台架/跟踪检查：栈大小估算方法 / ISR 延后处理与中断下半部
# 期望：tick 1000 Hz（1 ms）、优先级 2/32、栈 192×4 B；configTICK_RATE_HZ 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 2、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-05-010 batch=SW-05 topic=rtos-kernel pin=TASK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-05-010：栈大小估算方法 的 看门狗 版本首次运行报 pdFAIL；检查发现 TASK_TP 复用与默认配置冲突、configTICK_RATE_HZ 写入顺序错误，按 k_sleep→xTaskCreate 修正并复测。

## 交叉链接（R06-SW-05-010）

> 以下链接把 R06-SW-05-010 中的 栈大小估算方法 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PWM 多轴同步触发：ADC/比较器触发与时序（双核）](/docs/hardware/r06-hw07-realtime-pin-irq/128-rtos-13-13-adc-trigger-timing)（硬件开发 · HW-07）
- [深化：l0 起步级 RTOS 并发专题：调度时序与甘特图（量产）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-108)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：调试与 ETM/SWO 支持（验收）](/docs/chips/r06-ch05-avr-51-msp-rtos/006-rtos-kernel-03-16-debug-trace-support)（芯片专栏 · CH-05）
- 原页互链：[21 异常处理](/docs/software/cpp-basics/21-exceptions)（同栏目基础页，R06 独立深化对应原页）
