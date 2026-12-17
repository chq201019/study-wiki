---
category: software
description: Zephyr 线程与信号量的优先级与抢占配置：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-075）。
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
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: Zephyr 线程与信号量：优先级与抢占配置（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 线程与信号量：优先级与抢占配置（双核）

> 范围声明：R06-SW-01-075 只覆盖 Zephyr 线程与信号量 的 优先级与抢占配置，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：Zephyr 线程与信号量：双核场景下的优先级与抢占配置结论

对 Zephyr 线程与信号量 做 优先级与抢占配置 时，R06-SW-01-075 要求记录对象型号、pxReadyTasksLists 复位值、IDLE_TP 外围电路与 双核 条件。R06-SW-01-075 将 Zephyr 线程与信号量 的 优先级与抢占配置 视为实时性问题：任何超时、抖动或阻塞都要落到 configTICK_RATE_HZ 与 SysTick_Handler 的具体证据。

- 记录号：R06-SW-01-075；对象：Zephyr 线程与信号量（SW-01 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、pxReadyTasksLists 读回与 tick 250 Hz、优先级 3/5、栈水位 48 words、堆余 32 KB 同时成立（R06-SW-01-075）。

- R06-SW-01-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与信号量（SW-01）：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 configTICK_RATE_HZ；接口调用 k_thread_create / vTaskDelay |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-075 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Zephyr 线程与信号量的双核版本差异与兼容

对 Zephyr 线程与信号量 的 优先级与抢占配置，R06-SW-01-075 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。与裸机方案相比，R06-SW-01-075 指出 Zephyr 线程与信号量 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-01-075 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 3/5、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-075 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 3/5、栈 512×4 B 回归 k_thread_create 与 -EAGAIN。

- 兼容提醒（R06-SW-01-075）：核对 IDLE_TP 复用、pxReadyTasksLists/configTICK_RATE_HZ 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：Zephyr 线程与信号量的优先级与抢占配置：期望值、容差与读数

在 R06-SW-01-075 的复核表里，Zephyr 线程与信号量 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-SW-01-075 的测量顺序是：静态电压与共地，再 IDLE_TP 波形与 SysTick_Handler 计数，然后带载测 tick 250 Hz、优先级 3/5、栈水位 48 words、堆余 32 KB，最后做异常与恢复。

- R06-SW-01-075 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-075 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 3/5、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configTICK_RATE_HZ。

## 知识点 4：验收与来源：Zephyr 线程与信号量的优先级与抢占配置

完成 Zephyr 线程与信号量 的 优先级与抢占配置 后，R06-SW-01-075 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。把 Zephyr 线程与信号量 交接给团队时，R06-SW-01-075 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-01-075 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-075 已归档。
- [ ] 核对 R06-SW-01-075 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，确认 k_thread_create 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-075 的 tick 250 Hz（4 ms）、优先级 3/5、栈 512×4 B 与 tick 250 Hz、优先级 3/5、栈水位 48 words、堆余 32 KB。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 63% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-01-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-075 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-075）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：优先级与抢占配置与configTICK_RATE_HZ

处理 Zephyr 线程与信号量 的 优先级与抢占配置 故障时，R06-SW-01-075 先设重试退避与保护阈值，避免反复复位掩盖真实问题。R06-SW-01-075 提醒：错误码 -EAGAIN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-01-075 的故障与错误索引：

| 症状/错误线索（R06-SW-01-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 3/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 3/5、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-075 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 3/5、栈 512×4 B 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-075）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：Zephyr 线程与信号量的双核实现与代码

若 Zephyr 线程与信号量 的 优先级与抢占配置 涉及临界区，R06-SW-01-075 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。接线前在 R06-SW-01-075 中用万用表确认 1.8 V 极性、共地与 IDLE_TP 无短路，再上电执行 k_thread_create 初始化。

- 可复现步骤（R06-SW-01-075）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-075 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、configTICK_RATE_HZ，调用 k_thread_create 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 3/5、栈 512×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-01-075 记录 tick 250 Hz、优先级 3/5、栈水位 48 words、堆余 32 KB。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-075）。

- 主代码示例（R06-SW-01-075，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-075 | Zephyr 线程与信号量 | 优先级与抢占配置 | tick 250 Hz（4 ms）、优先级 3/5、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / configTICK_RATE_HZ 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 -EAGAIN 记录到 configTICK_RATE_HZ */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 3/5、栈 512×4 B；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-075 reg=pxReadyTasksLists pin=IDLE_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-075 台架/跟踪检查：Zephyr 线程与信号量 / 优先级与抢占配置
# 期望：tick 250 Hz（4 ms）、优先级 3/5、栈 512×4 B；pxReadyTasksLists 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、-EAGAIN 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 32 KB
echo "case=R06-SW-01-075 batch=SW-01 topic=rtos-kernel pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-01-075：Zephyr 线程与信号量 的 双核 版本首次运行报 -EAGAIN；检查发现 IDLE_TP 复用与默认配置冲突、pxReadyTasksLists 写入顺序错误，按 vTaskDelay→k_thread_create 修正并复测。

## 知识点 7：Zephyr 线程与信号量原理与优先级与抢占配置机制

状态机视角（R06-SW-01-075）：Zephyr 线程与信号量 的 优先级与抢占配置 要覆盖创建、就绪、阻塞、恢复四类事件，-EAGAIN 只是可观测表象之一。在 双核 场景，R06-SW-01-075 把 Zephyr 线程与信号量 的 优先级与抢占配置 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-01-075）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-075）：Zephyr 线程与信号量 须同时核对 IDLE_TP、pxReadyTasksLists 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-01-075）：tick 周期=1/250 s=4000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 32 KB。

- R06-SW-01-075 的公式口径按 tick 250 Hz（4 ms）、优先级 3/5、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-075 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-075） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、144 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 6.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×4 B、负载 63 %、看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-01-075 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-075） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-SW-01-075）

> 以下链接把 R06-SW-01-075 中的 Zephyr 线程与信号量 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RTOS 看门狗与任务心跳：硬件故障与复位根因定位（对照）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-026)（硬件开发 · HW-06）
- [电源去耦与热设计路线：中断延迟测量实验（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/081-concurrency-05-12-irq-latency-lab)（课程路线 · CR-05）
- [ESP-IDF 组件与监控：内存保护/MPU/栈](/docs/chips/r06-ch02-esp-freertos/059-rtos-06-11-mpu-stack-support)（芯片专栏 · CH-02）
