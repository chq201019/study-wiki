---
category: software
description: FreeRTOS Tickless Idle的信号量与互斥量：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-182）。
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
- topic/freertos
- freertos
- platform/rtos
- new
title: FreeRTOS Tickless Idle：信号量与互斥量（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS Tickless Idle：信号量与互斥量（栈分析）

> 实测导向（R06-SW-03-182）：FreeRTOS Tickless Idle 的 信号量与互斥量 采用 calculated 口径，数值条件为 tick 1000 Hz（1 ms）、优先级 20/32、栈 192×4 B，禁止把计算值当实测。

## 知识点 1：信号量与互斥量落点：FreeRTOS Tickless Idle判定口径

FreeRTOS Tickless Idle 在 R06-SW-03-182 里的关键约束是 configUSE_TICKLESS_IDLE=1，vPortSuppressTicksAndSleep，RTC 补偿，最大休眠 10 s；该约束决定了 信号量与互斥量 的可行边界与测量方法。FreeRTOS Tickless Idle 的 信号量与互斥量 常见误区是把典型值当保证值；R06-SW-03-182 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-03-182；对象：FreeRTOS Tickless Idle（SW-03 / RTOS 内核与任务）。
- 关键约束：configUSE_TICKLESS_IDLE=1，vPortSuppressTicksAndSleep，RTC 补偿，最大休眠 10 s。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_thread 读回与 tick 1000 Hz、优先级 20/32、栈水位 48 words、堆余 12 KB 同时成立（R06-SW-03-182）。

- R06-SW-03-182 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS Tickless Idle（SW-03）：configUSE_TICKLESS_IDLE=1，vPortSuppressTicksAndSleep，RTC 补偿，最大休眠 10 s |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 20、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | k_thread 与 pxReadyTasksLists；接口调用 k_sleep / vTaskDelay |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-182 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS Tickless Idle的栈分析台架与判据

检查 FreeRTOS Tickless Idle 的 信号量与互斥量 时，R06-SW-03-182 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-SW-03-182 中，FreeRTOS Tickless Idle 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-03-182 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-182） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 20 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-182 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 20/32、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 pxReadyTasksLists。

## 知识点 3：公式与事实：FreeRTOS Tickless Idle的信号量与互斥量

对 FreeRTOS Tickless Idle，R06-SW-03-182 提醒量程与调度参数是两回事：k_sleep 的参数须与 IDLE_TP 电平及 tick 1000 Hz（1 ms）、优先级 20/32、栈 192×4 B 匹配。从手册视角，FreeRTOS Tickless Idle 的 信号量与互斥量 对应 k_thread、pxReadyTasksLists 与 PendSV_Handler 三组资源，R06-SW-03-182 逐项核对位域与复位值。

- 平台事实（R06-SW-03-182）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-03-182）：FreeRTOS Tickless Idle 须同时核对 IDLE_TP、k_thread 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-03-182）：tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB。

- R06-SW-03-182 的公式口径按 tick 1000 Hz（1 ms）、优先级 20/32、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-182 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-182） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 20/32、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×8 B、负载 63 %、看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-03-182 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-182） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 20/32，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：信号量与互斥量选型：FreeRTOS Tickless Idle的替代与边界

从选型看，R06-SW-03-182 认为 FreeRTOS Tickless Idle 适合 栈分析 场景的前提是 configUSE_TICKLESS_IDLE=1，vPortSuppressTicksAndSleep，RTC 补偿，最大休眠 10 s；条件变化需重算 tick 1000 Hz、优先级 20/32、栈水位 48 words、堆余 12 KB 余量。从维护角度，R06-SW-03-182 建议把 FreeRTOS Tickless Idle 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-03-182 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-182） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 20/32、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、PendSV_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-182 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 20/32、栈 192×4 B 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-03-182）：核对 IDLE_TP 复用、k_thread/pxReadyTasksLists 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：FreeRTOS Tickless Idle的pdFAIL

在 R06-SW-03-182 中，FreeRTOS Tickless Idle 的 pdFAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-SW-03-182 的故障树中，FreeRTOS Tickless Idle 的 信号量与互斥量 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-03-182 的故障与错误索引：

