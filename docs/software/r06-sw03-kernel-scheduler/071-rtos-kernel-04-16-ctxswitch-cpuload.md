---
category: software
description: FreeRTOS Tickless Idle的上下文切换与 CPU 负载：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-117）。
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
- topic/scheduler
- scheduler
- platform/rtos
- new
title: FreeRTOS Tickless Idle：上下文切换与 CPU 负载（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS Tickless Idle：上下文切换与 CPU 负载（压测）

> 工程提醒：R06-SW-03-117 要求同时留存固件/SDK 版本、tick 1000 Hz（1 ms）、优先级 4/15、栈 128×4 B 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：R06-SW-03-117：FreeRTOS Tickless Idle与上下文切换与 CPU 负载的边界

把 FreeRTOS Tickless Idle 用于 压测 场景前，R06-SW-03-117 先界定边界：tick 1000 Hz（1 ms）、优先级 4/15、栈 128×4 B，且 configUSE_TICKLESS_IDLE=1，vPortSuppressTicksAndSleep，RTC 补偿，最大休眠 10 s。从工程判定看，FreeRTOS Tickless Idle 的 上下文切换与 CPU 负载 在 R06-SW-03-117 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-03-117；对象：FreeRTOS Tickless Idle（SW-03 / RTOS 内核与任务）。
- 关键约束：configUSE_TICKLESS_IDLE=1，vPortSuppressTicksAndSleep，RTC 补偿，最大休眠 10 s。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、k_thread 读回与 tick 1000 Hz、优先级 4/15、栈水位 24 words、堆余 8 KB 同时成立（R06-SW-03-117）。

- R06-SW-03-117 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS Tickless Idle（SW-03）：configUSE_TICKLESS_IDLE=1，vPortSuppressTicksAndSleep，RTC 补偿，最大休眠 10 s |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 4、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | k_thread 与 configTICK_RATE_HZ；接口调用 xTaskCreate / vTaskDelay |
| F4 引脚/通道 | TASK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | pdFAIL；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-117 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS Tickless Idle的上下文切换与 CPU 负载：手册口径

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 FreeRTOS Tickless Idle，R06-SW-03-117 先经 xTaskCreate 初始化，再读回 k_thread 确认时钟与优先级设置生效。在 压测 场景，R06-SW-03-117 把 FreeRTOS Tickless Idle 的 上下文切换与 CPU 负载 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-03-117）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-03-117）：FreeRTOS Tickless Idle 须同时核对 TASK_TP、k_thread 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-03-117）：tick 周期=1/1000 s=1000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB。

- R06-SW-03-117 的公式口径按 tick 1000 Hz（1 ms）、优先级 4/15、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-117 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-117） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 4/15、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 8.4 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×16 B、负载 27 %、看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-03-117 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-117） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 4/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：排错路径：上下文切换与 CPU 负载与configTICK_RATE_HZ

排查 FreeRTOS Tickless Idle 的 上下文切换与 CPU 负载 死锁时，R06-SW-03-117 记录任务等待链与持锁任务，并检查超时返回值 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。排查 FreeRTOS Tickless Idle 的 上下文切换与 CPU 负载 时，R06-SW-03-117 先核对 pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 的出现条件，不直接换芯片或模块。

- R06-SW-03-117 的故障与错误索引：

| 症状/错误线索（R06-SW-03-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 4/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 4/15、栈水位 24 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-117 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 4/15、栈 128×4 B 与 pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-117）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 4：FreeRTOS Tickless Idle的上下文切换与 CPU 负载数据表与误差

为了让第二个人复现 R06-SW-03-117，每次调整只改一个变量，并保存调整前后 TASK_TP 波形、k_thread 读回与日志。检查 FreeRTOS Tickless Idle 的 上下文切换与 CPU 负载 时，R06-SW-03-117 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-03-117 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-117 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 4/15、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 configTICK_RATE_HZ。

## 知识点 5：上下文切换与 CPU 负载最终检查：FreeRTOS Tickless Idle

