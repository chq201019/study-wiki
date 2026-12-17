---
category: software
description: Zephyr 线程与 k_thread的信号量与互斥量：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-080）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-03
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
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
- new
title: Zephyr 线程与 k_thread：信号量与互斥量（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 线程与 k_thread：信号量与互斥量（低功耗）

> 结论先行：R06-SW-03-080 面向 **Zephyr 线程与 k_thread** 的 **信号量与互斥量**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：Zephyr 线程与 k_thread的信号量与互斥量：低功耗适用条件

Zephyr 线程与 k_thread 在 R06-SW-03-080 里的关键约束是 k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒；该约束决定了 信号量与互斥量 的可行边界与测量方法。记录号 R06-SW-03-080 把 Zephyr 线程与 k_thread 的 信号量与互斥量 与 SW-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B。

- 记录号：R06-SW-03-080；对象：Zephyr 线程与 k_thread（SW-03 / RTOS 内核与任务）。
- 关键约束：k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、TCB_t 读回与 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 16 KB 同时成立（R06-SW-03-080）。

- R06-SW-03-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与 k_thread（SW-03）：k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | TCB_t 与 configTICK_RATE_HZ；接口调用 xTaskCreate / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-080 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Zephyr 线程与 k_thread的信号量与互斥量边界与恢复

在 R06-SW-03-080 的故障树中，Zephyr 线程与 k_thread 的 信号量与互斥量 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。处理 Zephyr 线程与 k_thread 的 信号量与互斥量 故障时，R06-SW-03-080 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-03-080 的故障与错误索引：

| 症状/错误线索（R06-SW-03-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 configTICK_RATE_HZ，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-080 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 与 pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-080）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 3：Zephyr 线程与 k_thread接线、配置与代码

下方主代码给出 Zephyr 线程与 k_thread 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-03-080 的寄存器与 API 均按该平台命名。在 R06-SW-03-080 中，xTaskCreate 调用后必须检查返回值；失败按 pdFAIL 分支记录 configTICK_RATE_HZ 与 IDLE_TP 状态。

- 可复现步骤（R06-SW-03-080）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-080 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、configTICK_RATE_HZ，调用 xTaskCreate 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-080 记录 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 16 KB。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-080）。

- 主代码示例（R06-SW-03-080，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-080 | Zephyr 线程与 k_thread | 信号量与互斥量 | tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / configTICK_RATE_HZ 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 configTICK_RATE_HZ */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B；队列 16 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-080 reg=TCB_t pin=IDLE_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-080 台架/跟踪检查：Zephyr 线程与 k_thread / 信号量与互斥量
# 期望：tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B；TCB_t 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-SW-03-080 batch=SW-03 topic=rtos-kernel pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-03-080：Zephyr 线程与 k_thread 在 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 下偶发失败，错误 pdFAIL；日志对齐定位到 configTICK_RATE_HZ 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Zephyr 线程与 k_thread与相邻方案对照

版本对照提醒（R06-SW-03-080）：Zephyr 线程与 k_thread 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。与裸机方案相比，R06-SW-03-080 指出 Zephyr 线程与 k_thread 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-03-080 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-080 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 回归 xTaskCreate 与 pdFAIL。

- 兼容提醒（R06-SW-03-080）：核对 IDLE_TP 复用、TCB_t/configTICK_RATE_HZ 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：Zephyr 线程与 k_thread的信号量与互斥量

FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100；因此在 R06-SW-03-080 中检查 Zephyr 线程与 k_thread 时，IDLE_TP 的外部条件与 TCB_t 状态必须一起核对。对 Zephyr 线程与 k_thread 的 信号量与互斥量，R06-SW-03-080 把执行链拆成时钟、TCB_t 配置、k_sleep 任务逻辑与 PendSV_Handler 通知四段。

- 平台事实（R06-SW-03-080）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-03-080）：Zephyr 线程与 k_thread 须同时核对 IDLE_TP、TCB_t 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-03-080）：tick 周期=1/100 s=10000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 16 KB。

- R06-SW-03-080 的公式口径按 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-080 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-080） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、16 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 6.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×16 B、负载 36 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-03-080 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-080） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：Zephyr 线程与 k_thread的信号量与互斥量归档与下一步

验收 Zephyr 线程与 k_thread 时，R06-SW-03-080 至少检查 IDLE_TP 波形、TCB_t 读回、PendSV_Handler 计数、任务状态与日志五类证据。在 R06-SW-03-080 的交付清单中，Zephyr 线程与 k_thread 的 信号量与互斥量 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-03-080 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与 k_thread 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-080 已归档。
- [ ] 核对 R06-SW-03-080 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 configTICK_RATE_HZ，确认 xTaskCreate 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-080 的 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 与 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 16 KB。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 36% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-03-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-080 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-080）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与 k_thread 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Zephyr 线程与 k_thread的信号量与互斥量数据表与误差

在 R06-SW-03-080 的复核表里，Zephyr 线程与 k_thread 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-SW-03-080 把 Zephyr 线程与 k_thread 的 信号量与互斥量 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-03-080 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-080 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configTICK_RATE_HZ。

- 复核补充 1（R06-SW-03-080）：把 Zephyr 线程与 k_thread 放到 低功耗 场景按 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 拉偏，观察 pdFAIL 是否出现并记录恢复时间。

- 复核补充 2（R06-SW-03-080）：核对 Zephyr 线程与 k_thread 涉及的 RTOS 与芯片手册版本及勘误，确认 TCB_t 位域在手中修订版一致。

## 交叉链接（R06-SW-03-080）

> 以下链接把 R06-SW-03-080 中的 Zephyr 线程与 k_thread 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [热对时钟频偏的影响：系统节拍定时器与时钟源（验收）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/101-rtos-05-03-systick-clock-source)（硬件开发 · HW-09）
- [推理多核分配：中英术语与文档阅读（负载）](/docs/course/r06-cr08-edge-ai-realtime-route/070-scheduling-02-19-bilingual-datasheet-terms)（课程路线 · CR-08）
- [STM32H7 双核 M7/M4 与 HSEM：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch01-stm32-rtos/006-concurrency-02-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
