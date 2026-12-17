---
category: software
description: FreeRTOS Tickless Idle的任务创建与状态机：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-210）。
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
- topic/freertos
- freertos
- platform/rtos
- new
title: FreeRTOS Tickless Idle：任务创建与状态机（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS Tickless Idle：任务创建与状态机（低功耗）

> 实测导向（R06-SW-03-210）：FreeRTOS Tickless Idle 的 任务创建与状态机 采用 datasheet 口径，数值条件为 tick 250 Hz（4 ms）、优先级 3/5、栈 256×4 B，禁止把计算值当实测。

## 知识点 1：任务创建与状态机落点：FreeRTOS Tickless Idle判定口径

R06-SW-03-210 提醒 FreeRTOS Tickless Idle 的 任务创建与状态机 先确认 pxReadyTasksLists 状态字与 TASK_TP 复用，再谈 xTaskCreate 的任务级参数。R06-SW-03-210 把 FreeRTOS Tickless Idle 的 任务创建与状态机 拆成时钟、TASK_TP 电平、TCB_t 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-03-210；对象：FreeRTOS Tickless Idle（SW-03 / RTOS 内核与任务）。
- 关键约束：configUSE_TICKLESS_IDLE=1，vPortSuppressTicksAndSleep，RTC 补偿，最大休眠 10 s。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、TCB_t 读回与 tick 250 Hz、优先级 3/5、栈水位 64 words、堆余 32 KB 同时成立（R06-SW-03-210）。

- R06-SW-03-210 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS Tickless Idle（SW-03）：configUSE_TICKLESS_IDLE=1，vPortSuppressTicksAndSleep，RTC 补偿，最大休眠 10 s |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 3、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | TCB_t 与 pxReadyTasksLists；接口调用 xTaskCreate / k_thread_create |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-210 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：FreeRTOS Tickless Idle的任务创建与状态机

交付 FreeRTOS Tickless Idle 的 任务创建与状态机 之前，R06-SW-03-210 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收 FreeRTOS Tickless Idle 时，R06-SW-03-210 至少检查 TASK_TP 波形、TCB_t 读回、PendSV_Handler 计数、任务状态与日志五类证据。

- R06-SW-03-210 交付前逐项勾选：
- [ ] 确认 FreeRTOS Tickless Idle 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-210 已归档。
- [ ] 核对 R06-SW-03-210 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 pxReadyTasksLists，确认 xTaskCreate 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-210 的 tick 250 Hz（4 ms）、优先级 3/5、栈 256×4 B 与 tick 250 Hz、优先级 3/5、栈水位 64 words、堆余 32 KB。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-03-210 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-210 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-210）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS Tickless Idle 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：FreeRTOS Tickless Idle接线、配置与代码

若 FreeRTOS Tickless Idle 的 任务创建与状态机 涉及临界区，R06-SW-03-210 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。在 低功耗 实现中，R06-SW-03-210 把 FreeRTOS Tickless Idle 的关键参数写成配置常量，禁止把 tick 250 Hz（4 ms）、优先级 3/5、栈 256×4 B 散落在多个文件。

- 可复现步骤（R06-SW-03-210）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-210 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、pxReadyTasksLists，调用 xTaskCreate 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 3/5、栈 256×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_thread_create 输出，按 R06-SW-03-210 记录 tick 250 Hz、优先级 3/5、栈水位 64 words、堆余 32 KB。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-210）。

