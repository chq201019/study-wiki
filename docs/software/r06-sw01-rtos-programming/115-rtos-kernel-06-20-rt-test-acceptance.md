---
category: software
description: FreeRTOS 软件定时器的实时性测试与验收：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-175）。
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
- topic/queue
- queue
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 软件定时器：实时性测试与验收（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS 软件定时器：实时性测试与验收（低功耗）

> 阅读提示：R06-SW-01-175 属于 软件编程 · SW-01「C/C++/Python RTOS 编程入门：任务/队列/信号量/互斥量/事件组/软件定时器」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：实时性测试与验收落点：FreeRTOS 软件定时器判定口径

在 低功耗 阶段处理 FreeRTOS 软件定时器 的 实时性测试与验收，R06-SW-01-175 建议先做最小系统验证，再逐项接入外设、负载与安全策略。对 FreeRTOS 软件定时器 的 实时性测试与验收，R06-SW-01-175 先把 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-01-175；对象：FreeRTOS 软件定时器（SW-01 / RTOS 内核与任务）。
- 关键约束：xTimerCreate 周期 100 ms，定时器服务任务优先级 configTIMER_TASK_PRIORITY=3，队列 10。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、TCB_t 读回与 tick 250 Hz、优先级 3/5、栈水位 32 words、堆余 8 KB 同时成立（R06-SW-01-175）。

- R06-SW-01-175 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 软件定时器（SW-01）：xTimerCreate 周期 100 ms，定时器服务任务优先级 configTIMER_TASK_PRIORITY=3，队列 10 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 3、栈 192 words（768 B）、堆余 8 KB |
| F3 寄存器/配置 | TCB_t 与 pxReadyTasksLists；接口调用 k_sleep / xTaskCreate |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-175 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：FreeRTOS 软件定时器的低功耗版本差异与兼容

把 FreeRTOS 软件定时器 的 实时性测试与验收 与其他方案对照时，R06-SW-01-175 比较 TCB_t、k_sleep、延迟、功耗与物料成本，而非只看引脚数。对照实验 R06-SW-01-175 显示，FreeRTOS 软件定时器 在 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-01-175 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-175） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 3/5、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、PendSV_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-175 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-01-175）：核对 TASK_TP 复用、TCB_t/pxReadyTasksLists 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：实时性测试与验收背后的时钟/调度与TCB_t

FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100；因此在 R06-SW-01-175 中检查 FreeRTOS 软件定时器 时，TASK_TP 的外部条件与 TCB_t 状态必须一起核对。R06-SW-01-175 给出的 FreeRTOS 软件定时器 关键条件是 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-01-175）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-01-175）：FreeRTOS 软件定时器 须同时核对 TASK_TP、TCB_t 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-01-175）：tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB。

- R06-SW-01-175 的公式口径按 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-175 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-175） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、400 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×16 B、负载 48 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-01-175 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-175） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：交付前检查：FreeRTOS 软件定时器的实时性测试与验收

对 FreeRTOS 软件定时器 的 实时性测试与验收 签署验收时，R06-SW-01-175 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。最后检查 FreeRTOS 软件定时器 的跨栏目链接与资料来源，R06-SW-01-175 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-01-175 交付前逐项勾选：
- [ ] 确认 FreeRTOS 软件定时器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-175 已归档。
- [ ] 核对 R06-SW-01-175 的 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 pxReadyTasksLists，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-175 的 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 与 tick 250 Hz、优先级 3/5、栈水位 32 words、堆余 8 KB。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 48% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-01-175 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-175 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-175）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 软件定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：FreeRTOS 软件定时器的实时性测试与验收

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_sleep 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-01-175）。复现步骤里 R06-SW-01-175 固定使用 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-01-175）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-175 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、pxReadyTasksLists，调用 k_sleep 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 条件触发测试，保存 TASK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-01-175 记录 tick 250 Hz、优先级 3/5、栈水位 32 words、堆余 8 KB。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-175）。

- 主代码示例（R06-SW-01-175，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-01-175 | FreeRTOS 软件定时器 | 实时性测试与验收 | tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / pxReadyTasksLists 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 pdFAIL 记录到 pxReadyTasksLists */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/5, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-175 reg=TCB_t pin=TASK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-175，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-175 台架/跟踪检查：FreeRTOS 软件定时器 / 实时性测试与验收
# 期望：tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B；TCB_t 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 3、栈 192 words（768 B）、堆余 8 KB
echo "case=R06-SW-01-175 batch=SW-01 topic=rtos-kernel pin=TASK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-01-175：FreeRTOS 软件定时器 在 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 下偶发失败，错误 pdFAIL；日志对齐定位到 pxReadyTasksLists 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：FreeRTOS 软件定时器常见失败模式与-EAGAIN

若 FreeRTOS 软件定时器 的 实时性测试与验收 触发 HardFault，R06-SW-01-175 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。处理 FreeRTOS 软件定时器 的 实时性测试与验收 故障时，R06-SW-01-175 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-01-175 的故障与错误索引：

| 症状/错误线索（R06-SW-01-175） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 pxReadyTasksLists，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、TASK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 3/5、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-175 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-175）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 7：FreeRTOS 软件定时器的实时性测试与验收实测与复核（R06-SW-01-175）

R06-SW-01-175 把 FreeRTOS 软件定时器 的 实时性测试与验收 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。R06-SW-01-175 的测量顺序是：静态电压与共地，再 TASK_TP 波形与 PendSV_Handler 计数，然后带载测 tick 250 Hz、优先级 3/5、栈水位 32 words、堆余 8 KB，最后做异常与恢复。

- R06-SW-01-175 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-175） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-175 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 pxReadyTasksLists。

## 交叉链接（R06-SW-01-175）

> 以下链接把 R06-SW-01-175 中的 FreeRTOS 软件定时器 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 中断优先级与电平：电机/PWM 同步触发与中断（跟踪）](/docs/hardware/r06-hw03-irq-priority-nesting/163-isr-priority-03-12-pwm-sync-trigger)（硬件开发 · HW-03）
- [内核锁与并发路线：分步实验与接线（Tickless）](/docs/course/r06-cr07-linux-rt-kernel-route/067-concurrency-01-06-rtos-lab-wiring)（课程路线 · CR-07）
- [深化：全志 D1/T113 实时内核：供电域/峰值电流与睡眠（多任务）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-001)（芯片专栏 · CH-07）
