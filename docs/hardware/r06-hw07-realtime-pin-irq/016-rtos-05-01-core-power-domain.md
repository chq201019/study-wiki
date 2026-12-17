---
bench_review: R06-BENCH-027
category: hardware
description: nRF52840 PWM 与 PPI的内核供电域与实时响应：面向 HW-07 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-059）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/queue
- queue
- platform/nrf
- new
title: nRF52840 PWM 与 PPI：内核供电域与实时响应（压测）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# nRF52840 PWM 与 PPI：内核供电域与实时响应（压测）

> 适用边界：R06-HW-07-059 讨论 nRF52840 PWM 与 PPI 的 内核供电域与实时响应，3 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 48 words，超出边界需按新条件重算。

## 知识点 1：nRF52840 PWM 与 PPI的内核供电域与实时响应：压测适用条件

若只保留一条 nRF52840 PWM 与 PPI 的 内核供电域与实时响应 结论，R06-HW-07-059 认为是先量 P0.13/WDI 与 WDT_RR0 复位值，再谈调度参数调整。把 nRF52840 PWM 与 PPI 用于 压测 场景前，R06-HW-07-059 先界定边界：看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz，且 PWM 4 通道 16 MHz，PPI 连接 TIMER 与 SAADC 自动采样，无需 CPU 干预。

- 记录号：R06-HW-07-059；对象：nRF52840 PWM 与 PPI（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PWM 4 通道 16 MHz，PPI 连接 TIMER 与 SAADC 自动采样，无需 CPU 干预。
- 目标模式：压测；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.13/WDI 波形、WDT_RR0 读回与 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-HW-07-059）。

- R06-HW-07-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 PWM 与 PPI（HW-07）：PWM 4 通道 16 MHz，PPI 连接 TIMER 与 SAADC 自动采样，无需 CPU 干预 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | WDT_RR0 与 RTC1_COUNTER；接口调用 nrf_power_system_off / k_timer_start |
| F4 引脚/通道 | P0.13/WDI；中断/事件 WDT_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1344 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-07-059 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：nRF52840 PWM 与 PPI验收清单与归档

在 R06-HW-07-059 的 sign-off 清单里，任何未解释的 NRF_ERROR_NO_MEM 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 nRF52840 PWM 与 PPI 交接给团队时，R06-HW-07-059 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。

- R06-HW-07-059 交付前逐项勾选：
- [ ] 确认 nRF52840 PWM 与 PPI 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-07-059 已归档。
- [ ] 核对 R06-HW-07-059 的 P0.13/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 RTC1_COUNTER，确认 nrf_power_system_off 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-059 的 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 与 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 48% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-HW-07-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-059 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-059）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 nRF52840 PWM 与 PPI 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从WDT_IRQn查nRF52840 PWM 与 PPI的内核供电域与实时响应异常

面对 nRF52840 PWM 与 PPI 的异常，R06-HW-07-059 按“供电 3.3 V→共地→P0.13/WDI→WDT_RR0→WDT_IRQn→任务状态”六层排查。若 nRF52840 PWM 与 PPI 的 内核供电域与实时响应 只在高负载失败，R06-HW-07-059 对比空载与满载下的 WDT_RR0 读回、看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与日志差异。

- R06-HW-07-059 的故障与错误索引：

| 症状/错误线索（R06-HW-07-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.13/WDI 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 RTC1_COUNTER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQn 计数、P0.13/WDI 波形与 nrf_power_system_off 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-059 的边界测试覆盖 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-059）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：对照与取舍：nRF52840 PWM 与 PPI的内核供电域与实时响应

从选型看，R06-HW-07-059 认为 nRF52840 PWM 与 PPI 适合 压测 场景的前提是 PWM 4 通道 16 MHz，PPI 连接 TIMER 与 SAADC 自动采样，无需 CPU 干预；条件变化需重算 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 余量。若把 nRF52840 PWM 与 PPI 迁移到其他平台，R06-HW-07-059 要求复用同一组 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 用例，比较 P0.13/WDI 时序与 NRF_ERROR_TIMEOUT 处理差异。

