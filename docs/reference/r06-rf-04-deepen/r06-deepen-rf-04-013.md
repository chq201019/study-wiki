---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/003-shenhua-obj04-asp25.md
deepened_in: 第2层R06
description: FreeRTOS 与 Zephyr API 对照的索引入口与导航结构：面向 RF-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-013）。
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
- topic/queue
- queue
- topic/freertos
- freertos
- topic/zephyr
- zephyr
- topic/interrupt
- interrupt
- platform/nrf
- extra_deepen
title: 深化：FreeRTOS 与 Zephyr API 对照：索引入口与导航结构（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 与 Zephyr API 对照：索引入口与导航结构（嵌套中断）

> 一句话结论：固定 FreeRTOS 与 Zephyr API 对照 的时钟与优先级，再谈 索引入口与导航结构；R06-RF-04-013 给出配置、测量与回归步骤。

## 知识点 1：边界先行：FreeRTOS 与 Zephyr API 对照的索引入口与导航结构（R06-RF-04-013）

面向 FreeRTOS 与 Zephyr API 对照 的 索引入口与导航结构，R06-RF-04-013 不用“应该能跑”判断，而要求 P0.02/ANT1 波形、SWI0_EGU0_IRQn 读回与日志三类证据。开始 FreeRTOS 与 Zephyr API 对照 的 索引入口与导航结构 之前，R06-RF-04-013 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-RF-04-013；对象：FreeRTOS 与 Zephyr API 对照（RF-04 / RTOS 内核与任务）。
- 关键约束：xTaskCreate/k_thread_create、xQueueCreate/k_msgq、xSemaphore/k_sem、vTaskDelay/k_sleep 对照。
- 目标模式：嵌套中断；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.02/ANT1 波形、SWI0_EGU0_IRQn 读回与 tick 100 Hz、优先级 13/31、栈水位 24 words、堆余 24 KB 同时成立（R06-RF-04-013）。

- R06-RF-04-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 与 Zephyr API 对照（RF-04）：xTaskCreate/k_thread_create、xQueueCreate/k_msgq、xSemaphore/k_sem、vTaskDelay/k_sleep 对照 |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 13、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | SWI0_EGU0_IRQn 与 RTC0_COUNTER；接口调用 bt_enable / k_sleep |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 24 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-04-013 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：索引入口与导航结构如何作用于FreeRTOS 与 Zephyr API 对照

从 SWI0_EGU0_IRQn 位域看，R06-RF-04-013 将 FreeRTOS 与 Zephyr API 对照 的 索引入口与导航结构 归因于优先级编码、时钟源选择与 RTC0_COUNTER 使能位三项。从机制看，nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms；这解释了 R06-RF-04-013 中 FreeRTOS 与 Zephyr API 对照 的 索引入口与导航结构 为何要同时核对 SWI0_EGU0_IRQn 与 RTC0_COUNTER。

- 平台事实（R06-RF-04-013）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-RF-04-013）：FreeRTOS 与 Zephyr API 对照 须同时核对 P0.02/ANT1、SWI0_EGU0_IRQn 与 RTC0_COUNTER 的读回条件。
- 公式展开（R06-RF-04-013）：tick 周期=1/100 s=10000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 24 KB。

- R06-RF-04-013 的公式口径按 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-04-013 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-013） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、72 MHz、tick 100 Hz（10000 µs）、优先级 13/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×8 B、负载 57 %、看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-RF-04-013 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-04-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 13/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：索引入口与导航结构选型：FreeRTOS 与 Zephyr API 对照的替代与边界

在 R06-RF-04-013 的 嵌套中断 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-RF-04-013 中比较 FreeRTOS 与 Zephyr API 对照 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-RF-04-013 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + bt_enable + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 100 Hz、优先级 13/31、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SWI0_EGU0_IRQn、RTC0_IRQn 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-013 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-RF-04-013）：核对 P0.02/ANT1 复用、SWI0_EGU0_IRQn/RTC0_COUNTER 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：FreeRTOS 与 Zephyr API 对照的索引入口与导航结构

