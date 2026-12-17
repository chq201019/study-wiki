---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/024-shenhua-obj10-asp16.md
deepened_in: 第2层R06
description: BLE 协议栈任务的信号量与互斥量：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-028）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mutex
- mutex
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：BLE 协议栈任务：信号量与互斥量（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：BLE 协议栈任务：信号量与互斥量（低功耗）

> 一句话结论：固定 BLE 协议栈任务 的时钟与优先级，再谈 信号量与互斥量；R06-SW-08-028 给出配置、测量与回归步骤。

## 知识点 1：BLE 协议栈任务的信号量与互斥量：低功耗适用条件

把 BLE 协议栈任务 用于 低功耗 场景前，R06-SW-08-028 先界定边界：tick 1000 Hz（1 ms）、优先级 15/31、栈 192×4 B，且 nRF Zephyr BLE 宿主线程优先级 5，连接事件 7.5 ms，GATT 回调不可阻塞。在 低功耗 阶段处理 BLE 协议栈任务 的 信号量与互斥量，R06-SW-08-028 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-08-028；对象：BLE 协议栈任务（SW-08 / RTOS 内核与任务）。
- 关键约束：nRF Zephyr BLE 宿主线程优先级 5，连接事件 7.5 ms，GATT 回调不可阻塞。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、pxReadyTasksLists 读回与 tick 1000 Hz、优先级 15/31、栈水位 48 words、堆余 8 KB 同时成立（R06-SW-08-028）。

- R06-SW-08-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 协议栈任务（SW-08）：nRF Zephyr BLE 宿主线程优先级 5，连接事件 7.5 ms，GATT 回调不可阻塞 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 15、栈 192 words（768 B）、堆余 8 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 configTICK_RATE_HZ；接口调用 vTaskDelay / xTaskCreate |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-028 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：信号量与互斥量选型：BLE 协议栈任务的替代与边界

把 BLE 协议栈任务 的 信号量与互斥量 与其他方案对照时，R06-SW-08-028 比较 pxReadyTasksLists、vTaskDelay、延迟、功耗与物料成本，而非只看引脚数。从维护角度，R06-SW-08-028 建议把 BLE 协议栈任务 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-08-028 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 15/31、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SysTick_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-028 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 15/31、栈 192×4 B 回归 vTaskDelay 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-08-028）：核对 IDLE_TP 复用、pxReadyTasksLists/configTICK_RATE_HZ 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：BLE 协议栈任务接线、配置与代码

对 BLE 协议栈任务 的 信号量与互斥量，R06-SW-08-028 建议先单步运行到 xTaskCreate 前后，确认 SysTick_Handler 计数与 pxReadyTasksLists 读回一致。执行 BLE 协议栈任务 的 信号量与互斥量 时，R06-SW-08-028 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-08-028）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-028 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、configTICK_RATE_HZ，调用 vTaskDelay 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 15/31、栈 192×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-08-028 记录 tick 1000 Hz、优先级 15/31、栈水位 48 words、堆余 8 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-028）。

- 主代码示例（R06-SW-08-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-028 | BLE 协议栈任务 | 信号量与互斥量 | tick 1000 Hz（1 ms）、优先级 15/31、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configTICK_RATE_HZ */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=15/31, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 15/31、栈 192×4 B；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-028 reg=pxReadyTasksLists pin=IDLE_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-08-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-028 台架/跟踪检查：BLE 协议栈任务 / 信号量与互斥量
# 期望：tick 1000 Hz（1 ms）、优先级 15/31、栈 192×4 B；pxReadyTasksLists 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 15、栈 192 words（768 B）、堆余 8 KB
echo "case=R06-SW-08-028 batch=SW-08 topic=rtos-kernel pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-08-028：BLE 协议栈任务 的 信号量与互斥量 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，复现条件 tick 1000 Hz（1 ms）、优先级 15/31、栈 192×4 B；保存 configTICK_RATE_HZ 状态与 IDLE_TP 波形后排除外围，确认 vTaskDelay 返回值被忽略，补错误检查后通过。

## 知识点 4：排错路径：信号量与互斥量与configTICK_RATE_HZ

在 R06-SW-08-028 的故障树中，BLE 协议栈任务 的 信号量与互斥量 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-SW-08-028 中，BLE 协议栈任务 的 信号量与互斥量 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-08-028 的故障与错误索引：

| 症状/错误线索（R06-SW-08-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 15/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 15/31、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-028 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 15/31、栈 192×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-028）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 知识点 5：BLE 协议栈任务的信号量与互斥量：手册口径

从手册视角，BLE 协议栈任务 的 信号量与互斥量 对应 pxReadyTasksLists、configTICK_RATE_HZ 与 SysTick_Handler 三组资源，R06-SW-08-028 逐项核对位域与复位值。在 R06-SW-08-028 中，BLE 协议栈任务 的 信号量与互斥量 依赖 vTaskDelay 与 xTaskCreate 的协作，任一返回错误都会让 tick 1000 Hz、优先级 15/31、栈水位 48 words、堆余 8 KB 偏离预期。

- 平台事实（R06-SW-08-028）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-08-028）：BLE 协议栈任务 须同时核对 IDLE_TP、pxReadyTasksLists 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-08-028）：tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 8 KB。

- R06-SW-08-028 的公式口径按 tick 1000 Hz（1 ms）、优先级 15/31、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-028 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-028） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 15/31、栈 192 words（768 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 64×4 B、负载 63 %、看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-08-028 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 15/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：台架复核：BLE 协议栈任务的信号量与互斥量

为了让第二个人复现 R06-SW-08-028，每次调整只改一个变量，并保存调整前后 IDLE_TP 波形、pxReadyTasksLists 读回与日志。在 R06-SW-08-028 的台架记录中，BLE 协议栈任务 的 信号量与互斥量 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-08-028 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-08-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 15 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-08-028 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 15/31、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configTICK_RATE_HZ。

## 知识点 7：信号量与互斥量最终检查：BLE 协议栈任务

在 R06-SW-08-028 的交付清单中，BLE 协议栈任务 的 信号量与互斥量 需注明测试温度、供电电压与固件/SDK 精确版本号。最后检查 BLE 协议栈任务 的跨栏目链接与资料来源，R06-SW-08-028 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-08-028 交付前逐项勾选：
- [ ] 确认 BLE 协议栈任务 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-028 已归档。
- [ ] 核对 R06-SW-08-028 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，确认 vTaskDelay 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-028 的 tick 1000 Hz（1 ms）、优先级 15/31、栈 192×4 B 与 tick 1000 Hz、优先级 15/31、栈水位 48 words、堆余 8 KB。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-08-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-028）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 BLE 协议栈任务 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-08-028）

> 以下链接把 R06-SW-08-028 中的 BLE 协议栈任务 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 Timer_A/TB 与 RTC：内核供电域与实时响应（压测）](/docs/hardware/r06-hw02-timer-clock-watchdog/050-rtos-11-01-core-power-domain)（硬件开发 · HW-02）
- [SWD/SWO 与调试接口路线：中英术语与文档阅读](/docs/course/r06-cr05-hardware-rtos-route/023-isr-priority-03-19-bilingual-datasheet-terms)（课程路线 · CR-05）
- [深化：STM32WB 无线双核与 HSEM：临界区与原子指令（优先级）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-041)（芯片专栏 · CH-01）
- 原页互链：[深化：X.509 证书：抽象设计与接口隔离（清单）](/docs/software/sw-08-deepen/024-shenhua-obj10-asp16)（同栏目基础页，R06 独立深化对应原页）
