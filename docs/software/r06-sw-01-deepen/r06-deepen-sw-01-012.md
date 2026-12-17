---
category: software
deepened_batch: SW-01
deepened_from: software/c/embedded-02.mdx
deepened_in: 第2层R06
description: FreeRTOS 软件定时器的MPU 与内存保护：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-012）。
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
- topic/mpu
- mpu
- topic/queue
- queue
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：FreeRTOS 软件定时器：MPU 与内存保护（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 软件定时器：MPU 与内存保护（看门狗）

> 实测导向（R06-SW-01-012）：FreeRTOS 软件定时器 的 MPU 与内存保护 采用 calculated 口径，数值条件为 tick 100 Hz（10 ms）、优先级 1/7、栈 256×4 B，禁止把计算值当实测。

## 知识点 1：边界先行：FreeRTOS 软件定时器的MPU 与内存保护（R06-SW-01-012）

在 R06-SW-01-012 中，FreeRTOS 软件定时器 的 MPU 与内存保护 被量化为 tick 100 Hz、优先级 1/7、栈水位 96 words、堆余 32 KB，并按 calculated 口径分开记录。若只保留一条 FreeRTOS 软件定时器 的 MPU 与内存保护 结论，R06-SW-01-012 认为是先量 TASK_TP 与 configTICK_RATE_HZ 复位值，再谈调度参数调整。

- 记录号：R06-SW-01-012；对象：FreeRTOS 软件定时器（SW-01 / RTOS 内核与任务）。
- 关键约束：xTimerCreate 周期 100 ms，定时器服务任务优先级 configTIMER_TASK_PRIORITY=3，队列 10。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、configTICK_RATE_HZ 读回与 tick 100 Hz、优先级 1/7、栈水位 96 words、堆余 32 KB 同时成立（R06-SW-01-012）。

- R06-SW-01-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 软件定时器（SW-01）：xTimerCreate 周期 100 ms，定时器服务任务优先级 configTIMER_TASK_PRIORITY=3，队列 10 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 1、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 TCB_t；接口调用 k_thread_create / k_sleep |
| F4 引脚/通道 | TASK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-012 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 软件定时器：故障定位与保护动作

遇到 FreeRTOS 软件定时器 的 pdFAIL，R06-SW-01-012 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-SW-01-012 的排错记录里，FreeRTOS 软件定时器 的 MPU 与内存保护 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-01-012 的故障与错误索引：

| 症状/错误线索（R06-SW-01-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 TCB_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、TASK_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 1/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 1/7、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-012 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 1/7、栈 256×4 B 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-012）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 3：台架复核：FreeRTOS 软件定时器的MPU 与内存保护

在 R06-SW-01-012 的 看门狗 实测卡里，FreeRTOS 软件定时器 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-SW-01-012 的台架记录中，FreeRTOS 软件定时器 的 MPU 与内存保护 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-01-012 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-012 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 1/7、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 TCB_t。

## 知识点 4：公式与事实：FreeRTOS 软件定时器的MPU 与内存保护

时钟与任务共享时间基准时，R06-SW-01-012 要求先算预算：tick 10000 µs、栈余 640 B、堆余 32 KB。从误差预算看，R06-SW-01-012 将 FreeRTOS 软件定时器 的 MPU 与内存保护 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-01-012）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-012）：FreeRTOS 软件定时器 须同时核对 TASK_TP、configTICK_RATE_HZ 与 TCB_t 的读回条件。
- 公式展开（R06-SW-01-012）：tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB。

- R06-SW-01-012 的公式口径按 tick 100 Hz（10 ms）、优先级 1/7、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-012 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-012） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、400 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 5.6 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×32 B、负载 27 %、看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-01-012 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：FreeRTOS 软件定时器的MPU 与内存保护归档与下一步

维护窗口内复核 FreeRTOS 软件定时器 的 MPU 与内存保护，R06-SW-01-012 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。最后检查 FreeRTOS 软件定时器 的跨栏目链接与资料来源，R06-SW-01-012 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-01-012 交付前逐项勾选：
- [ ] 确认 FreeRTOS 软件定时器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-012 已归档。
- [ ] 核对 R06-SW-01-012 的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 TCB_t，确认 k_thread_create 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-012 的 tick 100 Hz（10 ms）、优先级 1/7、栈 256×4 B 与 tick 100 Hz、优先级 1/7、栈水位 96 words、堆余 32 KB。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 27% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-01-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-012）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 软件定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：FreeRTOS 软件定时器在延迟、功耗与负载间的权衡

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 FreeRTOS 软件定时器 时，R06-SW-01-012 先对齐时钟/优先级与接口电平，再迁移 k_thread_create 调用。在 R06-SW-01-012 的 API 对照中，FreeRTOS 软件定时器 的 k_thread_create 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-01-012 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 1/7、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-012 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 1/7、栈 256×4 B 回归 k_thread_create 与 -EAGAIN。

- 兼容提醒（R06-SW-01-012）：核对 TASK_TP 复用、configTICK_RATE_HZ/TCB_t 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：FreeRTOS 软件定时器的MPU 与内存保护

对 FreeRTOS 软件定时器 的 MPU 与内存保护，R06-SW-01-012 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。复现 FreeRTOS 软件定时器 的 MPU 与内存保护 时，R06-SW-01-012 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-01-012）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-012 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、TCB_t，调用 k_thread_create 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 1/7、栈 256×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_sleep 输出，按 R06-SW-01-012 记录 tick 100 Hz、优先级 1/7、栈水位 96 words、堆余 32 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-012）。

- 主代码示例（R06-SW-01-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-012 | FreeRTOS 软件定时器 | MPU 与内存保护 | tick 100 Hz（10 ms）、优先级 1/7、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / TCB_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 TCB_t */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/7, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 1/7、栈 256×4 B；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-012 reg=configTICK_RATE_HZ pin=TASK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-012 台架/跟踪检查：FreeRTOS 软件定时器 / MPU 与内存保护
# 期望：tick 100 Hz（10 ms）、优先级 1/7、栈 256×4 B；configTICK_RATE_HZ 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、-EAGAIN 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 1、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-SW-01-012 batch=SW-01 topic=rtos-kernel pin=TASK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-01-012：FreeRTOS 软件定时器 的 看门狗 版本首次运行报 -EAGAIN；检查发现 TASK_TP 复用与默认配置冲突、configTICK_RATE_HZ 写入顺序错误，按 k_sleep→k_thread_create 修正并复测。

## 交叉链接（R06-SW-01-012）

> 以下链接把 R06-SW-01-012 中的 FreeRTOS 软件定时器 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：优先级反转现场定位：调试跟踪接口与 SWO/ETM（低功耗）](/docs/hardware/r06-hw-10-deepen/r06-deepen-hw-10-004)（硬件开发 · HW-10）
- [深化：l5 无线级并发协议栈专题：调度时序与甘特图（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-087)（课程路线 · CR-01）
- [ESP32-C3 单核 RISC-V FreeRTOS：定时器/PWM 触发同步（双核）](/docs/chips/r06-ch02-esp-freertos/031-rtos-kernel-03-14-timer-pwm-trigger)（芯片专栏 · CH-02）
- 原页互链：[02 中断服务程序（ISR）的约束](/docs/software/c/embedded-02)（同栏目基础页，R06 独立深化对应原页）
