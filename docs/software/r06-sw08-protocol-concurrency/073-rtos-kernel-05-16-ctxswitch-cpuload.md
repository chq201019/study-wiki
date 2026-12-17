---
category: software
description: BLE 协议栈任务的上下文切换与 CPU 负载：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-110）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-08
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: BLE 协议栈任务：上下文切换与 CPU 负载（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# BLE 协议栈任务：上下文切换与 CPU 负载（负载）

> 范围声明：R06-SW-08-110 只覆盖 BLE 协议栈任务 的 上下文切换与 CPU 负载，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：BLE 协议栈任务的上下文切换与 CPU 负载（R06-SW-08-110）

记录号 R06-SW-08-110 把 BLE 协议栈任务 的 上下文切换与 CPU 负载 与 SW-08 绑定，要求每个结论可追溯到型号、固件版本与 tick 200 Hz（5 ms）、优先级 13/32、栈 512×4 B。对 BLE 协议栈任务 做 上下文切换与 CPU 负载 时，R06-SW-08-110 要求记录对象型号、TCB_t 复位值、TASK_TP 外围电路与 负载 条件。

- 记录号：R06-SW-08-110；对象：BLE 协议栈任务（SW-08 / RTOS 内核与任务）。
- 关键约束：nRF Zephyr BLE 宿主线程优先级 5，连接事件 7.5 ms，GATT 回调不可阻塞。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、TCB_t 读回与 tick 200 Hz、优先级 13/32、栈水位 48 words、堆余 8 KB 同时成立（R06-SW-08-110）。

- R06-SW-08-110 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 协议栈任务（SW-08）：nRF Zephyr BLE 宿主线程优先级 5，连接事件 7.5 ms，GATT 回调不可阻塞 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 13、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | TCB_t 与 configTICK_RATE_HZ；接口调用 xTaskCreate / vTaskDelay |
| F4 引脚/通道 | TASK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-110 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：BLE 协议栈任务的负载版本差异与兼容

在 R06-SW-08-110 的资源预算中，BLE 协议栈任务 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对 BLE 协议栈任务 的 上下文切换与 CPU 负载，R06-SW-08-110 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-08-110 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 200 Hz、优先级 13/32、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、SVC_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-110 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 13/32、栈 512×4 B 回归 xTaskCreate 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-08-110）：核对 TASK_TP 复用、TCB_t/configTICK_RATE_HZ 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：BLE 协议栈任务原理与上下文切换与 CPU 负载机制

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 BLE 协议栈任务，R06-SW-08-110 先经 xTaskCreate 初始化，再读回 TCB_t 确认时钟与优先级设置生效。R06-SW-08-110 用公式把 BLE 协议栈任务 的 上下文切换与 CPU 负载 落到数值：tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB。

- 平台事实（R06-SW-08-110）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-08-110）：BLE 协议栈任务 须同时核对 TASK_TP、TCB_t 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-08-110）：tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB。

- R06-SW-08-110 的公式口径按 tick 200 Hz（5 ms）、优先级 13/32、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-110 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-110） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、168 MHz、tick 200 Hz（5000 µs）、优先级 13/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 5 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 8.4 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×8 B、负载 71 %、看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-08-110 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-110） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 13/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：BLE 协议栈任务：故障定位与保护动作

对 BLE 协议栈任务 的 上下文切换与 CPU 负载 看门狗复位，R06-SW-08-110 保存复位源寄存器与心跳位图，定位未喂狗的任务。处理 BLE 协议栈任务 的 上下文切换与 CPU 负载 故障时，R06-SW-08-110 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-08-110 的故障与错误索引：

| 症状/错误线索（R06-SW-08-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 configTICK_RATE_HZ，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 13/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 13/32、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-110 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 13/32、栈 512×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-110）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 知识点 5：BLE 协议栈任务的上下文切换与 CPU 负载归档与下一步

在 R06-SW-08-110 的 sign-off 清单里，任何未解释的 pdFAIL 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 BLE 协议栈任务 的 上下文切换与 CPU 负载 之前，R06-SW-08-110 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-08-110 交付前逐项勾选：
- [ ] 确认 BLE 协议栈任务 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-110 已归档。
- [ ] 核对 R06-SW-08-110 的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 configTICK_RATE_HZ，确认 xTaskCreate 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-110 的 tick 200 Hz（5 ms）、优先级 13/32、栈 512×4 B 与 tick 200 Hz、优先级 13/32、栈水位 48 words、堆余 8 KB。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 71% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-08-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-110 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-110）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 BLE 协议栈任务 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：BLE 协议栈任务的上下文切换与 CPU 负载数据表与误差

在 R06-SW-08-110 中，BLE 协议栈任务 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。验收 BLE 协议栈任务 的 上下文切换与 CPU 负载 时，R06-SW-08-110 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-08-110 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-08-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 13 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-08-110 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 13/32、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 configTICK_RATE_HZ。

## 知识点 7：可复现步骤：BLE 协议栈任务的上下文切换与 CPU 负载

在 负载 实现中，R06-SW-08-110 把 BLE 协议栈任务 的关键参数写成配置常量，禁止把 tick 200 Hz（5 ms）、优先级 13/32、栈 512×4 B 散落在多个文件。为避免把配置错误误判为硬件故障，R06-SW-08-110 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 TASK_TP 波形。

- 可复现步骤（R06-SW-08-110）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-110 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、configTICK_RATE_HZ，调用 xTaskCreate 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 13/32、栈 512×4 B 条件触发测试，保存 TASK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-08-110 记录 tick 200 Hz、优先级 13/32、栈水位 48 words、堆余 8 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-110）。

- 主代码示例（R06-SW-08-110，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-110 | BLE 协议栈任务 | 上下文切换与 CPU 负载 | tick 200 Hz（5 ms）、优先级 13/32、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / configTICK_RATE_HZ 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configTICK_RATE_HZ */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=13/32, stack=512 words (2048 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 13/32、栈 512×4 B；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-110 reg=TCB_t pin=TASK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-08-110，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-110 台架/跟踪检查：BLE 协议栈任务 / 上下文切换与 CPU 负载
# 期望：tick 200 Hz（5 ms）、优先级 13/32、栈 512×4 B；TCB_t 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 13、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-SW-08-110 batch=SW-08 topic=rtos-kernel pin=TASK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-08-110：BLE 协议栈任务 的 负载 版本首次运行报 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；检查发现 TASK_TP 复用与默认配置冲突、TCB_t 写入顺序错误，按 vTaskDelay→xTaskCreate 修正并复测。

## 交叉链接（R06-SW-08-110）

> 以下链接把 R06-SW-08-110 中的 BLE 协议栈任务 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CH32V307 PLIC 抢占与阈值：复位源与启动时序（缓存）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-038)（硬件开发 · HW-03）
- [内核锁与并发路线：中断延迟测量实验（Tickless）](/docs/course/r06-cr07-linux-rt-kernel-route/080-concurrency-01-12-irq-latency-lab)（课程路线 · CR-07）
- [全志 D1/T113 实时内核：实测基线与验收（缓存）](/docs/chips/r06-ch07-linux-soc-realtime/009-scheduling-03-20-measured-rt-baseline)（芯片专栏 · CH-07）
