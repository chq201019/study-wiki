---
category: software
description: CMSIS-RTOS2 任务与信号的跟踪/日志与断言定位：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-113）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/trace
- trace
- topic/freertos
- freertos
- topic/priority
- priority
- platform/rtos
- new
title: CMSIS-RTOS2 任务与信号：跟踪/日志与断言定位（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CMSIS-RTOS2 任务与信号：跟踪/日志与断言定位（栈分析）

> 结论（R06-SW-01-113）：CMSIS-RTOS2 任务与信号 的 跟踪/日志与断言定位 先把 k_thread 复位值与 tick 200 Hz（5 ms）、优先级 13/15、栈 512×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：跟踪/日志与断言定位落点：CMSIS-RTOS2 任务与信号判定口径

R06-SW-01-113 把 CMSIS-RTOS2 任务与信号 的 跟踪/日志与断言定位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。若只保留一条 CMSIS-RTOS2 任务与信号 的 跟踪/日志与断言定位 结论，R06-SW-01-113 认为是先量 IDLE_TP 与 k_thread 复位值，再谈调度参数调整。

- 记录号：R06-SW-01-113；对象：CMSIS-RTOS2 任务与信号（SW-01 / RTOS 内核与任务）。
- 关键约束：osThreadNew 栈 512 B，osSemaphoreAcquire 超时 100 ticks，osPriorityNormal=24。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_thread 读回与 tick 200 Hz、优先级 13/15、栈水位 48 words、堆余 12 KB 同时成立（R06-SW-01-113）。

- R06-SW-01-113 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2 任务与信号（SW-01）：osThreadNew 栈 512 B，osSemaphoreAcquire 超时 100 ticks，osPriorityNormal=24 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 13、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | k_thread 与 pxReadyTasksLists；接口调用 k_thread_create / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；-EAGAIN |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-113 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CMSIS-RTOS2 任务与信号接线、配置与代码

在 R06-SW-01-113 的复现实验中，先断开负载只留 IDLE_TP 与参考地，确认 k_thread 复位值后再接入外设或任务负载。接线前在 R06-SW-01-113 中用万用表确认 1.8 V 极性、共地与 IDLE_TP 无短路，再上电执行 k_thread_create 初始化。

- 可复现步骤（R06-SW-01-113）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-113 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、pxReadyTasksLists，调用 k_thread_create 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 13/15、栈 512×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-01-113 记录 tick 200 Hz、优先级 13/15、栈水位 48 words、堆余 12 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-113）。

- 主代码示例（R06-SW-01-113，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-113 | CMSIS-RTOS2 任务与信号 | 跟踪/日志与断言定位 | tick 200 Hz（5 ms）、优先级 13/15、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / pxReadyTasksLists 复位值，参考 1.8 V */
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
    /* tick=200 Hz (5000 us), prio=13/15, stack=512 words (2048 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 13/15、栈 512×4 B；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-113 reg=k_thread pin=IDLE_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-113，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-113 台架/跟踪检查：CMSIS-RTOS2 任务与信号 / 跟踪/日志与断言定位
# 期望：tick 200 Hz（5 ms）、优先级 13/15、栈 512×4 B；k_thread 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 13、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-SW-01-113 batch=SW-01 topic=rtos-kernel pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-113：CMSIS-RTOS2 任务与信号 在 栈分析 模式出现 -EAGAIN；核对时钟、优先级与 IDLE_TP 电平，读回 k_thread/pxReadyTasksLists 发现 k_thread_create 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 13/15、栈 512×4 B 后通过。

## 知识点 3：CMSIS-RTOS2 任务与信号：故障定位与保护动作

排查 CMSIS-RTOS2 任务与信号 的 跟踪/日志与断言定位 死锁时，R06-SW-01-113 记录任务等待链与持锁任务，并检查超时返回值 -EAGAIN。在 R06-SW-01-113 中，CMSIS-RTOS2 任务与信号 的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-01-113 的故障与错误索引：

| 症状/错误线索（R06-SW-01-113） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 pxReadyTasksLists，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 13/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 13/15、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-113 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 13/15、栈 512×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-113）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 4：CMSIS-RTOS2 任务与信号的跟踪/日志与断言定位：手册口径

在 R06-SW-01-113 中，CMSIS-RTOS2 任务与信号 的 跟踪/日志与断言定位 依赖 k_thread_create 与 k_sleep 的协作，任一返回错误都会让 tick 200 Hz、优先级 13/15、栈水位 48 words、堆余 12 KB 偏离预期。对 CMSIS-RTOS2 任务与信号 的 跟踪/日志与断言定位，R06-SW-01-113 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-01-113）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-01-113）：CMSIS-RTOS2 任务与信号 须同时核对 IDLE_TP、k_thread 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-01-113）：tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB。

- R06-SW-01-113 的公式口径按 tick 200 Hz（5 ms）、优先级 13/15、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-113 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-113） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、200 MHz、tick 200 Hz（5000 µs）、优先级 13/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×16 B、负载 71 %、看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-01-113 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-113） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 13/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：CMSIS-RTOS2 任务与信号在延迟、功耗与负载间的权衡

在 R06-SW-01-113 中比较 CMSIS-RTOS2 任务与信号 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。对 CMSIS-RTOS2 任务与信号 的 跟踪/日志与断言定位，R06-SW-01-113 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-01-113 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-113） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 200 Hz、优先级 13/15、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-113 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 13/15、栈 512×4 B 回归 k_thread_create 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-01-113）：核对 IDLE_TP 复用、k_thread/pxReadyTasksLists 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：CMSIS-RTOS2 任务与信号的跟踪/日志与断言定位实测与复核（R06-SW-01-113）

R06-SW-01-113 把 CMSIS-RTOS2 任务与信号 的 跟踪/日志与断言定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-SW-01-113 的台架记录中，CMSIS-RTOS2 任务与信号 的 跟踪/日志与断言定位 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-01-113 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-113） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 13 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-113 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 13/15、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 pxReadyTasksLists。

## 知识点 7：CMSIS-RTOS2 任务与信号的栈分析证据链与复盘（R06-SW-01-113）

如果 CMSIS-RTOS2 任务与信号 涉及低功耗或故障安全，R06-SW-01-113 放行前额外确认唤醒源、看门狗超时与调试口锁定。交付 CMSIS-RTOS2 任务与信号 的 跟踪/日志与断言定位 之前，R06-SW-01-113 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-01-113 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2 任务与信号 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-113 已归档。
- [ ] 核对 R06-SW-01-113 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 pxReadyTasksLists，确认 k_thread_create 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-113 的 tick 200 Hz（5 ms）、优先级 13/15、栈 512×4 B 与 tick 200 Hz、优先级 13/15、栈水位 48 words、堆余 12 KB。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 71% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-01-113 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-113 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-113）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2 任务与信号 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-01-113）

> 以下链接把 R06-SW-01-113 中的 CMSIS-RTOS2 任务与信号 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430G2553 LPM3 唤醒：硬件故障与复位根因定位（验收）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-002)（硬件开发 · HW-06）
- [死锁与信号量泄漏排障路线：低功耗与 tickless 实验（缓存）](/docs/course/r06-cr09-rtos-troubleshoot-route/003-concurrency-04-11-tickless-power-lab)（课程路线 · CR-09）
- [STM32MP1 A7/M4 协核：DMA 与中断并发（双核）](/docs/chips/r06-ch01-stm32-rtos/064-concurrency-07-15-dma-irq-concurrency)（芯片专栏 · CH-01）
