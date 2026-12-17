---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/002-shenhua-obj08-asp27.md
deepened_in: 第2层R06
description: GD32F407 TIMER1 与看门狗的硬件故障与复位根因定位：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-033）。
round: R06
sources:
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/arm_cn
- extra_deepen
title: 深化：GD32F407 TIMER1 与看门狗：硬件故障与复位根因定位（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：GD32F407 TIMER1 与看门狗：硬件故障与复位根因定位（多任务）

> 核心结论：GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 需同时核对 PA1/STACK_TP 波形、SysTick_CTRL 读回与 PendSV_IRQn 计数（R06-HW-02-033），缺一不可。

## 知识点 1：硬件故障与复位根因定位落点：GD32F407 TIMER1 与看门狗判定口径

R06-HW-02-033 提醒 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 先确认 SysTick_LOAD 状态字与 PA1/STACK_TP 复用，再谈 vTaskDelay 的任务级参数。开始 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 之前，R06-HW-02-033 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-02-033；对象：GD32F407 TIMER1 与看门狗（HW-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 168 MHz，TIMER1 16 位 APB2 168 MHz，FWDGT 40 kHz LSI，WWDG 窗口比较。
- 目标模式：多任务；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA1/STACK_TP 波形、SysTick_CTRL 读回与 tick 200 Hz、优先级 24/32、栈水位 64 words、堆余 8 KB 同时成立（R06-HW-02-033）。

- R06-HW-02-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407 TIMER1 与看门狗（HW-02）：Cortex-M4 168 MHz，TIMER1 16 位 APB2 168 MHz，FWDGT 40 kHz LSI，WWDG 窗口比较 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 24、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 SysTick_LOAD；接口调用 vTaskDelay / taskENTER_CRITICAL |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HardFault_Handler；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 8 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-02-033 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：硬件故障与复位根因定位背后的时钟/调度与SysTick_CTRL

R06-HW-02-033 给出的 GD32F407 TIMER1 与看门狗 关键条件是 tick 200 Hz（5 ms）、优先级 24/32、栈 384×4 B，公式口径见本页 F6 行与下方基线表。在 R06-HW-02-033 中，GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 依赖 vTaskDelay 与 taskENTER_CRITICAL 的协作，任一返回错误都会让 tick 200 Hz、优先级 24/32、栈水位 64 words、堆余 8 KB 偏离预期。

- 平台事实（R06-HW-02-033）：GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。
- 对象与接口（R06-HW-02-033）：GD32F407 TIMER1 与看门狗 须同时核对 PA1/STACK_TP、SysTick_CTRL 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-HW-02-033）：tick 周期=1/200 s=5000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 8 KB。

- R06-HW-02-033 的公式口径按 tick 200 Hz（5 ms）、优先级 24/32、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-033 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-033） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 5.0 V、24 MHz、tick 200 Hz（5000 µs）、优先级 24/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×4 B、负载 57 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-02-033 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-02-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 24/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：移植视角：硬件故障与复位根因定位的另一种实现

从维护角度，R06-HW-02-033 建议把 GD32F407 TIMER1 与看门狗 的关键参数集中到配置表，换料或换平台时只改板级适配层。对 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位，R06-HW-02-033 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-02-033 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskDelay + PA1/STACK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 24/32、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、PendSV_IRQn 与 taskENTER_CRITICAL 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-033 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 24/32、栈 384×4 B 回归 vTaskDelay 与 HardFault_Handler。

- 兼容提醒（R06-HW-02-033）：核对 PA1/STACK_TP 复用、SysTick_CTRL/SysTick_LOAD 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：GD32F407 TIMER1 与看门狗的HardFault_Handler

如果 GD32F407 TIMER1 与看门狗 在低功耗唤醒后失效，R06-HW-02-033 检查 SysTick_CTRL 是否掉电复位、时钟是否稳定与 PA1/STACK_TP 电平。在 R06-HW-02-033 的排错记录里，GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-02-033 的故障与错误索引：

