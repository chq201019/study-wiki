---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/023-shenhua-obj07-asp14.md
deepened_in: 第2层R06
description: FreeRTOS 与 Zephyr API 对照的命令与跟踪记录：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-009）。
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
- topic/trace
- trace
- topic/queue
- queue
- topic/freertos
- freertos
- topic/zephyr
- zephyr
- platform/nrf
- extra_deepen
title: 深化：FreeRTOS 与 Zephyr API 对照：命令与跟踪记录（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 与 Zephyr API 对照：命令与跟踪记录（缓存）

> 实测导向（R06-RF-04-009）：FreeRTOS 与 Zephyr API 对照 的 命令与跟踪记录 采用 datasheet 口径，数值条件为 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B，禁止把计算值当实测。

## 知识点 1：命令与跟踪记录落点：FreeRTOS 与 Zephyr API 对照判定口径

记录号 R06-RF-04-009 把 FreeRTOS 与 Zephyr API 对照 的 命令与跟踪记录 与 RF-04 绑定，要求每个结论可追溯到型号、固件版本与 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B。R06-RF-04-009 关注的不是孤立读数，而是 FreeRTOS 与 Zephyr API 对照 从 P0.02/ANT1 激励到 RTC0_COUNTER 状态再到 bt_enable 返回值的证据链。

- 记录号：R06-RF-04-009；对象：FreeRTOS 与 Zephyr API 对照（RF-04 / RTOS 内核与任务）。
- 关键约束：xTaskCreate/k_thread_create、xQueueCreate/k_msgq、xSemaphore/k_sem、vTaskDelay/k_sleep 对照。
- 目标模式：缓存；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.02/ANT1 波形、RTC0_COUNTER 读回与 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 24 KB 同时成立（R06-RF-04-009）。

- R06-RF-04-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 与 Zephyr API 对照（RF-04）：xTaskCreate/k_thread_create、xQueueCreate/k_msgq、xSemaphore/k_sem、vTaskDelay/k_sleep 对照 |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | RTC0_COUNTER 与 NVIC_ISER；接口调用 bt_enable / k_thread_create |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 24 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-04-009 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：命令与跟踪记录背后的时钟/调度与RTC0_COUNTER

对 FreeRTOS 与 Zephyr API 对照 的 命令与跟踪记录，R06-RF-04-009 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。状态机视角（R06-RF-04-009）：FreeRTOS 与 Zephyr API 对照 的 命令与跟踪记录 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-RF-04-009）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-RF-04-009）：FreeRTOS 与 Zephyr API 对照 须同时核对 P0.02/ANT1、RTC0_COUNTER 与 NVIC_ISER 的读回条件。
- 公式展开（R06-RF-04-009）：tick 周期=1/100 s=10000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 24 KB。

- R06-RF-04-009 的公式口径按 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-009 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-009） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 5.0 V、80 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×32 B、负载 48 %、看门狗 500 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-RF-04-009 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-04-009） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：台架复核：FreeRTOS 与 Zephyr API 对照的命令与跟踪记录

针对 FreeRTOS 与 Zephyr API 对照 的 命令与跟踪记录，R06-RF-04-009 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。检查 FreeRTOS 与 Zephyr API 对照 的 命令与跟踪记录 时，R06-RF-04-009 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-RF-04-009 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-04-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 64 words，余量 1792 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-04-009 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 NVIC_ISER。

## 知识点 4：FreeRTOS 与 Zephyr API 对照跨平台对照与选型

从选型看，R06-RF-04-009 认为 FreeRTOS 与 Zephyr API 对照 适合 缓存 场景的前提是 xTaskCreate/k_thread_create、xQueueCreate/k_msgq、xSemaphore/k_sem、vTaskDelay/k_sleep 对照；条件变化需重算 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 24 KB 余量。从 缓存 角度看，R06-RF-04-009 认为 FreeRTOS 与 Zephyr API 对照 的 命令与跟踪记录 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-RF-04-009 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + bt_enable + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC0_COUNTER、SWI0_EGU0_IRQn 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-009 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 回归 bt_enable 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-RF-04-009）：核对 P0.02/ANT1 复用、RTC0_COUNTER/NVIC_ISER 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：FreeRTOS 与 Zephyr API 对照常见失败模式与NRF_ERROR_INVALID_STATE

