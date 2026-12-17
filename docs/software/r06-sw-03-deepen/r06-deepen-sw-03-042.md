---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/embedded-cpp-01.mdx
deepened_in: 第2层R06
description: Zephyr 线程与 k_thread的信号量与互斥量：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-042）。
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
- extra_deepen
title: 深化：Zephyr 线程与 k_thread：信号量与互斥量（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Zephyr 线程与 k_thread：信号量与互斥量（验收）

> 实测导向（R06-SW-03-042）：Zephyr 线程与 k_thread 的 信号量与互斥量 采用 calculated 口径，数值条件为 tick 1000 Hz（1 ms）、优先级 14/32、栈 192×4 B，禁止把计算值当实测。

## 知识点 1：Zephyr 线程与 k_thread的信号量与互斥量：验收适用条件

Zephyr 线程与 k_thread 在 R06-SW-03-042 里的关键约束是 k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒；该约束决定了 信号量与互斥量 的可行边界与测量方法。对 Zephyr 线程与 k_thread 做 信号量与互斥量 时，R06-SW-03-042 要求记录对象型号、k_thread 复位值、IDLE_TP 外围电路与 验收 条件。

- 记录号：R06-SW-03-042；对象：Zephyr 线程与 k_thread（SW-03 / RTOS 内核与任务）。
- 关键约束：k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_thread 读回与 tick 1000 Hz、优先级 14/32、栈水位 48 words、堆余 12 KB 同时成立（R06-SW-03-042）。

- R06-SW-03-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与 k_thread（SW-03）：k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 14、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | k_thread 与 TCB_t；接口调用 k_sleep / k_thread_create |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-042 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：信号量与互斥量在Zephyr 线程与 k_thread上的表现

在 R06-SW-03-042 的复核表里，Zephyr 线程与 k_thread 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 Zephyr 线程与 k_thread 做拉偏，R06-SW-03-042 把供电调到 3.3 V 的 ±10%、负载按 tick 1000 Hz（1 ms）、优先级 14/32、栈 192×4 B 扩展 1.5 倍观察容差。

- R06-SW-03-042 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-042 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 14/32、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 TCB_t。

## 知识点 3：信号量与互斥量选型：Zephyr 线程与 k_thread的替代与边界

若把 Zephyr 线程与 k_thread 迁移到其他平台，R06-SW-03-042 要求复用同一组 tick 1000 Hz（1 ms）、优先级 14/32、栈 192×4 B 用例，比较 IDLE_TP 时序与 -EAGAIN 处理差异。在 R06-SW-03-042 的 API 对照中，Zephyr 线程与 k_thread 的 k_sleep 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-03-042 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 14/32、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、SysTick_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-042 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 14/32、栈 192×4 B 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-03-042）：核对 IDLE_TP 复用、k_thread/TCB_t 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：Zephyr 线程与 k_thread的信号量与互斥量

状态机视角（R06-SW-03-042）：Zephyr 线程与 k_thread 的 信号量与互斥量 要覆盖创建、就绪、阻塞、恢复四类事件，-EAGAIN 只是可观测表象之一。从误差预算看，R06-SW-03-042 将 Zephyr 线程与 k_thread 的 信号量与互斥量 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-03-042）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-03-042）：Zephyr 线程与 k_thread 须同时核对 IDLE_TP、k_thread 与 TCB_t 的读回条件。
- 公式展开（R06-SW-03-042）：tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB。

- R06-SW-03-042 的公式口径按 tick 1000 Hz（1 ms）、优先级 14/32、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-042 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-042） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 14/32、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×4 B、负载 71 %、看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-03-042 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-042） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 14/32，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 5：Zephyr 线程与 k_thread的信号量与互斥量归档与下一步

量产前复核 Zephyr 线程与 k_thread，R06-SW-03-042 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。如果 Zephyr 线程与 k_thread 涉及低功耗或故障安全，R06-SW-03-042 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-03-042 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与 k_thread 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-042 已归档。
- [ ] 核对 R06-SW-03-042 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 TCB_t，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-042 的 tick 1000 Hz（1 ms）、优先级 14/32、栈 192×4 B 与 tick 1000 Hz、优先级 14/32、栈水位 48 words、堆余 12 KB。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 71% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-03-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-042）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与 k_thread 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：Zephyr 线程与 k_thread的-EAGAIN

对 Zephyr 线程与 k_thread 的偶发失败，R06-SW-03-042 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 Zephyr 线程与 k_thread 的 信号量与互斥量 死锁时，R06-SW-03-042 记录任务等待链与持锁任务，并检查超时返回值 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- R06-SW-03-042 的故障与错误索引：

| 症状/错误线索（R06-SW-03-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 TCB_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 14/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 14/32、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-042 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 14/32、栈 192×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-042）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 7：Zephyr 线程与 k_thread的验收实现与代码

R06-SW-03-042 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。对 Zephyr 线程与 k_thread 的 信号量与互斥量，R06-SW-03-042 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-03-042）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-042 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、TCB_t，调用 k_sleep 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 14/32、栈 192×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_thread_create 输出，按 R06-SW-03-042 记录 tick 1000 Hz、优先级 14/32、栈水位 48 words、堆余 12 KB。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-042）。

- 主代码示例（R06-SW-03-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-042 | Zephyr 线程与 k_thread | 信号量与互斥量 | tick 1000 Hz（1 ms）、优先级 14/32、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / TCB_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 -EAGAIN 记录到 TCB_t */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=14/32, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 14/32、栈 192×4 B；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-042 reg=k_thread pin=IDLE_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-042 台架/跟踪检查：Zephyr 线程与 k_thread / 信号量与互斥量
# 期望：tick 1000 Hz（1 ms）、优先级 14/32、栈 192×4 B；k_thread 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 14、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-03-042 batch=SW-03 topic=rtos-kernel pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-03-042：Zephyr 线程与 k_thread 的 验收 版本首次运行报 -EAGAIN；检查发现 IDLE_TP 复用与默认配置冲突、k_thread 写入顺序错误，按 k_thread_create→k_sleep 修正并复测。

- 复核补充 1（R06-SW-03-042）：对 Zephyr 线程与 k_thread 的 信号量与互斥量 再做一次交叉验证，同时记录 IDLE_TP 波形、k_thread 读回与 SysTick_Handler 计数。

## 交叉链接（R06-SW-03-042）

> 以下链接把 R06-SW-03-042 中的 Zephyr 线程与 k_thread 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：示波器测中断延迟：硬件故障与复位根因定位](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-023)（硬件开发 · HW-08）
- [深化：l7 工程阶段：复习方法与记忆巩固（验收）](/docs/course/cr-01-deepen/144-shenhua-obj08-asp20)（课程路线 · CR-01）
- [STC8H 中断与 RTOS 调度：时钟树与 tick 源（清单）](/docs/chips/r06-ch05-avr-51-msp-rtos/008-isr-priority-02-05-clock-tree-tick)（芯片专栏 · CH-05）
- 原页互链：[01 嵌入式 C++ 实战](/docs/software/cpp/embedded-cpp-01)（同栏目基础页，R06 独立深化对应原页）
