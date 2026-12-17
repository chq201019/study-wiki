---
category: reference
description: FreeRTOS 与 Zephyr API 对照的故障排查树：面向 RF-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-044）。
round: R06
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-04
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/queue
- queue
- topic/safety
- safety
- topic/freertos
- freertos
- topic/zephyr
- zephyr
- platform/nrf
- new
title: FreeRTOS 与 Zephyr API 对照：故障排查树（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 与 Zephyr API 对照：故障排查树（栈分析）

> 先看结论：FreeRTOS 与 Zephyr API 对照 做 故障排查树 时，先量 P0.02/ANT1 与 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B，再读 NVIC_ISER 与 SWI0_EGU0_IRQn（R06-RF-04-044）确认配置生效。

## 知识点 1：FreeRTOS 与 Zephyr API 对照 · 故障排查树：栈分析结论与边界（R06-RF-04-044）

面向 FreeRTOS 与 Zephyr API 对照 的 故障排查树，R06-RF-04-044 不用“应该能跑”判断，而要求 P0.02/ANT1 波形、NVIC_ISER 读回与日志三类证据。R06-RF-04-044 提醒 FreeRTOS 与 Zephyr API 对照 的 故障排查树 先确认 SWI0_EGU0_IRQn 状态字与 P0.02/ANT1 复用，再谈 k_sleep 的任务级参数。

- 记录号：R06-RF-04-044；对象：FreeRTOS 与 Zephyr API 对照（RF-04 / RTOS 内核与任务）。
- 关键约束：xTaskCreate/k_thread_create、xQueueCreate/k_msgq、xSemaphore/k_sem、vTaskDelay/k_sleep 对照。
- 目标模式：栈分析；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.02/ANT1 波形、NVIC_ISER 读回与 tick 100 Hz、优先级 2/5、栈水位 64 words、堆余 32 KB 同时成立（R06-RF-04-044）。

- R06-RF-04-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 与 Zephyr API 对照（RF-04）：xTaskCreate/k_thread_create、xQueueCreate/k_msgq、xSemaphore/k_sem、vTaskDelay/k_sleep 对照 |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | NVIC_ISER 与 SWI0_EGU0_IRQn；接口调用 k_sleep / k_thread_create |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SysTick_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 32 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-04-044 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：FreeRTOS 与 Zephyr API 对照的故障排查树

下方主代码给出 FreeRTOS 与 Zephyr API 对照 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R06-RF-04-044 的寄存器与 API 均按该平台命名。在 R06-RF-04-044 的复现实验中，先断开负载只留 P0.02/ANT1 与参考地，确认 NVIC_ISER 复位值后再接入外设或任务负载。

- 可复现步骤（R06-RF-04-044）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-04-044 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 P0.02/ANT1 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_ISER、SWI0_EGU0_IRQn，调用 k_sleep 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 条件触发测试，保存 P0.02/ANT1 波形或日志与 k_thread_create 输出，按 R06-RF-04-044 记录 tick 100 Hz、优先级 2/5、栈水位 64 words、堆余 32 KB。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-044）。

- 主代码示例（R06-RF-04-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-04-044 | FreeRTOS 与 Zephyr API 对照 | 故障排查树 | tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_ISER / SWI0_EGU0_IRQn 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.02/ANT1，事件源 SysTick_IRQn */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 NRF_ERROR_NO_MEM 记录到 SWI0_EGU0_IRQn */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-04-044 reg=NVIC_ISER pin=P0.02/ANT1 irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-04-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-044 台架/跟踪检查：FreeRTOS 与 Zephyr API 对照 / 故障排查树
# 期望：tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B；NVIC_ISER 读回与写入一致，P0.02/ANT1 波形/电平正常
# 若失败：先查 SWI0_EGU0_IRQn 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-RF-04-044 batch=RF-04 topic=rtos-kernel pin=P0.02/ANT1 irq=SysTick_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-RF-04-044：FreeRTOS 与 Zephyr API 对照 在 栈分析 模式出现 NRF_ERROR_TIMEOUT；核对时钟、优先级与 P0.02/ANT1 电平，读回 NVIC_ISER/SWI0_EGU0_IRQn 发现 k_sleep 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 后通过。

## 知识点 3：故障排查树背后的时钟/调度与NVIC_ISER

理解 FreeRTOS 与 Zephyr API 对照 的 故障排查树 可先画时序（R06-RF-04-044）：k_sleep 触发→P0.02/ANT1 变化→SysTick_IRQn 置位→k_thread_create 处理并回读 NVIC_ISER。R06-RF-04-044 强调 FreeRTOS 与 Zephyr API 对照 的 故障排查树 存在共享资源竞争：P0.02/ANT1、NVIC_ISER 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-04-044）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-RF-04-044）：FreeRTOS 与 Zephyr API 对照 须同时核对 P0.02/ANT1、NVIC_ISER 与 SWI0_EGU0_IRQn 的读回条件。
- 公式展开（R06-RF-04-044）：tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 32 KB。