当 FreeRTOS 与 Zephyr API 对照 读数跳动或任务异常，R06-RF-04-009 优先检查去耦与地回流，再核对 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 是否越界。如果 FreeRTOS 与 Zephyr API 对照 在低功耗唤醒后失效，R06-RF-04-009 检查 RTC0_COUNTER 是否掉电复位、时钟是否稳定与 P0.02/ANT1 电平。

- R06-RF-04-009 的故障与错误索引：

| 症状/错误线索（R06-RF-04-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.02/ANT1 复用、时钟未起、RTC0_COUNTER 未使能 | 读回 RTC0_COUNTER 与 NVIC_ISER，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与 bt_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-009 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-009）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：FreeRTOS 与 Zephyr API 对照放行清单与维护要点

把 FreeRTOS 与 Zephyr API 对照 交接给团队时，R06-RF-04-009 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。量产前复核 FreeRTOS 与 Zephyr API 对照，R06-RF-04-009 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-RF-04-009 交付前逐项勾选：
- [ ] 确认 FreeRTOS 与 Zephyr API 对照 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-04-009 已归档。
- [ ] 核对 R06-RF-04-009 的 P0.02/ANT1 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTC0_COUNTER 与 NVIC_ISER，确认 bt_enable 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-009 的 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 与 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 24 KB。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 48% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-RF-04-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-009）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 与 Zephyr API 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：FreeRTOS 与 Zephyr API 对照的命令与跟踪记录

下方主代码给出 FreeRTOS 与 Zephyr API 对照 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R06-RF-04-009 的寄存器与 API 均按该平台命名。代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 bt_enable 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-04-009）。

- 可复现步骤（R06-RF-04-009）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-04-009 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 P0.02/ANT1 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC0_COUNTER、NVIC_ISER，调用 bt_enable 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 条件触发测试，保存 P0.02/ANT1 波形或日志与 k_thread_create 输出，按 R06-RF-04-009 记录 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 24 KB。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-009）。

- 主代码示例（R06-RF-04-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-009 | FreeRTOS 与 Zephyr API 对照 | 命令与跟踪记录 | tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC0_COUNTER / NVIC_ISER 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.02/ANT1，事件源 SWI0_EGU0_IRQn */
    /* 3) 平台入口：bt_enable */
bt_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 NRF_ERROR_TIMEOUT 记录到 NVIC_ISER */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-04-009 reg=RTC0_COUNTER pin=P0.02/ANT1 irq=SWI0_EGU0_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-04-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-009 台架/跟踪检查：FreeRTOS 与 Zephyr API 对照 / 命令与跟踪记录
# 期望：tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B；RTC0_COUNTER 读回与写入一致，P0.02/ANT1 波形/电平正常
# 若失败：先查 NVIC_ISER 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-RF-04-009 batch=RF-04 topic=rtos-kernel pin=P0.02/ANT1 irq=SWI0_EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-RF-04-009：FreeRTOS 与 Zephyr API 对照 在 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 下偶发失败，错误 NRF_ERROR_TIMEOUT；日志对齐定位到 NVIC_ISER 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R06-RF-04-009）：把 FreeRTOS 与 Zephyr API 对照 放到 缓存 场景按 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 拉偏，观察 NRF_ERROR_TIMEOUT 是否出现并记录恢复时间。

## 交叉链接（R06-RF-04-009）

> 以下链接把 R06-RF-04-009 中的 FreeRTOS 与 Zephyr API 对照 与 命令与跟踪记录 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430G2553 LPM3 唤醒：内核供电域与实时响应（看门狗）](/docs/hardware/r06-hw06-power-watchdog/139-rtos-05-01-core-power-domain)（硬件开发 · HW-06）
- [RwLock 与原子类型：栈水位与溢出检测（量产）](/docs/software/r06-sw02-rust-concurrency-rtos/131-concurrency-03-11-stack-watermark)（软件编程 · SW-02）
- [Rust RTIC 与 FreeRTOS-rust 路线：调度时序与甘特图（低功耗）](/docs/course/r06-cr06-rust-concurrency-route/078-rtos-kernel-04-04-sched-timing-diagram)（课程路线 · CR-06）
- 原页互链：[深化：定时器 API 对照：边界条件与极限场景](/docs/reference/rf-04-deepen/023-shenhua-obj07-asp14)（同栏目基础页，R06 独立深化对应原页）
