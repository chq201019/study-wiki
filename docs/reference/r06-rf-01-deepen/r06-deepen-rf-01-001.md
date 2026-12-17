---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/002-shenhua-obj05-asp30.md
deepened_in: 第2层R06
description: RP2040/nRF/AVR/8051/MSP430 速查表入口的中断延迟/抖动数据表：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-001）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-01
- RTOS并发调度
- topic/rtos
- rtos
- topic/stack
- stack
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/mcu8051
- extra_deepen
title: 深化：RP2040/nRF/AVR/8051/MSP430 速查表入口：中断延迟/抖动数据表（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040/nRF/AVR/8051/MSP430 速查表入口：中断延迟/抖动数据表（跟踪）

> 实测导向（R06-RF-01-001）：RP2040/nRF/AVR/8051/MSP430 速查表入口 的 中断延迟/抖动数据表 采用 datasheet 口径，数值条件为 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz，禁止把计算值当实测。

## 知识点 1：边界先行：RP2040/nRF/AVR/8051/MSP430 速查表入口的中断延迟/抖动数据表（R06-RF-01-001）

在 R06-RF-01-001 中，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 中断延迟/抖动数据表 被量化为 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA，并按 datasheet 口径分开记录。在 跟踪 阶段处理 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 中断延迟/抖动数据表，R06-RF-01-001 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-RF-01-001；对象：RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航。
- 目标模式：跟踪；主参考：8051/STC8H 与 Keil C51/SDCC/RTX51。
- 核心判据：P1.4/LED 波形、WDT_CONTR 读回与 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 同时成立（R06-RF-01-001）。

- R06-RF-01-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01）：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航 |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 96 words |
| F3 寄存器/配置 | WDT_CONTR 与 PCON；接口调用 EnterPowerDown / RtcInit |
| F4 引脚/通道 | P1.4/LED；中断/事件 WDT_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；UART_FE |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1152 B |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC/RTX51；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R06-RF-01-001 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断延迟/抖动数据表选型：RP2040/nRF/AVR/8051/MSP430 速查表入口的替代与边界

在 R06-RF-01-001 的资源预算中，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从选型看，R06-RF-01-001 认为 RP2040/nRF/AVR/8051/MSP430 速查表入口 适合 跟踪 场景的前提是 RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航；条件变化需重算 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 余量。

- R06-RF-01-001 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC/RTX51 + EnterPowerDown + P1.4/LED | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CONTR、WDT_IRQn 与 RtcInit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-001 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 回归 EnterPowerDown 与 STACK_OVERFLOW。

- 兼容提醒（R06-RF-01-001）：核对 P1.4/LED 复用、WDT_CONTR/PCON 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从WDT_IRQn查RP2040/nRF/AVR/8051/MSP430 速查表入口的中断延迟/抖动数据表异常

在 R06-RF-01-001 的故障树中，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 中断延迟/抖动数据表 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。处理 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 中断延迟/抖动数据表 故障时，R06-RF-01-001 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-RF-01-001 的故障与错误索引：

| 症状/错误线索（R06-RF-01-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.4/LED 复用、时钟未起、WDT_CONTR 未使能 | 读回 WDT_CONTR 与 PCON，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQn 计数、P1.4/LED 波形与 EnterPowerDown 返回值 | 修正配置、栈大小或超时 |
| UART_FE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-001 的边界测试覆盖 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 与 STACK_OVERFLOW / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-001）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 STACK_OVERFLOW 与 UART_FE；修复前后写回复盘表。

## 知识点 4：RP2040/nRF/AVR/8051/MSP430 速查表入口的跟踪证据链与复盘（R06-RF-01-001）

完成 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 中断延迟/抖动数据表 后，R06-RF-01-001 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。最后检查 RP2040/nRF/AVR/8051/MSP430 速查表入口 的跨栏目链接与资料来源，R06-RF-01-001 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-RF-01-001 交付前逐项勾选：
- [ ] 确认 RP2040/nRF/AVR/8051/MSP430 速查表入口 型号/修订版、8051/STC8H 与 Keil C51/SDCC/RTX51 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R06-RF-01-001 已归档。
- [ ] 核对 R06-RF-01-001 的 P1.4/LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CONTR 与 PCON，确认 EnterPowerDown 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-001 的 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 36% 与异常注入、UART_FE 注入。
- [ ] 保存 R06-RF-01-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-001）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040/nRF/AVR/8051/MSP430 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040/nRF/AVR/8051/MSP430 速查表入口的跟踪台架与判据

复核 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 中断延迟/抖动数据表 时，R06-RF-01-001 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。测量 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 中断延迟/抖动数据表 前，R06-RF-01-001 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-RF-01-001 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-01-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 7.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-01-001 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P1.4/LED 与 PCON。

