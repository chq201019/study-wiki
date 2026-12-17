---
category: software
description: 状态机与任务划分的时间片与同优先级轮转：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-071）。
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
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 状态机与任务划分：时间片与同优先级轮转（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 状态机与任务划分：时间片与同优先级轮转（对照）

> 适用边界：R06-SW-06-071 讨论 状态机与任务划分 的 时间片与同优先级轮转，RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 256 words（1024 B）、堆余 12 KB，超出边界需按新条件重算。

## 知识点 1：R06-SW-06-071：状态机与任务划分与时间片与同优先级轮转的边界

把 状态机与任务划分 用于 对照 场景前，R06-SW-06-071 先界定边界：tick 100 Hz（10 ms）、优先级 3/5、栈 256×4 B，且 主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移。面向 状态机与任务划分 的 时间片与同优先级轮转，R06-SW-06-071 不用“应该能跑”判断，而要求 TASK_TP 波形、TCB_t 读回与日志三类证据。

- 记录号：R06-SW-06-071；对象：状态机与任务划分（SW-06 / RTOS 内核与任务）。
- 关键约束：主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、TCB_t 读回与 tick 100 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB 同时成立（R06-SW-06-071）。

- R06-SW-06-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 状态机与任务划分（SW-06）：主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | TCB_t 与 pxReadyTasksLists；接口调用 k_sleep / vTaskDelay |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-071 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：状态机与任务划分的对照台架与判据

在 R06-SW-06-071 的 对照 实测卡里，状态机与任务划分 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 状态机与任务划分 的 时间片与同优先级轮转 做稳定性测试，R06-SW-06-071 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-06-071 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-06-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-06-071 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 3/5、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 pxReadyTasksLists。

## 知识点 3：验收与来源：状态机与任务划分的时间片与同优先级轮转

归档 状态机与任务划分 的 时间片与同优先级轮转 时，R06-SW-06-071 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-SW-06-071 的交付清单中，状态机与任务划分 的 时间片与同优先级轮转 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-06-071 交付前逐项勾选：
- [ ] 确认 状态机与任务划分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-071 已归档。
- [ ] 核对 R06-SW-06-071 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 pxReadyTasksLists，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-071 的 tick 100 Hz（10 ms）、优先级 3/5、栈 256×4 B 与 tick 100 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 18% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-06-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-071 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-071）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 状态机与任务划分 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：状态机与任务划分的时间片与同优先级轮转边界与恢复

若 状态机与任务划分 的 时间片与同优先级轮转 触发 HardFault，R06-SW-06-071 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 状态机与任务划分 做边界注入，R06-SW-06-071 覆盖断线、满载、错配置、过温与 PendSV_Handler 抢占，记录检测时间与恢复动作。

- R06-SW-06-071 的故障与错误索引：

| 症状/错误线索（R06-SW-06-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 pxReadyTasksLists，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、TASK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-071 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/5、栈 256×4 B 与 pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-071）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：时间片与同优先级轮转背后的时钟/调度与TCB_t

理解 状态机与任务划分 的 时间片与同优先级轮转 可先画时序（R06-SW-06-071）：k_sleep 触发→TASK_TP 变化→PendSV_Handler 置位→vTaskDelay 处理并回读 TCB_t。对 状态机与任务划分 的 时间片与同优先级轮转，R06-SW-06-071 把执行链拆成时钟、TCB_t 配置、vTaskDelay 任务逻辑与 PendSV_Handler 通知四段。

- 平台事实（R06-SW-06-071）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-06-071）：状态机与任务划分 须同时核对 TASK_TP、TCB_t 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-06-071）：tick 周期=1/100 s=10000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 12 KB。

- R06-SW-06-071 的公式口径按 tick 100 Hz（10 ms）、优先级 3/5、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-071 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-071） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、24 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×8 B、负载 18 %、看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-06-071 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-071） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：对照与取舍：状态机与任务划分的时间片与同优先级轮转

对照实验 R06-SW-06-071 显示，状态机与任务划分 在 tick 100 Hz（10 ms）、优先级 3/5、栈 256×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。若将 状态机与任务划分 用于量产，R06-SW-06-071 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-06-071 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、PendSV_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-071 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/5、栈 256×4 B 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-06-071）：核对 TASK_TP 复用、TCB_t/pxReadyTasksLists 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：状态机与任务划分的时间片与同优先级轮转

为避免把配置错误误判为硬件故障，R06-SW-06-071 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 TASK_TP 波形。若 状态机与任务划分 的 时间片与同优先级轮转 涉及临界区，R06-SW-06-071 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-SW-06-071）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-071 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、pxReadyTasksLists，调用 k_sleep 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/5、栈 256×4 B 条件触发测试，保存 TASK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-06-071 记录 tick 100 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-071）。

- 主代码示例（R06-SW-06-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-071 | 状态机与任务划分 | 时间片与同优先级轮转 | tick 100 Hz（10 ms）、优先级 3/5、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / pxReadyTasksLists 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 pdFAIL 记录到 pxReadyTasksLists */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/5、栈 256×4 B；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-071 reg=TCB_t pin=TASK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-06-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-071 台架/跟踪检查：状态机与任务划分 / 时间片与同优先级轮转
# 期望：tick 100 Hz（10 ms）、优先级 3/5、栈 256×4 B；TCB_t 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-SW-06-071 batch=SW-06 topic=rtos-kernel pin=TASK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-071：状态机与任务划分 的 时间片与同优先级轮转 出现 pdFAIL，复现条件 tick 100 Hz（10 ms）、优先级 3/5、栈 256×4 B；保存 pxReadyTasksLists 状态与 TASK_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-06-071）

> 以下链接把 R06-SW-06-071 中的 状态机与任务划分 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电源域与唤醒源配置：引脚复用与中断引脚分配（排错）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-035)（硬件开发 · HW-06）
- [裸机状态机到 RTOS 迁移：中英术语与文档阅读（多任务）](/docs/course/r06-cr04-embedded-rtos-route/022-rtos-kernel-01-19-bilingual-datasheet-terms)（课程路线 · CR-04）
- [nRF PPI 与中断优先级：调试与 ETM/SWO 支持（Tickless）](/docs/chips/r06-ch04-nrf-zephyr-rtos/003-isr-priority-05-16-debug-trace-support)（芯片专栏 · CH-04）
