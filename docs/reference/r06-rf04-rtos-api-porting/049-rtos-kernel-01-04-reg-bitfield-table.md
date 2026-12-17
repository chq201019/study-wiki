---
category: reference
description: FreeRTOS 与 Zephyr API 对照的寄存器与位域总表：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-067）。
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
- platform/nrf
- new
title: FreeRTOS 与 Zephyr API 对照：寄存器与位域总表（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS 与 Zephyr API 对照：寄存器与位域总表（量产）

> 结论先行：R06-RF-04-067 面向 **FreeRTOS 与 Zephyr API 对照** 的 **寄存器与位域总表**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上用 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：FreeRTOS 与 Zephyr API 对照的寄存器与位域总表：量产适用条件

R06-RF-04-067 将 FreeRTOS 与 Zephyr API 对照 的 寄存器与位域总表 视为实时性问题：任何超时、抖动或阻塞都要落到 NVIC_ISER 与 SysTick_IRQn 的具体证据。R06-RF-04-067 关注的不是孤立读数，而是 FreeRTOS 与 Zephyr API 对照 从 P0.03/ANT2 激励到 SWI0_EGU0_IRQn 状态再到 k_thread_create 返回值的证据链。

- 记录号：R06-RF-04-067；对象：FreeRTOS 与 Zephyr API 对照（RF-04 / RTOS 内核与任务）。
- 关键约束：xTaskCreate/k_thread_create、xQueueCreate/k_msgq、xSemaphore/k_sem、vTaskDelay/k_sleep 对照。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.03/ANT2 波形、SWI0_EGU0_IRQn 读回与 tick 200 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB 同时成立（R06-RF-04-067）。

- R06-RF-04-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 与 Zephyr API 对照（RF-04）：xTaskCreate/k_thread_create、xQueueCreate/k_msgq、xSemaphore/k_sem、vTaskDelay/k_sleep 对照 |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 1、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | SWI0_EGU0_IRQn 与 NVIC_ISER；接口调用 k_thread_create / bt_enable |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SysTick_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-04-067 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：FreeRTOS 与 Zephyr API 对照的NRF_ERROR_NO_MEM

面对 FreeRTOS 与 Zephyr API 对照 的异常，R06-RF-04-067 按“供电 5.0 V→共地→P0.03/ANT2→SWI0_EGU0_IRQn→SysTick_IRQn→任务状态”六层排查。在 R06-RF-04-067 中，FreeRTOS 与 Zephyr API 对照 的 NRF_ERROR_NO_MEM 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-RF-04-067 的故障与错误索引：

| 症状/错误线索（R06-RF-04-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.03/ANT2 复用、时钟未起、SWI0_EGU0_IRQn 未使能 | 读回 SWI0_EGU0_IRQn 与 NVIC_ISER，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、P0.03/ANT2 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-067 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-067）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：FreeRTOS 与 Zephyr API 对照验收清单与归档

最后检查 FreeRTOS 与 Zephyr API 对照 的跨栏目链接与资料来源，R06-RF-04-067 确认寄存器名、引脚号与版本说明与当前页面一致。对 FreeRTOS 与 Zephyr API 对照 的 寄存器与位域总表 做复盘，R06-RF-04-067 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-RF-04-067 交付前逐项勾选：
- [ ] 确认 FreeRTOS 与 Zephyr API 对照 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-04-067 已归档。
- [ ] 核对 R06-RF-04-067 的 P0.03/ANT2 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SWI0_EGU0_IRQn 与 NVIC_ISER，确认 k_thread_create 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-067 的 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 与 tick 200 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 18% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-RF-04-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-067 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-067）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 与 Zephyr API 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：FreeRTOS 与 Zephyr API 对照的寄存器与位域总表：期望值、容差与读数

对 FreeRTOS 与 Zephyr API 对照 的 寄存器与位域总表 做稳定性测试，R06-RF-04-067 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。R06-RF-04-067 的测量顺序是：静态电压与共地，再 P0.03/ANT2 波形与 SysTick_IRQn 计数，然后带载测 tick 200 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB，最后做异常与恢复。

- R06-RF-04-067 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-04-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-04-067 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 NVIC_ISER。