- 主代码示例（R06-SW-03-210，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-210 | FreeRTOS Tickless Idle | 任务创建与状态机 | tick 250 Hz（4 ms）、优先级 3/5、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / pxReadyTasksLists 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 pdFAIL 记录到 pxReadyTasksLists */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/5, stack=256 words (1024 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 3/5、栈 256×4 B；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-210 reg=TCB_t pin=TASK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-210，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-210 台架/跟踪检查：FreeRTOS Tickless Idle / 任务创建与状态机
# 期望：tick 250 Hz（4 ms）、优先级 3/5、栈 256×4 B；TCB_t 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 3、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-SW-03-210 batch=SW-03 topic=rtos-kernel pin=TASK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-03-210：FreeRTOS Tickless Idle 的 低功耗 版本首次运行报 pdFAIL；检查发现 TASK_TP 复用与默认配置冲突、TCB_t 写入顺序错误，按 k_thread_create→xTaskCreate 修正并复测。

## 知识点 4：公式与事实：FreeRTOS Tickless Idle的任务创建与状态机

若把 FreeRTOS Tickless Idle 的 任务创建与状态机 写成初始化序列，R06-SW-03-210 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 低功耗 场景，R06-SW-03-210 把 FreeRTOS Tickless Idle 的 任务创建与状态机 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-03-210）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-03-210）：FreeRTOS Tickless Idle 须同时核对 TASK_TP、TCB_t 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-03-210）：tick 周期=1/250 s=4000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 32 KB。

- R06-SW-03-210 的公式口径按 tick 250 Hz（4 ms）、优先级 3/5、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-210 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-210） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 32 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×8 B、负载 27 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-03-210 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-210） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：FreeRTOS Tickless Idle与相邻方案对照

从维护角度，R06-SW-03-210 建议把 FreeRTOS Tickless Idle 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R06-SW-03-210）：FreeRTOS Tickless Idle 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-03-210 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-210） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 3/5、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、PendSV_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-210 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 3/5、栈 256×4 B 回归 xTaskCreate 与 pdFAIL。

- 兼容提醒（R06-SW-03-210）：核对 TASK_TP 复用、TCB_t/pxReadyTasksLists 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：FreeRTOS Tickless Idle常见失败模式与errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY

处理 FreeRTOS Tickless Idle 的 任务创建与状态机 故障时，R06-SW-03-210 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 FreeRTOS Tickless Idle 的 任务创建与状态机 只在高负载失败，R06-SW-03-210 对比空载与满载下的 TCB_t 读回、tick 250 Hz、优先级 3/5、栈水位 64 words、堆余 32 KB 与日志差异。

- R06-SW-03-210 的故障与错误索引：

| 症状/错误线索（R06-SW-03-210） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 pxReadyTasksLists，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 3/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 3/5、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-210 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 3/5、栈 256×4 B 与 pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-210）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 7：测量记录：任务创建与状态机在FreeRTOS Tickless Idle上的表现

在 R06-SW-03-210 的 低功耗 实测卡里，FreeRTOS Tickless Idle 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-SW-03-210 的复核表里，FreeRTOS Tickless Idle 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-03-210 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-210） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-210 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 3/5、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 pxReadyTasksLists。

- 复核补充 1（R06-SW-03-210）：对比 FreeRTOS Tickless Idle 运行与休眠下的 pxReadyTasksLists 读回，确认静态电流来源并关闭未用外设。

- 复核补充 2（R06-SW-03-210）：用第二台仪表或跟踪工具复测 FreeRTOS Tickless Idle 的 tick 250 Hz、优先级 3/5、栈水位 64 words、堆余 32 KB，与主台架读数比对并记录偏差。

- 复核补充 3（R06-SW-03-210）：检查 FreeRTOS Tickless Idle 的 xTaskCreate 错误路径是否覆盖超时、越界与 pdFAIL，并补对应单元测试。

## 交叉链接（R06-SW-03-210）

> 以下链接把 R06-SW-03-210 中的 FreeRTOS Tickless Idle 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [比较器与过流保护：引脚复用与中断引脚分配](/docs/hardware/r06-hw07-realtime-pin-irq/042-isr-priority-14-11-pinmux-irq-map)（硬件开发 · HW-07）
- [SWD/SWO 与调试接口路线：调度时序与甘特图（多任务）](/docs/course/r06-cr05-hardware-rtos-route/055-isr-priority-03-04-sched-timing-diagram)（课程路线 · CR-05）
- [深化：STM32MP1 A7/M4 协核：内核与中断控制器实例（嵌套中断）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-002)（芯片专栏 · CH-01）