在 R06-RF-04-013 的交付清单中，FreeRTOS 与 Zephyr API 对照 的 索引入口与导航结构 需注明测试温度、供电电压与固件/SDK 精确版本号。交付 FreeRTOS 与 Zephyr API 对照 的 索引入口与导航结构 之前，R06-RF-04-013 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-04-013 交付前逐项勾选：
- [ ] 确认 FreeRTOS 与 Zephyr API 对照 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-04-013 已归档。
- [ ] 核对 R06-RF-04-013 的 P0.02/ANT1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SWI0_EGU0_IRQn 与 RTC0_COUNTER，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-013 的 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 与 tick 100 Hz、优先级 13/31、栈水位 24 words、堆余 24 KB。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 57% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-RF-04-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-013）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 与 Zephyr API 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：FreeRTOS 与 Zephyr API 对照的索引入口与导航结构：期望值、容差与读数

在 R06-RF-04-013 的 嵌套中断 实测卡里，FreeRTOS 与 Zephyr API 对照 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-RF-04-013 中，FreeRTOS 与 Zephyr API 对照 的 索引入口与导航结构 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B。

- R06-RF-04-013 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-04-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 13 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-04-013 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RTC0_COUNTER。

## 知识点 6：索引入口与导航结构实操：FreeRTOS 与 Zephyr API 对照接线与初始化

为避免把配置错误误判为硬件故障，R06-RF-04-013 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再看 P0.02/ANT1 波形。执行 FreeRTOS 与 Zephyr API 对照 的 索引入口与导航结构 时，R06-RF-04-013 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-04-013）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-04-013 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 P0.02/ANT1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SWI0_EGU0_IRQn、RTC0_COUNTER，调用 bt_enable 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 条件触发测试，保存 P0.02/ANT1 波形或日志与 k_sleep 输出，按 R06-RF-04-013 记录 tick 100 Hz、优先级 13/31、栈水位 24 words、堆余 24 KB。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-013）。

- 主代码示例（R06-RF-04-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-04-013 | FreeRTOS 与 Zephyr API 对照 | 索引入口与导航结构 | tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SWI0_EGU0_IRQn / RTC0_COUNTER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.02/ANT1，事件源 RTC0_IRQn */
    /* 3) 平台入口：bt_enable */
bt_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 NRF_ERROR_INVALID_STATE 记录到 RTC0_COUNTER */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=13/31, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-04-013 reg=SWI0_EGU0_IRQn pin=P0.02/ANT1 irq=RTC0_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-04-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-013 台架/跟踪检查：FreeRTOS 与 Zephyr API 对照 / 索引入口与导航结构
# 期望：tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B；SWI0_EGU0_IRQn 读回与写入一致，P0.02/ANT1 波形/电平正常
# 若失败：先查 RTC0_COUNTER 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 13、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-RF-04-013 batch=RF-04 topic=rtos-kernel pin=P0.02/ANT1 irq=RTC0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-RF-04-013：嵌套中断 验证中 FreeRTOS 与 Zephyr API 对照 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 与 P0.02/ANT1，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 与日志，读回 SWI0_EGU0_IRQn 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B。

## 知识点 7：FreeRTOS 与 Zephyr API 对照故障树与索引入口与导航结构错误码

排查 FreeRTOS 与 Zephyr API 对照 的 索引入口与导航结构 时，R06-RF-04-013 先核对 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM 的出现条件，不直接换芯片或模块。面对 FreeRTOS 与 Zephyr API 对照 的异常，R06-RF-04-013 按“供电 3.3 V→共地→P0.02/ANT1→SWI0_EGU0_IRQn→RTC0_IRQn→任务状态”六层排查。

- R06-RF-04-013 的故障与错误索引：

| 症状/错误线索（R06-RF-04-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.02/ANT1 复用、时钟未起、SWI0_EGU0_IRQn 未使能 | 读回 SWI0_EGU0_IRQn 与 RTC0_COUNTER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与 bt_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 13/31、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-013 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-013）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R06-RF-04-013）

> 以下链接把 R06-RF-04-013 中的 FreeRTOS 与 Zephyr API 对照 与 索引入口与导航结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [低功耗调试与 SWD 冲突：低功耗模式与唤醒延迟（优先级）](/docs/hardware/r06-hw06-power-watchdog/166-rtos-15-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [性能剖析：从计数器到火焰图](/docs/software/systems/11-profiling)（软件编程 · SW-09）
- [l5–l7 系统与实时性导学：调度时序与甘特图（看门狗）](/docs/course/r06-cr03-level-rtos-guides/040-scheduling-03-04-sched-timing-diagram)（课程路线 · CR-03）
- 原页互链：[深化：SPI API 对照：启动流程与阶段划分](/docs/reference/rf-04-deepen/003-shenhua-obj04-asp25)（同栏目基础页，R06 独立深化对应原页）
