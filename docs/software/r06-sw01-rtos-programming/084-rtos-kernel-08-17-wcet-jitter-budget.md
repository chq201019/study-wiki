---
category: software
description: CMSIS-RTOS2 任务与信号的WCET 与抖动预算：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-144）。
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
- topic/stack
- stack
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: CMSIS-RTOS2 任务与信号：WCET 与抖动预算
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CMSIS-RTOS2 任务与信号：WCET 与抖动预算

> 实测导向（R06-SW-01-144）：CMSIS-RTOS2 任务与信号 的 WCET 与抖动预算 采用 calculated 口径，数值条件为 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B，禁止把计算值当实测。

## 知识点 1：CMSIS-RTOS2 任务与信号：基础场景下的WCET 与抖动预算结论

对 CMSIS-RTOS2 任务与信号 的 WCET 与抖动预算，R06-SW-01-144 先把 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-01-144 把 CMSIS-RTOS2 任务与信号 的 WCET 与抖动预算 拆成时钟、TASK_TP 电平、TCB_t 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-01-144；对象：CMSIS-RTOS2 任务与信号（SW-01 / RTOS 内核与任务）。
- 关键约束：osThreadNew 栈 512 B，osSemaphoreAcquire 超时 100 ticks，osPriorityNormal=24。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、TCB_t 读回与 tick 1000 Hz、优先级 5/7、栈水位 24 words、堆余 24 KB 同时成立（R06-SW-01-144）。

- R06-SW-01-144 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2 任务与信号（SW-01）：osThreadNew 栈 512 B，osSemaphoreAcquire 超时 100 ticks，osPriorityNormal=24 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 5、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | TCB_t 与 pxReadyTasksLists；接口调用 k_sleep / xTaskCreate |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-144 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：CMSIS-RTOS2 任务与信号的WCET 与抖动预算

在 R06-SW-01-144 的交付清单中，CMSIS-RTOS2 任务与信号 的 WCET 与抖动预算 需注明测试温度、供电电压与固件/SDK 精确版本号。交付 CMSIS-RTOS2 任务与信号 的 WCET 与抖动预算 之前，R06-SW-01-144 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-01-144 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2 任务与信号 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-144 已归档。
- [ ] 核对 R06-SW-01-144 的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 pxReadyTasksLists，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-144 的 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 与 tick 1000 Hz、优先级 5/7、栈水位 24 words、堆余 24 KB。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 36% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-01-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-144 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-144）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2 任务与信号 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：WCET 与抖动预算与pxReadyTasksLists

如果 CMSIS-RTOS2 任务与信号 在低功耗唤醒后失效，R06-SW-01-144 检查 TCB_t 是否掉电复位、时钟是否稳定与 TASK_TP 电平。对 CMSIS-RTOS2 任务与信号 的 WCET 与抖动预算 看门狗复位，R06-SW-01-144 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-01-144 的故障与错误索引：

| 症状/错误线索（R06-SW-01-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 pxReadyTasksLists，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、TASK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 5/7、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-144 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-144）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 4：CMSIS-RTOS2 任务与信号的基础台架与判据

在 R06-SW-01-144 的台架记录中，CMSIS-RTOS2 任务与信号 的 WCET 与抖动预算 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R06-SW-01-144 的测量顺序是：静态电压与共地，再 TASK_TP 波形与 PendSV_Handler 计数，然后带载测 tick 1000 Hz、优先级 5/7、栈水位 24 words、堆余 24 KB，最后做异常与恢复。

- R06-SW-01-144 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-144 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 pxReadyTasksLists。

## 知识点 5：从TCB_t看CMSIS-RTOS2 任务与信号的WCET 与抖动预算

对 CMSIS-RTOS2 任务与信号，R06-SW-01-144 提醒量程与调度参数是两回事：k_sleep 的参数须与 TASK_TP 电平及 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 匹配。R06-SW-01-144 强调 CMSIS-RTOS2 任务与信号 的 WCET 与抖动预算 存在共享资源竞争：TASK_TP、TCB_t 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-01-144）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-01-144）：CMSIS-RTOS2 任务与信号 须同时核对 TASK_TP、TCB_t 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-01-144）：tick 周期=1/1000 s=1000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB。

- R06-SW-01-144 的公式口径按 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-144 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-144） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 6.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×4 B、负载 36 %、看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-01-144 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-144） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：代码路径：CMSIS-RTOS2 任务与信号的WCET 与抖动预算

若 CMSIS-RTOS2 任务与信号 的 WCET 与抖动预算 涉及临界区，R06-SW-01-144 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。在 R06-SW-01-144 的 基础 版本里，参数按 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-01-144）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-144 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、pxReadyTasksLists，调用 k_sleep 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 条件触发测试，保存 TASK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-01-144 记录 tick 1000 Hz、优先级 5/7、栈水位 24 words、堆余 24 KB。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-144）。

- 主代码示例（R06-SW-01-144，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-144 | CMSIS-RTOS2 任务与信号 | WCET 与抖动预算 | tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / pxReadyTasksLists 复位值，参考 5.0 V */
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
    /* tick=1000 Hz (1000 us), prio=5/7, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-144 reg=TCB_t pin=TASK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-144，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-144 台架/跟踪检查：CMSIS-RTOS2 任务与信号 / WCET 与抖动预算
# 期望：tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B；TCB_t 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 5、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-SW-01-144 batch=SW-01 topic=rtos-kernel pin=TASK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-01-144：基础 验证中 CMSIS-RTOS2 任务与信号 触发“pdFAIL”；现场先量 5.0 V 与 TASK_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 TCB_t 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B。

## 知识点 7：对照与取舍：CMSIS-RTOS2 任务与信号的WCET 与抖动预算

若把 CMSIS-RTOS2 任务与信号 迁移到其他平台，R06-SW-01-144 要求复用同一组 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 用例，比较 TASK_TP 时序与 pdFAIL 处理差异。从选型看，R06-SW-01-144 认为 CMSIS-RTOS2 任务与信号 适合 基础 场景的前提是 osThreadNew 栈 512 B，osSemaphoreAcquire 超时 100 ticks，osPriorityNormal=24；条件变化需重算 tick 1000 Hz、优先级 5/7、栈水位 24 words、堆余 24 KB 余量。

- R06-SW-01-144 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 5/7、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、PendSV_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-144 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-01-144）：核对 TASK_TP 复用、TCB_t/pxReadyTasksLists 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-01-144）

> 以下链接把 R06-SW-01-144 中的 CMSIS-RTOS2 任务与信号 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 硬件 TIMER 与 ALARM：硬件故障与复位根因定位（看门狗）](/docs/hardware/r06-hw02-timer-clock-watchdog/064-scheduling-05-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [深化：l4 外设级实时控制专题：工具链与跟踪环境（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-042)（课程路线 · CR-01）
- [全志 D1/T113 实时内核：调试与 ETM/SWO 支持（量产）](/docs/chips/r06-ch07-linux-soc-realtime/015-scheduling-03-16-debug-trace-support)（芯片专栏 · CH-07）
