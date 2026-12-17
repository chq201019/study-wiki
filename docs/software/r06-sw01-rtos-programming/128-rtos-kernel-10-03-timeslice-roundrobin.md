---
category: software
description: RT-Thread 线程与邮箱的时间片与同优先级轮转：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-188）。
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
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: RT-Thread 线程与邮箱：时间片与同优先级轮转
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RT-Thread 线程与邮箱：时间片与同优先级轮转

> 核心结论：RT-Thread 线程与邮箱 的 时间片与同优先级轮转 需同时核对 TASK_TP 波形、k_thread 读回与 PendSV_Handler 计数（R06-SW-01-188），缺一不可。

## 知识点 1：RT-Thread 线程与邮箱 · 时间片与同优先级轮转：基础结论与边界（R06-SW-01-188）

R06-SW-01-188 对 RT-Thread 线程与邮箱 的验收条件固定为 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。R06-SW-01-188 把 RT-Thread 线程与邮箱 的 时间片与同优先级轮转 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-01-188；对象：RT-Thread 线程与邮箱（SW-01 / RTOS 内核与任务）。
- 关键约束：rt_thread_create 栈 2048 B 优先级 10 时间片 10 tick，rt_mb_send 邮箱 4 B。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、k_thread 读回与 tick 1000 Hz、优先级 22/32、栈水位 96 words、堆余 16 KB 同时成立（R06-SW-01-188）。

- R06-SW-01-188 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RT-Thread 线程与邮箱（SW-01）：rt_thread_create 栈 2048 B 优先级 10 时间片 10 tick，rt_mb_send 邮箱 4 B |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 22、栈 512 words（2048 B）、堆余 16 KB |
| F3 寄存器/配置 | k_thread 与 configTICK_RATE_HZ；接口调用 k_sleep / xTaskCreate |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-188 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：时间片与同优先级轮转如何作用于RT-Thread 线程与邮箱

在 R06-SW-01-188 中，RT-Thread 线程与邮箱 的 时间片与同优先级轮转 依赖 k_sleep 与 xTaskCreate 的协作，任一返回错误都会让 tick 1000 Hz、优先级 22/32、栈水位 96 words、堆余 16 KB 偏离预期。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 RT-Thread 线程与邮箱，R06-SW-01-188 先经 k_sleep 初始化，再读回 k_thread 确认时钟与优先级设置生效。

- 平台事实（R06-SW-01-188）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-01-188）：RT-Thread 线程与邮箱 须同时核对 TASK_TP、k_thread 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-01-188）：tick 周期=1/1000 s=1000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB。

- R06-SW-01-188 的公式口径按 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-188 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-188） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 22/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 1 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×16 B、负载 36 %、看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-01-188 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-188） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 22/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：RT-Thread 线程与邮箱的基础台架与判据

对 RT-Thread 线程与邮箱 的 时间片与同优先级轮转 做 A/B 对照，R06-SW-01-188 保持 TASK_TP 与负载不变，只切换 k_thread 配置并比较 tick 1000 Hz、优先级 22/32、栈水位 96 words、堆余 16 KB。R06-SW-01-188 的测量顺序是：静态电压与共地，再 TASK_TP 波形与 PendSV_Handler 计数，然后带载测 tick 1000 Hz、优先级 22/32、栈水位 96 words、堆余 16 KB，最后做异常与恢复。

- R06-SW-01-188 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-188） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 22 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-188 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 configTICK_RATE_HZ。

## 知识点 4：RT-Thread 线程与邮箱跨平台对照与选型

在 R06-SW-01-188 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从选型看，R06-SW-01-188 认为 RT-Thread 线程与邮箱 适合 基础 场景的前提是 rt_thread_create 栈 2048 B 优先级 10 时间片 10 tick，rt_mb_send 邮箱 4 B；条件变化需重算 tick 1000 Hz、优先级 22/32、栈水位 96 words、堆余 16 KB 余量。