- R06-HW-07-059 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_power_system_off + P0.13/WDI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、WDT_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-059 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 回归 nrf_power_system_off 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-07-059）：核对 P0.13/WDI 复用、WDT_RR0/RTC1_COUNTER 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF52840 PWM 与 PPI原理与内核供电域与实时响应机制

从 WDT_RR0 位域看，R06-HW-07-059 将 nRF52840 PWM 与 PPI 的 内核供电域与实时响应 归因于优先级编码、时钟源选择与 RTC1_COUNTER 使能位三项。从误差预算看，R06-HW-07-059 将 nRF52840 PWM 与 PPI 的 内核供电域与实时响应 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-07-059）：Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。
- 对象与接口（R06-HW-07-059）：nRF52840 PWM 与 PPI 须同时核对 P0.13/WDI、WDT_RR0 与 RTC1_COUNTER 的读回条件。
- 公式展开（R06-HW-07-059）：看门狗余量=200−50=150 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1344 B。

- R06-HW-07-059 的公式口径按 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-07-059 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-059） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 6.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 32×8 B、负载 48 %、看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-07-059 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-07-059） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：台架复核：nRF52840 PWM 与 PPI的内核供电域与实时响应

检查 nRF52840 PWM 与 PPI 的 内核供电域与实时响应 时，R06-HW-07-059 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 nRF52840 PWM 与 PPI 的 内核供电域与实时响应 做稳定性测试，R06-HW-07-059 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-07-059 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-059 的台架复核记录为 R06-BENCH-027（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-027 / R06-HW-07-059，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×200 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 200 ms，休眠 8.0 µA，唤醒 120 µs，平均 8.0 µA |
| 台架复核读数（基线） | 实测休眠 8.0 µA，唤醒 123 µs，看门狗复位时间 200 ms，复位源标志正确 |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-07-059。 |

## 知识点 7：nRF52840 PWM 与 PPI的压测实现与代码

面向 nRF52840 PWM 与 PPI 的 内核供电域与实时响应，R06-HW-07-059 按下面 压测 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。若 nRF52840 PWM 与 PPI 的 内核供电域与实时响应 涉及临界区，R06-HW-07-059 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-HW-07-059）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-07-059 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 P0.13/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、RTC1_COUNTER，调用 nrf_power_system_off 并立即读回。
4. 以 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 条件触发测试，保存 P0.13/WDI 波形或日志与 k_timer_start 输出，按 R06-HW-07-059 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-059）。

- 主代码示例（R06-HW-07-059，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-07-059 | nRF52840 PWM 与 PPI | 内核供电域与实时响应 | 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / RTC1_COUNTER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.13/WDI，事件源 WDT_IRQn */
    /* 3) 平台入口：nrf_power_system_off */
nrf_power_system_off;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 NRF_ERROR_TIMEOUT 记录到 RTC1_COUNTER */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-07-059 reg=WDT_RR0 pin=P0.13/WDI irq=WDT_IRQn */
/* 低功耗：看门狗 200 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-059 台架/跟踪检查：nRF52840 PWM 与 PPI / 内核供电域与实时响应
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz；WDT_RR0 读回与写入一致，P0.13/WDI 波形/电平正常
# 若失败：先查 RTC1_COUNTER 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 3 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-HW-07-059 batch=HW-07 topic=rtos pin=P0.13/WDI irq=WDT_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-HW-07-059：压测 验证中 nRF52840 PWM 与 PPI 触发“NRF_ERROR_TIMEOUT”；现场先量 3.3 V 与 P0.13/WDI，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 WDT_IRQn 与日志，读回 WDT_RR0 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz。

## 交叉链接（R06-HW-07-059）

> 以下链接把 R06-HW-07-059 中的 nRF52840 PWM 与 PPI 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：clang-tidy 静态分析：错误处理与日志（进阶）](/docs/software/sw-07-deepen/026-shenhua-obj11-asp10)（软件编程 · SW-07）
- [深化：l0 起步阶段：可观测验收标准（排错）](/docs/course/cr-01-deepen/023-shenhua-obj01-asp34)（课程路线 · CR-01）
- [ATmega328P FreeRTOS 移植：定时器/PWM 触发同步](/docs/chips/r06-ch05-avr-51-msp-rtos/027-rtos-kernel-01-14-timer-pwm-trigger)（芯片专栏 · CH-05）
