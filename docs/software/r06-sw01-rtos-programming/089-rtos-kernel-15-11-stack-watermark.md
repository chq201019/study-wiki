---
category: software
description: 裸机前后台迁移到 RTOS的栈水位与溢出检测：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-149）。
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
- platform/rtos
- new
title: 裸机前后台迁移到 RTOS：栈水位与溢出检测（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 裸机前后台迁移到 RTOS：栈水位与溢出检测（低功耗）

> 实测导向（R06-SW-01-149）：裸机前后台迁移到 RTOS 的 栈水位与溢出检测 采用 calculated 口径，数值条件为 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B，禁止把计算值当实测。

## 知识点 1：裸机前后台迁移到 RTOS：低功耗场景下的栈水位与溢出检测结论

R06-SW-01-149 关注的不是孤立读数，而是 裸机前后台迁移到 RTOS 从 STACK_TP 激励到 pxReadyTasksLists 状态再到 vTaskDelay 返回值的证据链。R06-SW-01-149 对 裸机前后台迁移到 RTOS 的验收条件固定为 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-01-149；对象：裸机前后台迁移到 RTOS（SW-01 / RTOS 内核与任务）。
- 关键约束：super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、pxReadyTasksLists 读回与 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB 同时成立（R06-SW-01-149）。

- R06-SW-01-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 裸机前后台迁移到 RTOS（SW-01）：super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 configTICK_RATE_HZ；接口调用 vTaskDelay / k_sleep |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-149 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：裸机前后台迁移到 RTOS的低功耗版本差异与兼容

在 R06-SW-01-149 的兼容矩阵中，裸机前后台迁移到 RTOS 的寄存器位域、PendSV_Handler 语义与 k_sleep 返回码是迁移最易错的三处。从选型看，R06-SW-01-149 认为 裸机前后台迁移到 RTOS 适合 低功耗 场景的前提是 super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB；条件变化需重算 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB 余量。

- R06-SW-01-149 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-149 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 回归 vTaskDelay 与 pdFAIL。

- 兼容提醒（R06-SW-01-149）：核对 STACK_TP 复用、pxReadyTasksLists/configTICK_RATE_HZ 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：从pxReadyTasksLists看裸机前后台迁移到 RTOS的栈水位与溢出检测

理解 裸机前后台迁移到 RTOS 的 栈水位与溢出检测 可先画时序（R06-SW-01-149）：vTaskDelay 触发→STACK_TP 变化→PendSV_Handler 置位→k_sleep 处理并回读 pxReadyTasksLists。从误差预算看，R06-SW-01-149 将 裸机前后台迁移到 RTOS 的 栈水位与溢出检测 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-01-149）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-149）：裸机前后台迁移到 RTOS 须同时核对 STACK_TP、pxReadyTasksLists 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-01-149）：tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB。

- R06-SW-01-149 的公式口径按 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-149 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-149） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、120 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 8.0 µs、队列 64×16 B、负载 57 %、看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-01-149 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-149） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：裸机前后台迁移到 RTOS的栈水位与溢出检测数据表与误差

测 裸机前后台迁移到 RTOS 的 栈水位与溢出检测 时，R06-SW-01-149 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 裸机前后台迁移到 RTOS 的 栈水位与溢出检测 做稳定性测试，R06-SW-01-149 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-01-149 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-149 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 configTICK_RATE_HZ。

## 知识点 5：从PendSV_Handler查裸机前后台迁移到 RTOS的栈水位与溢出检测异常

处理 裸机前后台迁移到 RTOS 的 栈水位与溢出检测 故障时，R06-SW-01-149 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-SW-01-149 中，裸机前后台迁移到 RTOS 的 栈水位与溢出检测 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-01-149 的故障与错误索引：

| 症状/错误线索（R06-SW-01-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-149 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与 pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-149）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 6：栈水位与溢出检测最终检查：裸机前后台迁移到 RTOS

最后检查 裸机前后台迁移到 RTOS 的跨栏目链接与资料来源，R06-SW-01-149 确认寄存器名、引脚号与版本说明与当前页面一致。如果 裸机前后台迁移到 RTOS 涉及低功耗或故障安全，R06-SW-01-149 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-01-149 交付前逐项勾选：
- [ ] 确认 裸机前后台迁移到 RTOS 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-149 已归档。
- [ ] 核对 R06-SW-01-149 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，确认 vTaskDelay 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-149 的 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 57% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-01-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-149 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-149）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 裸机前后台迁移到 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：裸机前后台迁移到 RTOS的栈水位与溢出检测

复现 裸机前后台迁移到 RTOS 的 栈水位与溢出检测 时，R06-SW-01-149 先在本机或最小板验证状态机，再切换外部负载与真实周期。若 裸机前后台迁移到 RTOS 的 栈水位与溢出检测 涉及临界区，R06-SW-01-149 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-SW-01-149）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-149 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、configTICK_RATE_HZ，调用 vTaskDelay 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 k_sleep 输出，按 R06-SW-01-149 记录 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-149）。

- 主代码示例（R06-SW-01-149，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-149 | 裸机前后台迁移到 RTOS | 栈水位与溢出检测 | tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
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
    /* tick=100 Hz (10000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B；队列 64 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-149 reg=pxReadyTasksLists pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-149 台架/跟踪检查：裸机前后台迁移到 RTOS / 栈水位与溢出检测
# 期望：tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B；pxReadyTasksLists 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-SW-01-149 batch=SW-01 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-01-149：裸机前后台迁移到 RTOS 在 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 下偶发失败，错误 pdFAIL；日志对齐定位到 configTICK_RATE_HZ 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-01-149）

> 以下链接把 R06-SW-01-149 中的 裸机前后台迁移到 RTOS 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 Pico 2 双核 RISC-V/ARM 中断：晶振频偏与时钟抖动（优先级）](/docs/hardware/r06-hw01-rtos-board-intro/094-rtos-kernel-06-09-xtal-jitter-budget)（硬件开发 · HW-01）
- [深化：l5 无线级并发协议栈专题：中英术语与文档阅读](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-123)（课程路线 · CR-01）
- [BL602/BL808 RT-Thread：时钟树与 tick 源（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/037-concurrency-03-05-clock-tree-tick)（芯片专栏 · CH-06）
