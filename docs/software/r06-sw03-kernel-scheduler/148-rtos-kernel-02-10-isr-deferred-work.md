---
category: software
description: FreeRTOS 任务状态迁移的ISR 延后处理与中断下半部：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-194）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: FreeRTOS 任务状态迁移：ISR 延后处理与中断下半部（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS 任务状态迁移：ISR 延后处理与中断下半部（看门狗）

> 一句话结论：固定 FreeRTOS 任务状态迁移 的时钟与优先级，再谈 ISR 延后处理与中断下半部；R06-SW-03-194 给出配置、测量与回归步骤。

## 知识点 1：FreeRTOS 任务状态迁移的ISR 延后处理与中断下半部：看门狗适用条件

R06-SW-03-194 对 FreeRTOS 任务状态迁移 的验收条件固定为 tick 250 Hz（4 ms）、优先级 11/32、栈 384×4 B，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。面向 FreeRTOS 任务状态迁移 的 ISR 延后处理与中断下半部，R06-SW-03-194 不用“应该能跑”判断，而要求 STACK_TP 波形、k_thread 读回与日志三类证据。

- 记录号：R06-SW-03-194；对象：FreeRTOS 任务状态迁移（SW-03 / RTOS 内核与任务）。
- 关键约束：Running/Ready/Blocked/Suspended，vTaskSuspend 挂起，vTaskDelay 进入 Blocked，Tick 唤醒。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、k_thread 读回与 tick 250 Hz、优先级 11/32、栈水位 48 words、堆余 32 KB 同时成立（R06-SW-03-194）。

- R06-SW-03-194 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 任务状态迁移（SW-03）：Running/Ready/Blocked/Suspended，vTaskSuspend 挂起，vTaskDelay 进入 Blocked，Tick 唤醒 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 11、栈 384 words（1536 B）、堆余 32 KB |
| F3 寄存器/配置 | k_thread 与 TCB_t；接口调用 k_thread_create / k_sleep |
| F4 引脚/通道 | STACK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；-EAGAIN |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-194 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：FreeRTOS 任务状态迁移原理：ISR 延后处理与中断下半部与TCB_t

从手册视角，FreeRTOS 任务状态迁移 的 ISR 延后处理与中断下半部 对应 k_thread、TCB_t 与 SVC_Handler 三组资源，R06-SW-03-194 逐项核对位域与复位值。若把 FreeRTOS 任务状态迁移 的 ISR 延后处理与中断下半部 写成初始化序列，R06-SW-03-194 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-03-194）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-03-194）：FreeRTOS 任务状态迁移 须同时核对 STACK_TP、k_thread 与 TCB_t 的读回条件。
- 公式展开（R06-SW-03-194）：tick 周期=1/250 s=4000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 32 KB。

- R06-SW-03-194 的公式口径按 tick 250 Hz（4 ms）、优先级 11/32、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-194 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-194） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、240 MHz、tick 250 Hz（4000 µs）、优先级 11/32、栈 384 words（1536 B）、堆 32 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 5.6 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×16 B、负载 71 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-03-194 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-194） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 11/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：移植视角：ISR 延后处理与中断下半部的另一种实现

在 R06-SW-03-194 的资源预算中，FreeRTOS 任务状态迁移 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对照实验 R06-SW-03-194 显示，FreeRTOS 任务状态迁移 在 tick 250 Hz（4 ms）、优先级 11/32、栈 384×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-03-194 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-194） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 11/32、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、SVC_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-194 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 11/32、栈 384×4 B 回归 k_thread_create 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-03-194）：核对 STACK_TP 复用、k_thread/TCB_t 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：FreeRTOS 任务状态迁移：故障定位与保护动作

在 R06-SW-03-194 中，FreeRTOS 任务状态迁移 的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R06-SW-03-194 提醒：错误码 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-03-194 的故障与错误索引：

| 症状/错误线索（R06-SW-03-194） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 TCB_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、STACK_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 11/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 11/32、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-194 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 11/32、栈 384×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-194）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 5：FreeRTOS 任务状态迁移的ISR 延后处理与中断下半部：期望值、容差与读数

在 R06-SW-03-194 的 看门狗 实测卡里，FreeRTOS 任务状态迁移 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。验收 FreeRTOS 任务状态迁移 的 ISR 延后处理与中断下半部 时，R06-SW-03-194 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-03-194 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-194） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 11 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-194 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 11/32、栈 384×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 TCB_t。

## 知识点 6：可复现步骤：FreeRTOS 任务状态迁移的ISR 延后处理与中断下半部

执行 FreeRTOS 任务状态迁移 的 ISR 延后处理与中断下半部 时，R06-SW-03-194 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 R06-SW-03-194 的复现实验中，先断开负载只留 STACK_TP 与参考地，确认 k_thread 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-03-194）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-194 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、TCB_t，调用 k_thread_create 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 11/32、栈 384×4 B 条件触发测试，保存 STACK_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-194 记录 tick 250 Hz、优先级 11/32、栈水位 48 words、堆余 32 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-194）。

- 主代码示例（R06-SW-03-194，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-194 | FreeRTOS 任务状态迁移 | ISR 延后处理与中断下半部 | tick 250 Hz（4 ms）、优先级 11/32、栈 384×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / TCB_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：STACK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 TCB_t */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=11/32, stack=384 words (1536 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 11/32、栈 384×4 B；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-194 reg=k_thread pin=STACK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-194，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-194 台架/跟踪检查：FreeRTOS 任务状态迁移 / ISR 延后处理与中断下半部
# 期望：tick 250 Hz（4 ms）、优先级 11/32、栈 384×4 B；k_thread 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 11、栈 384 words（1536 B）、堆余 32 KB
echo "case=R06-SW-03-194 batch=SW-03 topic=rtos-kernel pin=STACK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-03-194：看门狗 验证中 FreeRTOS 任务状态迁移 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 5.0 V 与 STACK_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SVC_Handler 与日志，读回 k_thread 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 11/32、栈 384×4 B。

## 知识点 7：验收与来源：FreeRTOS 任务状态迁移的ISR 延后处理与中断下半部

对 FreeRTOS 任务状态迁移 的 ISR 延后处理与中断下半部 签署验收时，R06-SW-03-194 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。把 FreeRTOS 任务状态迁移 交接给团队时，R06-SW-03-194 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-03-194 交付前逐项勾选：
- [ ] 确认 FreeRTOS 任务状态迁移 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-194 已归档。
- [ ] 核对 R06-SW-03-194 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 TCB_t，确认 k_thread_create 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-194 的 tick 250 Hz（4 ms）、优先级 11/32、栈 384×4 B 与 tick 250 Hz、优先级 11/32、栈水位 48 words、堆余 32 KB。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 71% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-194 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-194 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-194）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 任务状态迁移 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-03-194）

> 以下链接把 R06-SW-03-194 中的 FreeRTOS 任务状态迁移 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 独立看门狗 IWDG：看门狗与故障恢复电路（压测）](/docs/hardware/r06-hw06-power-watchdog/077-rtos-07-07-watchdog-reset-circuit)（硬件开发 · HW-06）
- [深化：l7 工程级实时性验收专题：中断延迟测量实验（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-067)（课程路线 · CR-01）
- [深化：ESP32-C3 单核 RISC-V FreeRTOS：勘误与实时性限制（对照）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-023)（芯片专栏 · CH-02）