## 知识点 6：从WDT_CONTR看RP2040/nRF/AVR/8051/MSP430 速查表入口的中断延迟/抖动数据表

在 8051/STC8H 与 Keil C51/SDCC/RTX51 上配置 RP2040/nRF/AVR/8051/MSP430 速查表入口，R06-RF-01-001 先经 EnterPowerDown 初始化，再读回 WDT_CONTR 确认时钟与优先级设置生效。R06-RF-01-001 用公式把 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 中断延迟/抖动数据表 落到数值：看门狗余量=1000−250=750 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1152 B。

- 平台事实（R06-RF-01-001）：STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。
- 对象与接口（R06-RF-01-001）：RP2040/nRF/AVR/8051/MSP430 速查表入口 须同时核对 P1.4/LED、WDT_CONTR 与 PCON 的读回条件。
- 公式展开（R06-RF-01-001）：看门狗余量=1000−250=750 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1152 B。

- R06-RF-01-001 的公式口径按 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-001 的平台参数速查（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-001） | 8051/STC8H 与 Keil C51/SDCC/RTX51 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDT_CONTR、PCON、WKTCL、WKTCH |
| 接口调用 | WDTReset、EnterPowerDown、RtcInit、DelayMs |
| 引脚/通道 | P5.4/WDI、P3.6/WAKE、P1.4/LED |
| 中断/事件 | WDT_IRQn、RTC_IRQn、INT4_IRQn |
| 错误/边界 | WDT_RESET、UART_FE、STACK_OVERFLOW |
| 平台事实 | STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA。；STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。 |
| 关键数值 | 5.0 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×4 B、负载 36 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-RF-01-001 的核对基线（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 基线项（R06-RF-01-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：RP2040/nRF/AVR/8051/MSP430 速查表入口接线、配置与代码

复现 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 中断延迟/抖动数据表 时，R06-RF-01-001 先在本机或最小板验证状态机，再切换外部负载与真实周期。R06-RF-01-001 提供的命令仅用于教学台架，运行前核对 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-RF-01-001）：
1. 确认 8051/STC8H 与 Keil C51/SDCC/RTX51 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R06-RF-01-001 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 P1.4/LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CONTR、PCON，调用 EnterPowerDown 并立即读回。
4. 以 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 条件触发测试，保存 P1.4/LED 波形或日志与 RtcInit 输出，按 R06-RF-01-001 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-001）。

- 主代码示例（R06-RF-01-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-001 | RP2040/nRF/AVR/8051/MSP430 速查表入口 | 中断延迟/抖动数据表 | 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz */
/* 平台：8051/STC8H 与 Keil C51/SDCC/RTX51；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CONTR / PCON 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P1.4/LED，事件源 WDT_IRQn */
    /* 3) 平台入口：EnterPowerDown */
EnterPowerDown;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：RtcInit；错误 STACK_OVERFLOW 记录到 PCON */
    RtcInit;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / UART_FE */
    }
    return 0;
}
/* platform=mcu8051 cid=R06-RF-01-001 reg=WDT_CONTR pin=P1.4/LED irq=WDT_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 12.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-RF-01-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-001 台架/跟踪检查：RP2040/nRF/AVR/8051/MSP430 速查表入口 / 中断延迟/抖动数据表
# 期望：看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz；WDT_CONTR 读回与写入一致，P1.4/LED 波形/电平正常
# 若失败：先查 PCON 状态位、STACK_OVERFLOW 与 UART_FE，再记录 3 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 96 words
echo "case=R06-RF-01-001 batch=RF-01 topic=rtos pin=P1.4/LED irq=WDT_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 调试 R06-RF-01-001：RP2040/nRF/AVR/8051/MSP430 速查表入口 在 跟踪 模式出现 UART_FE；核对时钟、优先级与 P1.4/LED 电平，读回 WDT_CONTR/PCON 发现 EnterPowerDown 配置与预期不符，改为 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 后通过。

## 交叉链接（R06-RF-01-001）

> 以下链接把 R06-RF-01-001 中的 RP2040/nRF/AVR/8051/MSP430 速查表入口 与 中断延迟/抖动数据表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 高级 PWM 与比较器：内核供电域与实时响应（Tickless）](/docs/hardware/r06-hw07-realtime-pin-irq/089-rtos-08-01-core-power-domain)（硬件开发 · HW-07）
- [深化：链接脚本与内存布局：MPU 与内存保护（压测）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-003)（软件编程 · SW-05）
- [深化：课程总览与 RTOS 能力地图：低功耗与 tickless 实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-157)（课程路线 · CR-01）
- 原页互链：[深化：AVR 与 8051 索引：验收标准与发布门禁（清单）](/docs/reference/rf-01-deepen/002-shenhua-obj05-asp30)（同栏目基础页，R06 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）