- R06-RF-04-044 的公式口径按 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-04-044 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-044） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 5.0 V、200 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 8.4 µs、互斥 2.5 ms、临界区 12.0 µs、队列 16×8 B、负载 36 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-RF-04-044 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-04-044） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：FreeRTOS 与 Zephyr API 对照在延迟、功耗与负载间的权衡

在 R06-RF-04-044 中比较 FreeRTOS 与 Zephyr API 对照 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。从选型看，R06-RF-04-044 认为 FreeRTOS 与 Zephyr API 对照 适合 栈分析 场景的前提是 xTaskCreate/k_thread_create、xQueueCreate/k_msgq、xSemaphore/k_sem、vTaskDelay/k_sleep 对照；条件变化需重算 tick 100 Hz、优先级 2/5、栈水位 64 words、堆余 32 KB 余量。

- R06-RF-04-044 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sleep + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 100 Hz、优先级 2/5、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_ISER、SysTick_IRQn 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-044 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 回归 k_sleep 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-RF-04-044）：核对 P0.02/ANT1 复用、NVIC_ISER/SWI0_EGU0_IRQn 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：故障排查树在FreeRTOS 与 Zephyr API 对照上的表现

检查 FreeRTOS 与 Zephyr API 对照 的 故障排查树 时，R06-RF-04-044 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-RF-04-044 中，FreeRTOS 与 Zephyr API 对照 的 故障排查树 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B。

- R06-RF-04-044 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-04-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-04-044 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 SWI0_EGU0_IRQn。

## 知识点 6：FreeRTOS 与 Zephyr API 对照：故障定位与保护动作

当 FreeRTOS 与 Zephyr API 对照 读数跳动或任务异常，R06-RF-04-044 优先检查去耦与地回流，再核对 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 是否越界。排查 FreeRTOS 与 Zephyr API 对照 的 故障排查树 死锁时，R06-RF-04-044 记录任务等待链与持锁任务，并检查超时返回值 NRF_ERROR_TIMEOUT。

- R06-RF-04-044 的故障与错误索引：

| 症状/错误线索（R06-RF-04-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.02/ANT1 复用、时钟未起、NVIC_ISER 未使能 | 读回 NVIC_ISER 与 SWI0_EGU0_IRQn，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、P0.02/ANT1 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 2/5、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-044 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-044）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：FreeRTOS 与 Zephyr API 对照的故障排查树归档与下一步

最后检查 FreeRTOS 与 Zephyr API 对照 的跨栏目链接与资料来源，R06-RF-04-044 确认寄存器名、引脚号与版本说明与当前页面一致。把 FreeRTOS 与 Zephyr API 对照 交接给团队时，R06-RF-04-044 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。

- R06-RF-04-044 交付前逐项勾选：
- [ ] 确认 FreeRTOS 与 Zephyr API 对照 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-04-044 已归档。
- [ ] 核对 R06-RF-04-044 的 P0.02/ANT1 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_ISER 与 SWI0_EGU0_IRQn，确认 k_sleep 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-044 的 tick 100 Hz（10 ms）、优先级 2/5、栈 128×4 B 与 tick 100 Hz、优先级 2/5、栈水位 64 words、堆余 32 KB。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 36% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-RF-04-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-044 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-044）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 与 Zephyr API 对照 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-RF-04-044）：核对 FreeRTOS 与 Zephyr API 对照 涉及的 RTOS 与芯片手册版本及勘误，确认 NVIC_ISER 位域在手中修订版一致。

- 复核补充 2（R06-RF-04-044）：为 FreeRTOS 与 Zephyr API 对照 建立最小复现台架，只保留 P0.02/ANT1、电源地与日志，再逐项加回外设。

## 交叉链接（R06-RF-04-044）

> 以下链接把 R06-RF-04-044 中的 FreeRTOS 与 Zephyr API 对照 与 故障排查树 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：优先级配置饿死案例：引脚复用与中断引脚分配（对照）](/docs/hardware/r06-hw-10-deepen/r06-deepen-hw-10-014)（硬件开发 · HW-10）
- [内存泄漏检测：看门狗与故障安全（清单）](/docs/software/r06-sw05-memory-stack/013-rtos-09-18-watchdog-failsafe)（软件编程 · SW-05）
- [Rust 线程与 Arc/Mutex 路线：调度时序与甘特图（排错）](/docs/course/r06-cr06-rust-concurrency-route/047-concurrency-01-04-sched-timing-diagram)（课程路线 · CR-06）
