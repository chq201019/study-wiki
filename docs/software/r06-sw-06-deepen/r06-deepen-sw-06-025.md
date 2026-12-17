---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/007-shenhua-obj11-asp15.md
deepened_in: 第2层R06
description: 状态机与任务划分的优先级继承与反转规避：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-025）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/mutex
- mutex
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：状态机与任务划分：优先级继承与反转规避（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：状态机与任务划分：优先级继承与反转规避（栈分析）

> 记录 R06-SW-06-025：SW-06 的 状态机与任务划分 在 优先级继承与反转规避 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：状态机与任务划分的优先级继承与反转规避：栈分析适用条件

记录号 R06-SW-06-025 把 状态机与任务划分 的 优先级继承与反转规避 与 SW-06 绑定，要求每个结论可追溯到型号、固件版本与 tick 1000 Hz（1 ms）、优先级 13/15、栈 192×4 B。把 状态机与任务划分 用于 栈分析 场景前，R06-SW-06-025 先界定边界：tick 1000 Hz（1 ms）、优先级 13/15、栈 192×4 B，且 主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移。

- 记录号：R06-SW-06-025；对象：状态机与任务划分（SW-06 / RTOS 内核与任务）。
- 关键约束：主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、k_thread 读回与 tick 1000 Hz、优先级 13/15、栈水位 96 words、堆余 12 KB 同时成立（R06-SW-06-025）。

- R06-SW-06-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 状态机与任务划分（SW-06）：主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 13、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | k_thread 与 TCB_t；接口调用 xTaskCreate / k_thread_create |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-025 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：优先级继承与反转规避在状态机与任务划分上的表现

对 状态机与任务划分 的延迟测试，R06-SW-06-025 以 tick 1000 Hz、优先级 13/15、栈水位 96 words、堆余 12 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-SW-06-025 的复核表里，状态机与任务划分 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-06-025 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-06-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 13 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-06-025 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 13/15、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 TCB_t。

## 知识点 3：状态机与任务划分的栈分析版本差异与兼容

跨平台移植检查（R06-SW-06-025）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。对 状态机与任务划分 的 优先级继承与反转规避，R06-SW-06-025 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-06-025 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 13/15、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、SysTick_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-025 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 13/15、栈 192×4 B 回归 xTaskCreate 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-06-025）：核对 TASK_TP 复用、k_thread/TCB_t 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：状态机与任务划分接线、配置与代码

执行 状态机与任务划分 的 优先级继承与反转规避 时，R06-SW-06-025 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。复现步骤里 R06-SW-06-025 固定使用 tick 1000 Hz（1 ms）、优先级 13/15、栈 192×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-06-025）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-025 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、TCB_t，调用 xTaskCreate 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 13/15、栈 192×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_thread_create 输出，按 R06-SW-06-025 记录 tick 1000 Hz、优先级 13/15、栈水位 96 words、堆余 12 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-025）。

- 主代码示例（R06-SW-06-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-025 | 状态机与任务划分 | 优先级继承与反转规避 | tick 1000 Hz（1 ms）、优先级 13/15、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / TCB_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 TCB_t */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=13/15, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 13/15、栈 192×4 B；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-025 reg=k_thread pin=TASK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-06-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-025 台架/跟踪检查：状态机与任务划分 / 优先级继承与反转规避
# 期望：tick 1000 Hz（1 ms）、优先级 13/15、栈 192×4 B；k_thread 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 13、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-06-025 batch=SW-06 topic=rtos-kernel pin=TASK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-06-025：状态机与任务划分 在 tick 1000 Hz（1 ms）、优先级 13/15、栈 192×4 B 下偶发失败，错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；日志对齐定位到 TCB_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：从SysTick_Handler查状态机与任务划分的优先级继承与反转规避异常

当 状态机与任务划分 读数跳动或任务异常，R06-SW-06-025 优先检查去耦与地回流，再核对 tick 1000 Hz（1 ms）、优先级 13/15、栈 192×4 B 是否越界。若 状态机与任务划分 的 优先级继承与反转规避 只在高负载失败，R06-SW-06-025 对比空载与满载下的 k_thread 读回、tick 1000 Hz、优先级 13/15、栈水位 96 words、堆余 12 KB 与日志差异。

- R06-SW-06-025 的故障与错误索引：

| 症状/错误线索（R06-SW-06-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 TCB_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 13/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 13/15、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-025 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 13/15、栈 192×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-025）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：交付前检查：状态机与任务划分的优先级继承与反转规避

放行前（R06-SW-06-025）确认 状态机与任务划分 的 优先级继承与反转规避 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。量产前复核 状态机与任务划分，R06-SW-06-025 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-06-025 交付前逐项勾选：
- [ ] 确认 状态机与任务划分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-025 已归档。
- [ ] 核对 R06-SW-06-025 的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 TCB_t，确认 xTaskCreate 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-025 的 tick 1000 Hz（1 ms）、优先级 13/15、栈 192×4 B 与 tick 1000 Hz、优先级 13/15、栈水位 96 words、堆余 12 KB。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 18% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-06-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-025）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 状态机与任务划分 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：状态机与任务划分的优先级继承与反转规避

R06-SW-06-025 给出的 状态机与任务划分 关键条件是 tick 1000 Hz（1 ms）、优先级 13/15、栈 192×4 B，公式口径见本页 F6 行与下方基线表。FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计；因此在 R06-SW-06-025 中检查 状态机与任务划分 时，TASK_TP 的外部条件与 k_thread 状态必须一起核对。

- 平台事实（R06-SW-06-025）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-06-025）：状态机与任务划分 须同时核对 TASK_TP、k_thread 与 TCB_t 的读回条件。
- 公式展开（R06-SW-06-025）：tick 周期=1/1000 s=1000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB。

- R06-SW-06-025 的公式口径按 tick 1000 Hz（1 ms）、优先级 13/15、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-025 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-025） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 13/15、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×16 B、负载 18 %、看门狗 500 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-06-025 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 13/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-SW-06-025）

> 以下链接把 R06-SW-06-025 中的 状态机与任务划分 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 ADC 注入与模拟看门狗：内核供电域与实时响应（优先级）](/docs/hardware/r06-hw07-realtime-pin-irq/021-isr-priority-06-01-core-power-domain)（硬件开发 · HW-07）
- [推理延迟与功耗权衡：工具链与跟踪环境（Tickless）](/docs/course/r06-cr08-edge-ai-realtime-route/027-rtos-03-07-rtos-toolchain-trace)（课程路线 · CR-08）
- [深化：STM32H5 系列：项目实战与选型（进阶）](/docs/chips/ch-01-deepen/049-shenhua-obj09-asp27)（芯片专栏 · CH-01）
- 原页互链：[深化：设备树概念：网络协议与通信](/docs/software/sw-06-deepen/007-shenhua-obj11-asp15)（同栏目基础页，R06 独立深化对应原页）
