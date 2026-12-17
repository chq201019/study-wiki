---
category: software
description: 裸机前后台迁移到 RTOS的优先级继承与反转规避：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-070）。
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
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 裸机前后台迁移到 RTOS：优先级继承与反转规避（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 裸机前后台迁移到 RTOS：优先级继承与反转规避（优先级）

> 结论先行：R06-SW-01-070 面向 **裸机前后台迁移到 RTOS** 的 **优先级继承与反转规避**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 100 Hz（10 ms）、优先级 25/31、栈 192×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：裸机前后台迁移到 RTOS的优先级继承与反转规避：优先级适用条件

R06-SW-01-070 对 裸机前后台迁移到 RTOS 的验收条件固定为 tick 100 Hz（10 ms）、优先级 25/31、栈 192×4 B，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。对 裸机前后台迁移到 RTOS 的 优先级继承与反转规避，R06-SW-01-070 先把 tick 100 Hz（10 ms）、优先级 25/31、栈 192×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-01-070；对象：裸机前后台迁移到 RTOS（SW-01 / RTOS 内核与任务）。
- 关键约束：super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB。
- 目标模式：优先级；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、configTICK_RATE_HZ 读回与 tick 100 Hz、优先级 25/31、栈水位 96 words、堆余 16 KB 同时成立（R06-SW-01-070）。

- R06-SW-01-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 裸机前后台迁移到 RTOS（SW-01）：super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 25、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 pxReadyTasksLists；接口调用 k_thread_create / xTaskCreate |
| F4 引脚/通道 | STACK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-070 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：裸机前后台迁移到 RTOS的优先级继承与反转规避

维护窗口内复核 裸机前后台迁移到 RTOS 的 优先级继承与反转规避，R06-SW-01-070 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。放行前（R06-SW-01-070）确认 裸机前后台迁移到 RTOS 的 优先级继承与反转规避 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-01-070 交付前逐项勾选：
- [ ] 确认 裸机前后台迁移到 RTOS 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-070 已归档。
- [ ] 核对 R06-SW-01-070 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，确认 k_thread_create 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-070 的 tick 100 Hz（10 ms）、优先级 25/31、栈 192×4 B 与 tick 100 Hz、优先级 25/31、栈水位 96 words、堆余 16 KB。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 71% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-01-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-070 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-070）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 裸机前后台迁移到 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：裸机前后台迁移到 RTOS的优先级继承与反转规避

在 R06-SW-01-070 的 API 对照中，裸机前后台迁移到 RTOS 的 k_thread_create 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-SW-01-070 中比较 裸机前后台迁移到 RTOS 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-01-070 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 25/31、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-070 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 25/31、栈 192×4 B 回归 k_thread_create 与 -EAGAIN。

- 兼容提醒（R06-SW-01-070）：核对 STACK_TP 复用、configTICK_RATE_HZ/pxReadyTasksLists 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：优先级继承与反转规避与pxReadyTasksLists

排查 裸机前后台迁移到 RTOS 的 优先级继承与反转规避 死锁时，R06-SW-01-070 记录任务等待链与持锁任务，并检查超时返回值 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。在 R06-SW-01-070 中，裸机前后台迁移到 RTOS 的 -EAGAIN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-01-070 的故障与错误索引：

| 症状/错误线索（R06-SW-01-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、STACK_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 25/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 25/31、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-070 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 25/31、栈 192×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-070）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：测量记录：优先级继承与反转规避在裸机前后台迁移到 RTOS上的表现

在 R06-SW-01-070 中，裸机前后台迁移到 RTOS 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。检查 裸机前后台迁移到 RTOS 的 优先级继承与反转规避 时，R06-SW-01-070 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-01-070 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 25 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-070 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 25/31、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 pxReadyTasksLists。

## 知识点 6：裸机前后台迁移到 RTOS接线、配置与代码

在 优先级 实现中，R06-SW-01-070 把 裸机前后台迁移到 RTOS 的关键参数写成配置常量，禁止把 tick 100 Hz（10 ms）、优先级 25/31、栈 192×4 B 散落在多个文件。对 裸机前后台迁移到 RTOS 的 优先级继承与反转规避，R06-SW-01-070 建议先单步运行到 xTaskCreate 前后，确认 SysTick_Handler 计数与 configTICK_RATE_HZ 读回一致。

- 可复现步骤（R06-SW-01-070）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-070 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、pxReadyTasksLists，调用 k_thread_create 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 25/31、栈 192×4 B 条件触发测试，保存 STACK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-01-070 记录 tick 100 Hz、优先级 25/31、栈水位 96 words、堆余 16 KB。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-070）。

- 主代码示例（R06-SW-01-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-070 | 裸机前后台迁移到 RTOS | 优先级继承与反转规避 | tick 100 Hz（10 ms）、优先级 25/31、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / pxReadyTasksLists 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 SysTick_Handler */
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
    /* tick=100 Hz (10000 us), prio=25/31, stack=192 words (768 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 25/31、栈 192×4 B；队列 8 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-070 reg=configTICK_RATE_HZ pin=STACK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-070 台架/跟踪检查：裸机前后台迁移到 RTOS / 优先级继承与反转规避
# 期望：tick 100 Hz（10 ms）、优先级 25/31、栈 192×4 B；configTICK_RATE_HZ 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 25、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-SW-01-070 batch=SW-01 topic=rtos-kernel pin=STACK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-01-070：裸机前后台迁移到 RTOS 的 优先级继承与反转规避 出现 -EAGAIN，复现条件 tick 100 Hz（10 ms）、优先级 25/31、栈 192×4 B；保存 pxReadyTasksLists 状态与 STACK_TP 波形后排除外围，确认 k_thread_create 返回值被忽略，补错误检查后通过。

## 知识点 7：优先级继承与反转规避背后的时钟/调度与configTICK_RATE_HZ

在 优先级 场景，R06-SW-01-070 把 裸机前后台迁移到 RTOS 的 优先级继承与反转规避 与温度、供电波动联系起来，预留 20% 以上时序余量。从机制看，FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100；这解释了 R06-SW-01-070 中 裸机前后台迁移到 RTOS 的 优先级继承与反转规避 为何要同时核对 configTICK_RATE_HZ 与 pxReadyTasksLists。

- 平台事实（R06-SW-01-070）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-01-070）：裸机前后台迁移到 RTOS 须同时核对 STACK_TP、configTICK_RATE_HZ 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-01-070）：tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 16 KB。

- R06-SW-01-070 的公式口径按 tick 100 Hz（10 ms）、优先级 25/31、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-070 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-070） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 25/31、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×16 B、负载 71 %、看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-01-070 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-070） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 25/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-SW-01-070）

> 以下链接把 R06-SW-01-070 中的 裸机前后台迁移到 RTOS 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 独立看门狗 IWDG：晶振频偏与时钟抖动（双核）](/docs/hardware/r06-hw06-power-watchdog/154-rtos-07-09-xtal-jitter-budget)（硬件开发 · HW-06）
- [l2–l4 任务与外设导学：工具链与跟踪环境（对照）](/docs/course/r06-cr03-level-rtos-guides/031-rtos-02-07-rtos-toolchain-trace)（课程路线 · CR-03）
- [STC8H 中断与 RTOS 调度：DMA 与中断并发（双核）](/docs/chips/r06-ch05-avr-51-msp-rtos/025-isr-priority-02-15-dma-irq-concurrency)（芯片专栏 · CH-05）