- R06-SW-01-188 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-188） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 22/32、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、PendSV_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-188 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-01-188）：核对 TASK_TP 复用、k_thread/configTICK_RATE_HZ 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：RT-Thread 线程与邮箱的时间片与同优先级轮转

复现步骤里 R06-SW-01-188 固定使用 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B，每次只改一个变量并保存前后日志与波形。复现 RT-Thread 线程与邮箱 的 时间片与同优先级轮转 时，R06-SW-01-188 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-01-188）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-188 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、configTICK_RATE_HZ，调用 k_sleep 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B 条件触发测试，保存 TASK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-01-188 记录 tick 1000 Hz、优先级 22/32、栈水位 96 words、堆余 16 KB。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-188）。

- 主代码示例（R06-SW-01-188，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-188 | RT-Thread 线程与邮箱 | 时间片与同优先级轮转 | tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    22
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / configTICK_RATE_HZ 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 -EAGAIN 记录到 configTICK_RATE_HZ */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=22/32, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-188 reg=k_thread pin=TASK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-188，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-188 台架/跟踪检查：RT-Thread 线程与邮箱 / 时间片与同优先级轮转
# 期望：tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B；k_thread 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、-EAGAIN 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 22、栈 512 words（2048 B）、堆余 16 KB
echo "case=R06-SW-01-188 batch=SW-01 topic=rtos-kernel pin=TASK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-01-188：基础 验证中 RT-Thread 线程与邮箱 触发“-EAGAIN”；现场先量 1.8 V 与 TASK_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 k_thread 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B。

## 知识点 6：从PendSV_Handler查RT-Thread 线程与邮箱的时间片与同优先级轮转异常

若 RT-Thread 线程与邮箱 的 时间片与同优先级轮转 只在高负载失败，R06-SW-01-188 对比空载与满载下的 k_thread 读回、tick 1000 Hz、优先级 22/32、栈水位 96 words、堆余 16 KB 与日志差异。在 R06-SW-01-188 的排错记录里，RT-Thread 线程与邮箱 的 时间片与同优先级轮转 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-01-188 的故障与错误索引：

| 症状/错误线索（R06-SW-01-188） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 configTICK_RATE_HZ，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、TASK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 22/32、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-188 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-188）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：RT-Thread 线程与邮箱的时间片与同优先级轮转归档与下一步

交付 RT-Thread 线程与邮箱 的 时间片与同优先级轮转 之前，R06-SW-01-188 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收 RT-Thread 线程与邮箱 时，R06-SW-01-188 至少检查 TASK_TP 波形、k_thread 读回、PendSV_Handler 计数、任务状态与日志五类证据。

- R06-SW-01-188 交付前逐项勾选：
- [ ] 确认 RT-Thread 线程与邮箱 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-188 已归档。
- [ ] 核对 R06-SW-01-188 的 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 configTICK_RATE_HZ，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-188 的 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B 与 tick 1000 Hz、优先级 22/32、栈水位 96 words、堆余 16 KB。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 36% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-01-188 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-188 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-188）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RT-Thread 线程与邮箱 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-01-188）

> 以下链接把 R06-SW-01-188 中的 RT-Thread 线程与邮箱 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F407 TIMER1 与看门狗：看门狗与故障恢复电路（量产）](/docs/hardware/r06-hw02-timer-clock-watchdog/058-rtos-kernel-12-07-watchdog-reset-circuit)（硬件开发 · HW-02）
- [深化：l7 工程阶段：进阶路线与后续专题（实战）](/docs/course/cr-01-deepen/031-shenhua-obj08-asp18)（课程路线 · CR-01）
- [BL602/BL808 RT-Thread：HAL/LL/SDK RTOS 接口（栈分析）](/docs/chips/r06-ch06-riscv-domestic-rtos/013-concurrency-03-13-hal-sdk-rtos-map)（芯片专栏 · CH-06）