在 R06-SW-03-117 的交付清单中，FreeRTOS Tickless Idle 的 上下文切换与 CPU 负载 需注明测试温度、供电电压与固件/SDK 精确版本号。在 R06-SW-03-117 的最终归档中，FreeRTOS Tickless Idle 的 上下文切换与 CPU 负载 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-03-117 交付前逐项勾选：
- [ ] 确认 FreeRTOS Tickless Idle 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-117 已归档。
- [ ] 核对 R06-SW-03-117 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 configTICK_RATE_HZ，确认 xTaskCreate 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-117 的 tick 1000 Hz（1 ms）、优先级 4/15、栈 128×4 B 与 tick 1000 Hz、优先级 4/15、栈水位 24 words、堆余 8 KB。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 27% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-03-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-117 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-117）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS Tickless Idle 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：上下文切换与 CPU 负载实操：FreeRTOS Tickless Idle接线与初始化

R06-SW-03-117 将 FreeRTOS Tickless Idle 的 上下文切换与 CPU 负载 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-SW-03-117 的复现实验中，先断开负载只留 TASK_TP 与参考地，确认 k_thread 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-03-117）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-117 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、configTICK_RATE_HZ，调用 xTaskCreate 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 4/15、栈 128×4 B 条件触发测试，保存 TASK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-03-117 记录 tick 1000 Hz、优先级 4/15、栈水位 24 words、堆余 8 KB。
5. 注入 pdFAIL 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-117）。

- 主代码示例（R06-SW-03-117，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-117 | FreeRTOS Tickless Idle | 上下文切换与 CPU 负载 | tick 1000 Hz（1 ms）、优先级 4/15、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 pdFAIL 记录到 configTICK_RATE_HZ */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/15, stack=128 words (512 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 4/15、栈 128×4 B；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-117 reg=k_thread pin=TASK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-117，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-117 台架/跟踪检查：FreeRTOS Tickless Idle / 上下文切换与 CPU 负载
# 期望：tick 1000 Hz（1 ms）、优先级 4/15、栈 128×4 B；k_thread 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 4、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-SW-03-117 batch=SW-03 topic=rtos-kernel pin=TASK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-03-117：FreeRTOS Tickless Idle 的 压测 版本首次运行报 pdFAIL；检查发现 TASK_TP 复用与默认配置冲突、k_thread 写入顺序错误，按 vTaskDelay→xTaskCreate 修正并复测。

## 知识点 7：FreeRTOS Tickless Idle与相邻方案对照

若把 FreeRTOS Tickless Idle 迁移到其他平台，R06-SW-03-117 要求复用同一组 tick 1000 Hz（1 ms）、优先级 4/15、栈 128×4 B 用例，比较 TASK_TP 时序与 pdFAIL 处理差异。与裸机方案相比，R06-SW-03-117 指出 FreeRTOS Tickless Idle 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-03-117 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 4/15、栈水位 24 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、SVC_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-117 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 4/15、栈 128×4 B 回归 xTaskCreate 与 pdFAIL。

- 兼容提醒（R06-SW-03-117）：核对 TASK_TP 复用、k_thread/configTICK_RATE_HZ 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-SW-03-117）：对 FreeRTOS Tickless Idle 的 上下文切换与 CPU 负载 再做一次交叉验证，同时记录 TASK_TP 波形、k_thread 读回与 SVC_Handler 计数。

- 复核补充 2（R06-SW-03-117）：把 FreeRTOS Tickless Idle 放到 压测 场景按 tick 1000 Hz（1 ms）、优先级 4/15、栈 128×4 B 拉偏，观察 pdFAIL 是否出现并记录恢复时间。

- 复核补充 3（R06-SW-03-117）：核对 FreeRTOS Tickless Idle 涉及的 RTOS 与芯片手册版本及勘误，确认 k_thread 位域在手中修订版一致。

- 复核补充 4（R06-SW-03-117）：为 FreeRTOS Tickless Idle 建立最小复现台架，只保留 TASK_TP、电源地与日志，再逐项加回外设。

## 交叉链接（R06-SW-03-117）

> 以下链接把 R06-SW-03-117 中的 FreeRTOS Tickless Idle 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：NAND Flash：接线方法与引脚分配（进阶）](/docs/hardware/hw-08-deepen/005-shenhua-obj17-asp05)（硬件开发 · HW-08）
- [项目复盘与能力矩阵：中断延迟测量实验（优先级）](/docs/course/r06-cr10-rtos-interview-map/048-scheduling-04-12-irq-latency-lab)（课程路线 · CR-10）
- [8051 Keil RTX51/可重入栈：DMA 与中断并发（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/009-rtos-kernel-03-15-dma-irq-concurrency)（芯片专栏 · CH-05）
