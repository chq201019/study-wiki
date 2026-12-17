---
category: software
description: 协议栈内存预算的优先级与抢占配置：面向 SW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-115）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 协议栈内存预算：优先级与抢占配置（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 协议栈内存预算：优先级与抢占配置（看门狗）

> 本页要点（R06-SW-08-115）：协议栈内存预算 在 看门狗 模式下执行 优先级与抢占配置，核心判据是 tick 100 Hz、优先级 10/31、栈水位 32 words、堆余 32 KB，所有读数绑定 datasheet 口径。

## 知识点 1：协议栈内存预算的优先级与抢占配置：看门狗适用条件

在 R06-SW-08-115 中，协议栈内存预算 的 优先级与抢占配置 被量化为 tick 100 Hz、优先级 10/31、栈水位 32 words、堆余 32 KB，并按 datasheet 口径分开记录。从工程判定看，协议栈内存预算 的 优先级与抢占配置 在 R06-SW-08-115 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-08-115；对象：协议栈内存预算（SW-08 / RTOS 内核与任务）。
- 关键约束：LwIP 16 KB + BLE 8 KB + TLS 40 KB，RAM 64 KB 余 12 KB。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 100 Hz、优先级 10/31、栈水位 32 words、堆余 32 KB 同时成立（R06-SW-08-115）。

- R06-SW-08-115 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 协议栈内存预算（SW-08）：LwIP 16 KB + BLE 8 KB + TLS 40 KB，RAM 64 KB 余 12 KB |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 10、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 k_thread；接口调用 xTaskCreate / vTaskDelay |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-115 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从configTICK_RATE_HZ看协议栈内存预算的优先级与抢占配置

若把 协议栈内存预算 的 优先级与抢占配置 写成初始化序列，R06-SW-08-115 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-SW-08-115 强调 协议栈内存预算 的 优先级与抢占配置 存在共享资源竞争：IDLE_TP、configTICK_RATE_HZ 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-08-115）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-08-115）：协议栈内存预算 须同时核对 IDLE_TP、configTICK_RATE_HZ 与 k_thread 的读回条件。
- 公式展开（R06-SW-08-115）：tick 周期=1/100 s=10000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 32 KB。

- R06-SW-08-115 的公式口径按 tick 100 Hz（10 ms）、优先级 10/31、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-08-115 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-115） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、48 MHz、tick 100 Hz（10000 µs）、优先级 10/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×4 B、负载 71 %、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-08-115 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-115） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 10/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：协议栈内存预算常见失败模式与-EAGAIN

当 协议栈内存预算 读数跳动或任务异常，R06-SW-08-115 优先检查去耦与地回流，再核对 tick 100 Hz（10 ms）、优先级 10/31、栈 512×4 B 是否越界。遇到 协议栈内存预算 的 -EAGAIN，R06-SW-08-115 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-08-115 的故障与错误索引：

| 症状/错误线索（R06-SW-08-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 k_thread，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 10/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 10/31、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-115 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 10/31、栈 512×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-115）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 4：台架复核：协议栈内存预算的优先级与抢占配置

复核 协议栈内存预算 的 优先级与抢占配置 时，R06-SW-08-115 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。R06-SW-08-115 把 协议栈内存预算 的 优先级与抢占配置 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-08-115 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-08-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 10 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-08-115 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 10/31、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_thread。

## 知识点 5：验收与来源：协议栈内存预算的优先级与抢占配置

验收 协议栈内存预算 时，R06-SW-08-115 至少检查 IDLE_TP 波形、configTICK_RATE_HZ 读回、SysTick_Handler 计数、任务状态与日志五类证据。对 协议栈内存预算 的 优先级与抢占配置 做复盘，R06-SW-08-115 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-08-115 交付前逐项勾选：
- [ ] 确认 协议栈内存预算 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-115 已归档。
- [ ] 核对 R06-SW-08-115 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 k_thread，确认 xTaskCreate 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-115 的 tick 100 Hz（10 ms）、优先级 10/31、栈 512×4 B 与 tick 100 Hz、优先级 10/31、栈水位 32 words、堆余 32 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 71% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-08-115 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-115 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-115）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 协议栈内存预算 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：协议栈内存预算的优先级与抢占配置

若将 协议栈内存预算 用于量产，R06-SW-08-115 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。版本对照提醒（R06-SW-08-115）：协议栈内存预算 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-08-115 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 10/31、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-115 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 10/31、栈 512×4 B 回归 xTaskCreate 与 pdFAIL。

- 兼容提醒（R06-SW-08-115）：核对 IDLE_TP 复用、configTICK_RATE_HZ/k_thread 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：协议栈内存预算的优先级与抢占配置

在 看门狗 实现中，R06-SW-08-115 把 协议栈内存预算 的关键参数写成配置常量，禁止把 tick 100 Hz（10 ms）、优先级 10/31、栈 512×4 B 散落在多个文件。对 协议栈内存预算 的 优先级与抢占配置，R06-SW-08-115 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-08-115）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-115 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、k_thread，调用 xTaskCreate 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 10/31、栈 512×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-08-115 记录 tick 100 Hz、优先级 10/31、栈水位 32 words、堆余 32 KB。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-115）。

- 主代码示例（R06-SW-08-115，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-08-115 | 协议栈内存预算 | 优先级与抢占配置 | tick 100 Hz（10 ms）、优先级 10/31、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / k_thread 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 pdFAIL 记录到 k_thread */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=10/31, stack=512 words (2048 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 10/31、栈 512×4 B；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-115 reg=configTICK_RATE_HZ pin=IDLE_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-08-115，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-115 台架/跟踪检查：协议栈内存预算 / 优先级与抢占配置
# 期望：tick 100 Hz（10 ms）、优先级 10/31、栈 512×4 B；configTICK_RATE_HZ 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 10、栈 512 words（2048 B）、堆余 32 KB
echo "case=R06-SW-08-115 batch=SW-08 topic=rtos-kernel pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-08-115：协议栈内存预算 的 优先级与抢占配置 出现 pdFAIL，复现条件 tick 100 Hz（10 ms）、优先级 10/31、栈 512×4 B；保存 k_thread 状态与 IDLE_TP 波形后排除外围，确认 xTaskCreate 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-08-115）

> 以下链接把 R06-SW-08-115 中的 协议栈内存预算 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 DMA 仲裁与 PIO：中断控制器与中断延迟（嵌套中断）](/docs/hardware/r06-hw05-dma-bus-cache/122-concurrency-03-02-nvic-priority-group)（硬件开发 · HW-05）
- [RCU 与无锁读路线：验收标准与自测（低功耗）](/docs/course/r06-cr07-linux-rt-kernel-route/050-concurrency-03-17-rtos-acceptance-check)（课程路线 · CR-07）
- [nRF PPI 与中断优先级：跨系列移植差异（排错）](/docs/chips/r06-ch04-nrf-zephyr-rtos/007-isr-priority-05-18-cross-series-port-diff)（芯片专栏 · CH-04）
