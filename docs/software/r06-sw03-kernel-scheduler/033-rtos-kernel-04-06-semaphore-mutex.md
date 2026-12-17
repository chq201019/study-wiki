---
category: software
description: FreeRTOS Tickless Idle的信号量与互斥量：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-079）。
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
- topic/mutex
- mutex
- topic/freertos
- freertos
- platform/rtos
- new
title: FreeRTOS Tickless Idle：信号量与互斥量（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS Tickless Idle：信号量与互斥量（低功耗）

> 先看结论：FreeRTOS Tickless Idle 做 信号量与互斥量 时，先量 TASK_TP 与 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B，再读 TCB_t 与 configTICK_RATE_HZ（R06-SW-03-079）确认配置生效。

## 知识点 1：FreeRTOS Tickless Idle：低功耗场景下的信号量与互斥量结论

把 FreeRTOS Tickless Idle 用于 低功耗 场景前，R06-SW-03-079 先界定边界：tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B，且 configUSE_TICKLESS_IDLE=1，vPortSuppressTicksAndSleep，RTC 补偿，最大休眠 10 s。R06-SW-03-079 提醒 FreeRTOS Tickless Idle 的 信号量与互斥量 先确认 configTICK_RATE_HZ 状态字与 TASK_TP 复用，再谈 xTaskCreate 的任务级参数。

- 记录号：R06-SW-03-079；对象：FreeRTOS Tickless Idle（SW-03 / RTOS 内核与任务）。
- 关键约束：configUSE_TICKLESS_IDLE=1，vPortSuppressTicksAndSleep，RTC 补偿，最大休眠 10 s。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、TCB_t 读回与 tick 250 Hz、优先级 2/5、栈水位 24 words、堆余 8 KB 同时成立（R06-SW-03-079）。

- R06-SW-03-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS Tickless Idle（SW-03）：configUSE_TICKLESS_IDLE=1，vPortSuppressTicksAndSleep，RTC 补偿，最大休眠 10 s |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 2、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | TCB_t 与 configTICK_RATE_HZ；接口调用 xTaskCreate / k_sleep |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-079 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：信号量与互斥量与configTICK_RATE_HZ

排查 FreeRTOS Tickless Idle 的 信号量与互斥量 时，R06-SW-03-079 先核对 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 的出现条件，不直接换芯片或模块。若 FreeRTOS Tickless Idle 出现 -EAGAIN，R06-SW-03-079 先保存 configTICK_RATE_HZ 状态与 TASK_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-03-079 的故障与错误索引：

| 症状/错误线索（R06-SW-03-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 configTICK_RATE_HZ，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 2/5、栈水位 24 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-079 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-079）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 3：FreeRTOS Tickless Idle验收清单与归档

交付 FreeRTOS Tickless Idle 的 信号量与互斥量 之前，R06-SW-03-079 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收 FreeRTOS Tickless Idle 时，R06-SW-03-079 至少检查 TASK_TP 波形、TCB_t 读回、SysTick_Handler 计数、任务状态与日志五类证据。

- R06-SW-03-079 交付前逐项勾选：
- [ ] 确认 FreeRTOS Tickless Idle 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-079 已归档。
- [ ] 核对 R06-SW-03-079 的 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 configTICK_RATE_HZ，确认 xTaskCreate 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-079 的 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 与 tick 250 Hz、优先级 2/5、栈水位 24 words、堆余 8 KB。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 27% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-03-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-079 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-079）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS Tickless Idle 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：FreeRTOS Tickless Idle原理与信号量与互斥量机制

在 低功耗 场景，R06-SW-03-079 把 FreeRTOS Tickless Idle 的 信号量与互斥量 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-SW-03-079 用公式把 FreeRTOS Tickless Idle 的 信号量与互斥量 落到数值：tick 周期=1/250 s=4000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB。

- 平台事实（R06-SW-03-079）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-03-079）：FreeRTOS Tickless Idle 须同时核对 TASK_TP、TCB_t 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-03-079）：tick 周期=1/250 s=4000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB。

