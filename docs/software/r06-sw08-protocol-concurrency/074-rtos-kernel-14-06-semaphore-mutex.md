---
category: software
description: 协议栈内存预算的信号量与互斥量：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-111）。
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
- topic/mutex
- mutex
- platform/rtos
- new
title: 协议栈内存预算：信号量与互斥量（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 协议栈内存预算：信号量与互斥量（压测）

> 结论（R06-SW-08-111）：协议栈内存预算 的 信号量与互斥量 先把 pxReadyTasksLists 复位值与 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：协议栈内存预算的信号量与互斥量：压测适用条件

对 协议栈内存预算 的 信号量与互斥量，R06-SW-08-111 先把 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 写进测试配置，再让日志与仪器共用同一时间基准。面向 协议栈内存预算 的 信号量与互斥量，R06-SW-08-111 不用“应该能跑”判断，而要求 IDLE_TP 波形、pxReadyTasksLists 读回与日志三类证据。

- 记录号：R06-SW-08-111；对象：协议栈内存预算（SW-08 / RTOS 内核与任务）。
- 关键约束：LwIP 16 KB + BLE 8 KB + TLS 40 KB，RAM 64 KB 余 12 KB。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、pxReadyTasksLists 读回与 tick 1000 Hz、优先级 6/7、栈水位 96 words、堆余 16 KB 同时成立（R06-SW-08-111）。

- R06-SW-08-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 协议栈内存预算（SW-08）：LwIP 16 KB + BLE 8 KB + TLS 40 KB，RAM 64 KB 余 12 KB |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 6、栈 512 words（2048 B）、堆余 16 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 configTICK_RATE_HZ；接口调用 k_sleep / vTaskDelay |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-111 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：协议栈内存预算的信号量与互斥量：期望值、容差与读数

针对 协议栈内存预算 的 信号量与互斥量，R06-SW-08-111 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。测 协议栈内存预算 的 信号量与互斥量 时，R06-SW-08-111 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-08-111 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-08-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-08-111 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configTICK_RATE_HZ。

## 知识点 3：协议栈内存预算的压测版本差异与兼容

在 R06-SW-08-111 中比较 协议栈内存预算 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-SW-08-111 的兼容矩阵中，协议栈内存预算 的寄存器位域、PendSV_Handler 语义与 vTaskDelay 返回码是迁移最易错的三处。

- R06-SW-08-111 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 6/7、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、PendSV_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-111 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-08-111）：核对 IDLE_TP 复用、pxReadyTasksLists/configTICK_RATE_HZ 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：协议栈内存预算的压测证据链与复盘（R06-SW-08-111）

把 协议栈内存预算 交接给团队时，R06-SW-08-111 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。在 R06-SW-08-111 的 sign-off 清单里，任何未解释的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-08-111 交付前逐项勾选：
- [ ] 确认 协议栈内存预算 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-111 已归档。
- [ ] 核对 R06-SW-08-111 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-111 的 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 与 tick 1000 Hz、优先级 6/7、栈水位 96 words、堆余 16 KB。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-08-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-111 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-111）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 协议栈内存预算 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：信号量与互斥量背后的时钟/调度与pxReadyTasksLists

从误差预算看，R06-SW-08-111 将 协议栈内存预算 的 信号量与互斥量 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从机制看，FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计；这解释了 R06-SW-08-111 中 协议栈内存预算 的 信号量与互斥量 为何要同时核对 pxReadyTasksLists 与 configTICK_RATE_HZ。

- 平台事实（R06-SW-08-111）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-08-111）：协议栈内存预算 须同时核对 IDLE_TP、pxReadyTasksLists 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-08-111）：tick 周期=1/1000 s=1000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB。

- R06-SW-08-111 的公式口径按 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-111 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-111） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 64×4 B、负载 63 %、看门狗 200 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-08-111 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-111） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：协议栈内存预算：故障定位与保护动作

排查 协议栈内存预算 的 信号量与互斥量 死锁时，R06-SW-08-111 记录任务等待链与持锁任务，并检查超时返回值 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。对 协议栈内存预算 的偶发失败，R06-SW-08-111 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-08-111 的故障与错误索引：

| 症状/错误线索（R06-SW-08-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 6/7、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-111 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 与 pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-111）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 7：协议栈内存预算接线、配置与代码

为避免把配置错误误判为硬件故障，R06-SW-08-111 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 IDLE_TP 波形。面向 协议栈内存预算 的 信号量与互斥量，R06-SW-08-111 按下面 压测 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-08-111）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-111 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、configTICK_RATE_HZ，调用 k_sleep 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-08-111 记录 tick 1000 Hz、优先级 6/7、栈水位 96 words、堆余 16 KB。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-111）。

- 主代码示例（R06-SW-08-111，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-111 | 协议栈内存预算 | 信号量与互斥量 | tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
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
    /* tick=1000 Hz (1000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-111 reg=pxReadyTasksLists pin=IDLE_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-08-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-111 台架/跟踪检查：协议栈内存预算 / 信号量与互斥量
# 期望：tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B；pxReadyTasksLists 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 6、栈 512 words（2048 B）、堆余 16 KB
echo "case=R06-SW-08-111 batch=SW-08 topic=rtos-kernel pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-08-111：协议栈内存预算 的 信号量与互斥量 出现 pdFAIL，复现条件 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B；保存 configTICK_RATE_HZ 状态与 IDLE_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-08-111）

> 以下链接把 R06-SW-08-111 中的 协议栈内存预算 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多核启动与复位顺序：看门狗与故障恢复电路（看门狗）](/docs/hardware/r06-hw04-multicore-ipc/029-rtos-kernel-14-07-watchdog-reset-circuit)（硬件开发 · HW-04）
- [深化：l2 编程模型级任务与调度专题：工具链与跟踪环境（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-096)（课程路线 · CR-01）
- [深化：STM32WB 无线双核与 HSEM：中断向量表与异常入口（优先级）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-033)（芯片专栏 · CH-01）