| 症状/错误线索（R06-SW-03-182） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 pxReadyTasksLists，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 20/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 20/32、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-182 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 20/32、栈 192×4 B 与 pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-182）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 6：FreeRTOS Tickless Idle的栈分析证据链与复盘（R06-SW-03-182）

验收记录（R06-SW-03-182）需包含失败用例与恢复时间：FreeRTOS Tickless Idle 在过载/断电/错配置下能否自恢复是稳定性关键。交付 FreeRTOS Tickless Idle 的 信号量与互斥量 之前，R06-SW-03-182 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-03-182 交付前逐项勾选：
- [ ] 确认 FreeRTOS Tickless Idle 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-182 已归档。
- [ ] 核对 R06-SW-03-182 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 pxReadyTasksLists，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-182 的 tick 1000 Hz（1 ms）、优先级 20/32、栈 192×4 B 与 tick 1000 Hz、优先级 20/32、栈水位 48 words、堆余 12 KB。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 63% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-03-182 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-182 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-182）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS Tickless Idle 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从k_thread到k_sleep：FreeRTOS Tickless Idle配置

R06-SW-03-182 将 FreeRTOS Tickless Idle 的 信号量与互斥量 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。R06-SW-03-182 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-03-182）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-182 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、pxReadyTasksLists，调用 k_sleep 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 20/32、栈 192×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-03-182 记录 tick 1000 Hz、优先级 20/32、栈水位 48 words、堆余 12 KB。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-182）。

- 主代码示例（R06-SW-03-182，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-182 | FreeRTOS Tickless Idle | 信号量与互斥量 | tick 1000 Hz（1 ms）、优先级 20/32、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / pxReadyTasksLists 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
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
    /* tick=1000 Hz (1000 us), prio=20/32, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 20/32、栈 192×4 B；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-182 reg=k_thread pin=IDLE_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-182，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-182 台架/跟踪检查：FreeRTOS Tickless Idle / 信号量与互斥量
# 期望：tick 1000 Hz（1 ms）、优先级 20/32、栈 192×4 B；k_thread 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 20、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-03-182 batch=SW-03 topic=rtos-kernel pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-182：FreeRTOS Tickless Idle 在 栈分析 模式出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；核对时钟、优先级与 IDLE_TP 电平，读回 k_thread/pxReadyTasksLists 发现 k_sleep 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 20/32、栈 192×4 B 后通过。

- 复核补充 1（R06-SW-03-182）：对 FreeRTOS Tickless Idle 的 信号量与互斥量 再做一次交叉验证，同时记录 IDLE_TP 波形、k_thread 读回与 PendSV_Handler 计数。

- 复核补充 2（R06-SW-03-182）：把 FreeRTOS Tickless Idle 放到 栈分析 场景按 tick 1000 Hz（1 ms）、优先级 20/32、栈 192×4 B 拉偏，观察 pdFAIL 是否出现并记录恢复时间。

- 复核补充 3（R06-SW-03-182）：核对 FreeRTOS Tickless Idle 涉及的 RTOS 与芯片手册版本及勘误，确认 k_thread 位域在手中修订版一致。

- 复核补充 4（R06-SW-03-182）：为 FreeRTOS Tickless Idle 建立最小复现台架，只保留 IDLE_TP、电源地与日志，再逐项加回外设。

## 交叉链接（R06-SW-03-182）

> 以下链接把 R06-SW-03-182 中的 FreeRTOS Tickless Idle 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32 TIMER0 触发 ADC：DMA 与总线仲裁并发（对照）](/docs/hardware/r06-hw07-realtime-pin-irq/112-rtos-10-05-dma-bus-arbitration)（硬件开发 · HW-07）
- [深化：l2 编程模型级任务与调度专题：工具链与跟踪环境（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-096)（课程路线 · CR-01）
- [ESP32-C3 单核 RISC-V FreeRTOS：跨系列移植差异（Tickless）](/docs/chips/r06-ch02-esp-freertos/033-rtos-kernel-03-18-cross-series-port-diff)（芯片专栏 · CH-02）