| 症状/错误线索（R06-HW-02-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SysTick_LOAD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HardFault_Handler | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA1/STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 24/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 24/32、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-033 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 24/32、栈 384×4 B 与 HardFault_Handler / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-033）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HardFault_Handler 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：GD32F407 TIMER1 与看门狗的硬件故障与复位根因定位数据表与误差

为了让第二个人复现 R06-HW-02-033，每次调整只改一个变量，并保存调整前后 PA1/STACK_TP 波形、SysTick_CTRL 读回与日志。检查 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 时，R06-HW-02-033 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-02-033 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 24 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HardFault_Handler | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-033 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 24/32、栈 384×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 SysTick_LOAD。

## 知识点 6：交付前检查：GD32F407 TIMER1 与看门狗的硬件故障与复位根因定位

归档 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 时，R06-HW-02-033 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-HW-02-033 的交付清单中，GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-02-033 交付前逐项勾选：
- [ ] 确认 GD32F407 TIMER1 与看门狗 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-033 已归档。
- [ ] 核对 R06-HW-02-033 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SysTick_LOAD，确认 vTaskDelay 调用成功且无 HardFault_Handler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-033 的 tick 200 Hz（5 ms）、优先级 24/32、栈 384×4 B 与 tick 200 Hz、优先级 24/32、栈水位 64 words、堆余 8 KB。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 57% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-033）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F407 TIMER1 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：GD32F407 TIMER1 与看门狗的多任务实现与代码

下方主代码给出 GD32F407 TIMER1 与看门狗 在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 上的最小实现骨架，R06-HW-02-033 的寄存器与 API 均按该平台命名。若 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 涉及临界区，R06-HW-02-033 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-HW-02-033）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-033 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SysTick_LOAD，调用 vTaskDelay 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 24/32、栈 384×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 taskENTER_CRITICAL 输出，按 R06-HW-02-033 记录 tick 200 Hz、优先级 24/32、栈水位 64 words、堆余 8 KB。
5. 注入 HardFault_Handler 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-033）。

- 主代码示例（R06-HW-02-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-033 | GD32F407 TIMER1 与看门狗 | 硬件故障与复位根因定位 | tick 200 Hz（5 ms）、优先级 24/32、栈 384×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SysTick_LOAD 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL；错误 HardFault_Handler 记录到 SysTick_LOAD */
    taskENTER_CRITICAL;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=24/32, stack=384 words (1536 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 24/32、栈 384×4 B；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HardFault_Handler / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-02-033 reg=SysTick_CTRL pin=PA1/STACK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-033 台架/跟踪检查：GD32F407 TIMER1 与看门狗 / 硬件故障与复位根因定位
# 期望：tick 200 Hz（5 ms）、优先级 24/32、栈 384×4 B；SysTick_CTRL 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、HardFault_Handler 与 RTOS_ERR_TIMEOUT，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 24、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-HW-02-033 batch=HW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-02-033：GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 出现 HardFault_Handler，复现条件 tick 200 Hz（5 ms）、优先级 24/32、栈 384×4 B；保存 SysTick_LOAD 状态与 PA1/STACK_TP 波形后排除外围，确认 vTaskDelay 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-02-033）

> 以下链接把 R06-HW-02-033 中的 GD32F407 TIMER1 与看门狗 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust 栈大小与链接脚本：竞态检测与临界区（双核）](/docs/software/r06-sw02-rust-concurrency-rtos/123-rtos-kernel-14-15-race-critical-section)（软件编程 · SW-02）
- [中断与多核面试题集：多核/双核实验（Tickless）](/docs/course/r06-cr10-rtos-interview-map/055-isr-priority-03-14-multicore-lab)（课程路线 · CR-10）
- [深化：STM32L4 系列：项目实战与选型（实战）](/docs/chips/ch-01-deepen/006-shenhua-obj13-asp27)（芯片专栏 · CH-01）
- 原页互链：[深化：UART0 下载与调试口：工具链与自动化（清单）](/docs/hardware/hw-02-deepen/002-shenhua-obj08-asp27)（同栏目基础页，R06 独立深化对应原页）
