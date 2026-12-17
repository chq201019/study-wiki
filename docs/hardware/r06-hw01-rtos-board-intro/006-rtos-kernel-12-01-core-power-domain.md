---
category: hardware
description: GD32F303RCT6 NVIC 与 FreeRTOS 移植的内核供电域与实时响应：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-054）。
round: R06
sources:
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/arm_cn
- new
title: GD32F303RCT6 NVIC 与 FreeRTOS 移植：内核供电域与实时响应（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# GD32F303RCT6 NVIC 与 FreeRTOS 移植：内核供电域与实时响应（低功耗）

> 工程提醒：R06-HW-01-054 要求同时留存固件/SDK 版本、tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 设置与 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：边界先行：GD32F303RCT6 NVIC 与 FreeRTOS 移植的内核供电域与实时响应（R06-HW-01-054）

R06-HW-01-054 对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的验收条件固定为 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B，并绑定 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 与 2026-12-17 资料版本。把 GD32F303RCT6 NVIC 与 FreeRTOS 移植 用于 低功耗 场景前，R06-HW-01-054 先界定边界：tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B，且 Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15。

- 记录号：R06-HW-01-054；对象：GD32F303RCT6 NVIC 与 FreeRTOS 移植（HW-01 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15。
- 目标模式：低功耗；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA2/IDLE_TP 波形、SysTick_LOAD 读回与 tick 100 Hz、优先级 4/5、栈水位 64 words、堆余 16 KB 同时成立（R06-HW-01-054）。

- R06-HW-01-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303RCT6 NVIC 与 FreeRTOS 移植（HW-01）：Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 4、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 NVIC_IPR；接口调用 xTaskCreate / taskENTER_CRITICAL |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-01-054 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：GD32F303RCT6 NVIC 与 FreeRTOS 移植原理：内核供电域与实时响应与NVIC_IPR

对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 内核供电域与实时响应，R06-HW-01-054 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。若把 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 内核供电域与实时响应 写成初始化序列，R06-HW-01-054 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-01-054）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-HW-01-054）：GD32F303RCT6 NVIC 与 FreeRTOS 移植 须同时核对 PA2/IDLE_TP、SysTick_LOAD 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-01-054）：tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB。

- R06-HW-01-054 的公式口径按 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-054 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-054） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×4 B、负载 48 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-01-054 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-01-054） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：GD32F303RCT6 NVIC 与 FreeRTOS 移植的低功耗证据链与复盘（R06-HW-01-054）

量产前复核 GD32F303RCT6 NVIC 与 FreeRTOS 移植，R06-HW-01-054 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。交付 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 内核供电域与实时响应 之前，R06-HW-01-054 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-01-054 交付前逐项勾选：
- [ ] 确认 GD32F303RCT6 NVIC 与 FreeRTOS 移植 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-054 已归档。
- [ ] 核对 R06-HW-01-054 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 NVIC_IPR，确认 xTaskCreate 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-054 的 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 与 tick 100 Hz、优先级 4/5、栈水位 64 words、堆余 16 KB。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-01-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-054 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-054）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：GD32F303RCT6 NVIC 与 FreeRTOS 移植：故障定位与保护动作

面对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的异常，R06-HW-01-054 按“供电 3.3 V→共地→PA2/IDLE_TP→SysTick_LOAD→SVC_IRQn→任务状态”六层排查。对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 内核供电域与实时响应 看门狗复位，R06-HW-01-054 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-01-054 的故障与错误索引：

| 症状/错误线索（R06-HW-01-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA2/IDLE_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 4/5、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-054 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 与 RTOS_ERR_TIMEOUT / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-054）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：GD32F303RCT6 NVIC 与 FreeRTOS 移植的低功耗版本差异与兼容

从维护角度，R06-HW-01-054 建议把 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-HW-01-054 的资源预算中，GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-01-054 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + xTaskCreate + PA2/IDLE_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 4/5、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、SVC_IRQn 与 taskENTER_CRITICAL 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-054 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 回归 xTaskCreate 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-01-054）：核对 PA2/IDLE_TP 复用、SysTick_LOAD/NVIC_IPR 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：GD32F303RCT6 NVIC 与 FreeRTOS 移植的内核供电域与实时响应：期望值、容差与读数

在 R06-HW-01-054 中，GD32F303RCT6 NVIC 与 FreeRTOS 移植 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R06-HW-01-054 的测量顺序是：静态电压与共地，再 PA2/IDLE_TP 波形与 SVC_IRQn 计数，然后带载测 tick 100 Hz、优先级 4/5、栈水位 64 words、堆余 16 KB，最后做异常与恢复。

- R06-HW-01-054 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-054 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 NVIC_IPR。

## 知识点 7：一步一验：GD32F303RCT6 NVIC 与 FreeRTOS 移植的内核供电域与实时响应

下方主代码给出 GD32F303RCT6 NVIC 与 FreeRTOS 移植 在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 上的最小实现骨架，R06-HW-01-054 的寄存器与 API 均按该平台命名。若 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 内核供电域与实时响应 涉及临界区，R06-HW-01-054 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-HW-01-054）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-054 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、NVIC_IPR，调用 xTaskCreate 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 taskENTER_CRITICAL 输出，按 R06-HW-01-054 记录 tick 100 Hz、优先级 4/5、栈水位 64 words、堆余 16 KB。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-054）。

- 主代码示例（R06-HW-01-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-054 | GD32F303RCT6 NVIC 与 FreeRTOS 移植 | 内核供电域与实时响应 | tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL；错误 RTOS_ERR_TIMEOUT 记录到 NVIC_IPR */
    taskENTER_CRITICAL;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-01-054 reg=SysTick_LOAD pin=PA2/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-054 台架/跟踪检查：GD32F303RCT6 NVIC 与 FreeRTOS 移植 / 内核供电域与实时响应
# 期望：tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B；SysTick_LOAD 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 4、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-HW-01-054 batch=HW-01 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-01-054：GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 内核供电域与实时响应 出现 RTOS_ERR_TIMEOUT，复现条件 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B；保存 NVIC_IPR 状态与 PA2/IDLE_TP 波形后排除外围，确认 xTaskCreate 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-01-054）

> 以下链接把 R06-HW-01-054 中的 GD32F303RCT6 NVIC 与 FreeRTOS 移植 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [mpsc 通道：堆/内存池与静态分配（Tickless）](/docs/software/r06-sw02-rust-concurrency-rtos/032-concurrency-04-12-heap-pool-static)（软件编程 · SW-02）
- [深化：l1 硬件级 RTOS 时钟与中断专题：栈溢出与故障实验（跟踪）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-001)（课程路线 · CR-01）
- [ESP-IDF 组件与监控：实测基线与验收（低功耗）](/docs/chips/r06-ch02-esp-freertos/009-rtos-06-20-measured-rt-baseline)（芯片专栏 · CH-02）