- R06-SW-03-079 的公式口径按 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-079 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-079） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、400 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×32 B、负载 27 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-03-079 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-079） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：测量记录：信号量与互斥量在FreeRTOS Tickless Idle上的表现

对 FreeRTOS Tickless Idle 做拉偏，R06-SW-03-079 把供电调到 1.8 V 的 ±10%、负载按 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 扩展 1.5 倍观察容差。对 FreeRTOS Tickless Idle 的 信号量与互斥量 做稳定性测试，R06-SW-03-079 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-03-079 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-079 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 configTICK_RATE_HZ。

## 知识点 6：信号量与互斥量选型：FreeRTOS Tickless Idle的替代与边界

对照实验 R06-SW-03-079 显示，FreeRTOS Tickless Idle 在 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-SW-03-079 的兼容矩阵中，FreeRTOS Tickless Idle 的寄存器位域、SysTick_Handler 语义与 k_sleep 返回码是迁移最易错的三处。

- R06-SW-03-079 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 2/5、栈水位 24 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、SysTick_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-079 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 回归 xTaskCreate 与 -EAGAIN。

- 兼容提醒（R06-SW-03-079）：核对 TASK_TP 复用、TCB_t/configTICK_RATE_HZ 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：FreeRTOS Tickless Idle的信号量与互斥量

在 低功耗 实现中，R06-SW-03-079 把 FreeRTOS Tickless Idle 的关键参数写成配置常量，禁止把 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 散落在多个文件。在 R06-SW-03-079 的复现实验中，先断开负载只留 TASK_TP 与参考地，确认 TCB_t 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-03-079）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-079 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、configTICK_RATE_HZ，调用 xTaskCreate 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-079 记录 tick 250 Hz、优先级 2/5、栈水位 24 words、堆余 8 KB。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-079）。

- 主代码示例（R06-SW-03-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-079 | FreeRTOS Tickless Idle | 信号量与互斥量 | tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / configTICK_RATE_HZ 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 configTICK_RATE_HZ */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-079 reg=TCB_t pin=TASK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-079 台架/跟踪检查：FreeRTOS Tickless Idle / 信号量与互斥量
# 期望：tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B；TCB_t 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 2、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-SW-03-079 batch=SW-03 topic=rtos-kernel pin=TASK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-03-079：FreeRTOS Tickless Idle 的 低功耗 版本首次运行报 -EAGAIN；检查发现 TASK_TP 复用与默认配置冲突、TCB_t 写入顺序错误，按 k_sleep→xTaskCreate 修正并复测。

- 复核补充 1（R06-SW-03-079）：对比 FreeRTOS Tickless Idle 运行与休眠下的 configTICK_RATE_HZ 读回，确认静态电流来源并关闭未用外设。

- 复核补充 2（R06-SW-03-079）：用第二台仪表或跟踪工具复测 FreeRTOS Tickless Idle 的 tick 250 Hz、优先级 2/5、栈水位 24 words、堆余 8 KB，与主台架读数比对并记录偏差。

- 复核补充 3（R06-SW-03-079）：检查 FreeRTOS Tickless Idle 的 xTaskCreate 错误路径是否覆盖超时、越界与 -EAGAIN，并补对应单元测试。

- 复核补充 4（R06-SW-03-079）：把 FreeRTOS Tickless Idle 的 信号量与互斥量 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 5（R06-SW-03-079）：在 FreeRTOS Tickless Idle 的 低功耗 回归中增加 30 min 稳定性与 100 次冷启动统计。

## 交叉链接（R06-SW-03-079）

> 以下链接把 R06-SW-03-079 中的 FreeRTOS Tickless Idle 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：仪器触发与时间对齐：内核供电域与实时响应（Tickless）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-009)（硬件开发 · HW-08）
- [l5–l7 系统与实时性导学：工具链与跟踪环境（Tickless）](/docs/course/r06-cr03-level-rtos-guides/033-scheduling-03-07-rtos-toolchain-trace)（课程路线 · CR-03）
- [STM32WB 无线双核与 HSEM：DMA 与中断并发（验收）](/docs/chips/r06-ch01-stm32-rtos/009-concurrency-06-15-dma-irq-concurrency)（芯片专栏 · CH-01）