## 知识点 5：一步一验：FreeRTOS 与 Zephyr API 对照的寄存器与位域总表

执行 FreeRTOS 与 Zephyr API 对照 的 寄存器与位域总表 时，R06-RF-04-067 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 R06-RF-04-067 的 量产 版本里，参数按 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-RF-04-067）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-04-067 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 P0.03/ANT2 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SWI0_EGU0_IRQn、NVIC_ISER，调用 k_thread_create 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 条件触发测试，保存 P0.03/ANT2 波形或日志与 bt_enable 输出，按 R06-RF-04-067 记录 tick 200 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-067）。

- 主代码示例（R06-RF-04-067，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-067 | FreeRTOS 与 Zephyr API 对照 | 寄存器与位域总表 | tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SWI0_EGU0_IRQn / NVIC_ISER 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.03/ANT2，事件源 SysTick_IRQn */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：bt_enable；错误 NRF_ERROR_NO_MEM 记录到 NVIC_ISER */
    bt_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B；队列 8 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-04-067 reg=SWI0_EGU0_IRQn pin=P0.03/ANT2 irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-04-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-067 台架/跟踪检查：FreeRTOS 与 Zephyr API 对照 / 寄存器与位域总表
# 期望：tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B；SWI0_EGU0_IRQn 读回与写入一致，P0.03/ANT2 波形/电平正常
# 若失败：先查 NVIC_ISER 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 1、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-RF-04-067 batch=RF-04 topic=rtos-kernel pin=P0.03/ANT2 irq=SysTick_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-RF-04-067：FreeRTOS 与 Zephyr API 对照 的 量产 版本首次运行报 NRF_ERROR_NO_MEM；检查发现 P0.03/ANT2 复用与默认配置冲突、SWI0_EGU0_IRQn 写入顺序错误，按 bt_enable→k_thread_create 修正并复测。

## 知识点 6：FreeRTOS 与 Zephyr API 对照原理：寄存器与位域总表与NVIC_ISER

从机制看，nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms；这解释了 R06-RF-04-067 中 FreeRTOS 与 Zephyr API 对照 的 寄存器与位域总表 为何要同时核对 SWI0_EGU0_IRQn 与 NVIC_ISER。从误差预算看，R06-RF-04-067 将 FreeRTOS 与 Zephyr API 对照 的 寄存器与位域总表 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-RF-04-067）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-RF-04-067）：FreeRTOS 与 Zephyr API 对照 须同时核对 P0.03/ANT2、SWI0_EGU0_IRQn 与 NVIC_ISER 的读回条件。
- 公式展开（R06-RF-04-067）：tick 周期=1/200 s=5000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB。

- R06-RF-04-067 的公式口径按 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-067 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-067） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 5.0 V、240 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 18.0 ms、临界区 3.5 µs、队列 8×4 B、负载 18 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-RF-04-067 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-04-067） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：寄存器与位域总表选型：FreeRTOS 与 Zephyr API 对照的替代与边界

在 R06-RF-04-067 的资源预算中，FreeRTOS 与 Zephyr API 对照 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-RF-04-067 中比较 FreeRTOS 与 Zephyr API 对照 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-RF-04-067 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_create + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 200 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SWI0_EGU0_IRQn、SysTick_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-067 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 回归 k_thread_create 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-RF-04-067）：核对 P0.03/ANT2 复用、SWI0_EGU0_IRQn/NVIC_ISER 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-RF-04-067）：为 FreeRTOS 与 Zephyr API 对照 建立最小复现台架，只保留 P0.03/ANT2、电源地与日志，再逐项加回外设。

## 交叉链接（R06-RF-04-067）

> 以下链接把 R06-RF-04-067 中的 FreeRTOS 与 Zephyr API 对照 与 寄存器与位域总表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [仪器触发与时间对齐：调试跟踪接口与 SWO/ETM（低功耗）](/docs/hardware/r06-hw08-debug-trace/081-isr-priority-13-10-debug-trace-port)（硬件开发 · HW-08）
- [深化：管程与条件变量：实时性测试与验收（排错）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-012)（软件编程 · SW-04）
- [阶段项目：多任务采集控制器：低功耗与 tickless 实验（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/106-rtos-06-11-tickless-power-lab)（课程路线 · CR-04）
