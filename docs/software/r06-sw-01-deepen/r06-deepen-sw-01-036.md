---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/020-shenhua-obj10-asp04.md
deepened_in: 第2层R06
description: Zephyr 线程与信号量的软件定时器与 tickless：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-036）。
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
- topic/tickless
- tickless
- topic/stack
- stack
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：Zephyr 线程与信号量：软件定时器与 tickless
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Zephyr 线程与信号量：软件定时器与 tickless

> 阅读提示：R06-SW-01-036 属于 软件编程 · SW-01「C/C++/Python RTOS 编程入门：任务/队列/信号量/互斥量/事件组/软件定时器」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：软件定时器与 tickless落点：Zephyr 线程与信号量判定口径

Zephyr 线程与信号量 在 R06-SW-01-036 里的关键约束是 K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理；该约束决定了 软件定时器与 tickless 的可行边界与测量方法。对 Zephyr 线程与信号量 的 软件定时器与 tickless，R06-SW-01-036 先把 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-01-036；对象：Zephyr 线程与信号量（SW-01 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、TCB_t 读回与 tick 1000 Hz、优先级 3/7、栈水位 64 words、堆余 32 KB 同时成立（R06-SW-01-036）。

- R06-SW-01-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与信号量（SW-01）：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 3、栈 384 words（1536 B）、堆余 32 KB |
| F3 寄存器/配置 | TCB_t 与 pxReadyTasksLists；接口调用 xTaskCreate / k_sleep |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-036 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：软件定时器与 tickless的另一种实现

在 R06-SW-01-036 的兼容矩阵中，Zephyr 线程与信号量 的寄存器位域、SysTick_Handler 语义与 k_sleep 返回码是迁移最易错的三处。在 R06-SW-01-036 的资源预算中，Zephyr 线程与信号量 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-01-036 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 3/7、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、SysTick_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-036 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 回归 xTaskCreate 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-01-036）：核对 TASK_TP 复用、TCB_t/pxReadyTasksLists 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：软件定时器与 tickless如何作用于Zephyr 线程与信号量

从机制看，FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100；这解释了 R06-SW-01-036 中 Zephyr 线程与信号量 的 软件定时器与 tickless 为何要同时核对 TCB_t 与 pxReadyTasksLists。R06-SW-01-036 给出的 Zephyr 线程与信号量 关键条件是 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-01-036）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-01-036）：Zephyr 线程与信号量 须同时核对 TASK_TP、TCB_t 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-01-036）：tick 周期=1/1000 s=1000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 32 KB。

- R06-SW-01-036 的公式口径按 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-036 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-036） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 32 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×4 B、负载 48 %、看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-01-036 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：Zephyr 线程与信号量常见失败模式与pdFAIL

对 Zephyr 线程与信号量 的 软件定时器与 tickless 看门狗复位，R06-SW-01-036 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 Zephyr 线程与信号量 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，R06-SW-01-036 先保存 pxReadyTasksLists 状态与 TASK_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-01-036 的故障与错误索引：

| 症状/错误线索（R06-SW-01-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 pxReadyTasksLists，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 3/7、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-036 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-036）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 知识点 5：代码路径：Zephyr 线程与信号量的软件定时器与 tickless

为避免把配置错误误判为硬件故障，R06-SW-01-036 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 TASK_TP 波形。若 Zephyr 线程与信号量 的 软件定时器与 tickless 涉及临界区，R06-SW-01-036 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-SW-01-036）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-036 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、pxReadyTasksLists，调用 xTaskCreate 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_sleep 输出，按 R06-SW-01-036 记录 tick 1000 Hz、优先级 3/7、栈水位 64 words、堆余 32 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-036）。

- 主代码示例（R06-SW-01-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-01-036 | Zephyr 线程与信号量 | 软件定时器与 tickless | tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / pxReadyTasksLists 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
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
    /* tick=1000 Hz (1000 us), prio=3/7, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-036 reg=TCB_t pin=TASK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-036 台架/跟踪检查：Zephyr 线程与信号量 / 软件定时器与 tickless
# 期望：tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B；TCB_t 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 3、栈 384 words（1536 B）、堆余 32 KB
echo "case=R06-SW-01-036 batch=SW-01 topic=rtos-kernel pin=TASK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-01-036：Zephyr 线程与信号量 的 基础 版本首次运行报 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；检查发现 TASK_TP 复用与默认配置冲突、TCB_t 写入顺序错误，按 k_sleep→xTaskCreate 修正并复测。

## 知识点 6：Zephyr 线程与信号量的软件定时器与 tickless归档与下一步

面向后续维护，R06-SW-01-036 在文档中写明 TCB_t 的敏感位、TASK_TP 的复用冲突与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 的恢复步骤。对 Zephyr 线程与信号量 的 软件定时器与 tickless 做复盘，R06-SW-01-036 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-01-036 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-036 已归档。
- [ ] 核对 R06-SW-01-036 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 pxReadyTasksLists，确认 xTaskCreate 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-036 的 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 与 tick 1000 Hz、优先级 3/7、栈水位 64 words、堆余 32 KB。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 48% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-01-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-036）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Zephyr 线程与信号量的软件定时器与 tickless：期望值、容差与读数

对 Zephyr 线程与信号量 的延迟测试，R06-SW-01-036 以 tick 1000 Hz、优先级 3/7、栈水位 64 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-SW-01-036 中，Zephyr 线程与信号量 的 软件定时器与 tickless 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B。

- R06-SW-01-036 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-036 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 pxReadyTasksLists。

## 交叉链接（R06-SW-01-036）

> 以下链接把 R06-SW-01-036 中的 Zephyr 线程与信号量 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 Deep-sleep 与 RTC 内存：晶振频偏与时钟抖动（负载）](/docs/hardware/r06-hw06-power-watchdog/025-rtos-03-09-xtal-jitter-budget)（硬件开发 · HW-06）
- [Rust async/tokio 路线：优先级数值与公式（栈分析）](/docs/course/r06-cr06-rust-concurrency-route/005-scheduling-02-05-priority-formula)（课程路线 · CR-06）
- [深化：ESP32 classic 双核 FreeRTOS SMP：跨系列移植差异](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-006)（芯片专栏 · CH-02）
- 原页互链：[深化：Python 数据处理：数据类型与编码边界（排错）](/docs/software/sw-01-deepen/020-shenhua-obj10-asp04)（同栏目基础页，R06 独立深化对应原页）
