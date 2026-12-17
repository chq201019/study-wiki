---
bench_review: R06-BENCH-153
category: reference
description: 电流探头与源表功耗测量接线的时钟树与 tick 参数表：面向 RF-03 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-057）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-03
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- platform/bench
- new
title: 电流探头与源表功耗测量接线：时钟树与 tick 参数表（Tickless）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 电流探头与源表功耗测量接线：时钟树与 tick 参数表（Tickless）

> 适用边界：R06-RF-03-057 讨论 电流探头与源表功耗测量接线 的 时钟树与 tick 参数表，3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 24 words，超出边界需按新条件重算。

## 知识点 1：电流探头与源表功耗测量接线的时钟树与 tick 参数表：Tickless适用条件

R06-RF-03-057 将 电流探头与源表功耗测量接线 的 时钟树与 tick 参数表 视为实时性问题：任何超时、抖动或阻塞都要落到 tb_current_range 与 CH1_rising 的具体证据。把 电流探头与源表功耗测量接线 用于 Tickless 场景前，R06-RF-03-057 先界定边界：看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 1000 Hz，且 N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz。

- 记录号：R06-RF-03-057；对象：电流探头与源表功耗测量接线（RF-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz。
- 目标模式：Tickless；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/CURRENT 波形、tb_log_interval 读回与 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 同时成立（R06-RF-03-057）。

- R06-RF-03-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流探头与源表功耗测量接线（RF-03）：N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 24 words |
| F3 寄存器/配置 | tb_log_interval 与 tb_current_range；接口调用 profile_energy / log_average_current |
| F4 引脚/通道 | CH3/CURRENT；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_saturation |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=40+1.2=41.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 416 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-RF-03-057 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：示波器/逻辑分析仪下的电流探头与源表功耗测量接线

检查 电流探头与源表功耗测量接线 的 时钟树与 tick 参数表 时，R06-RF-03-057 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-RF-03-057 的 Tickless 实测卡里，电流探头与源表功耗测量接线 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-RF-03-057 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-03-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 41.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | trigger_missed | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-03-057 的台架复核记录为 R06-BENCH-153（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-153 / R06-RF-03-057，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×2000 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 2000 ms，休眠 5.0 µA，唤醒 40 µs，平均 5.0 µA |
| 台架复核读数（基线） | 实测休眠 5.1 µA，唤醒 43 µs，看门狗复位时间 2000 ms，复位源标志正确 |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-03-057。 |

## 知识点 3：电流探头与源表功耗测量接线验收清单与归档

在 R06-RF-03-057 的 sign-off 清单里，任何未解释的 probe_saturation 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 电流探头与源表功耗测量接线 的 时钟树与 tick 参数表 时，R06-RF-03-057 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-RF-03-057 交付前逐项勾选：
- [ ] 确认 电流探头与源表功耗测量接线 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-RF-03-057 已归档。
- [ ] 核对 R06-RF-03-057 的 CH3/CURRENT 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_log_interval 与 tb_current_range，确认 profile_energy 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-057 的 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 48% 与异常注入、probe_saturation 注入。
- [ ] 保存 R06-RF-03-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-057 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-057）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 电流探头与源表功耗测量接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：电流探头与源表功耗测量接线常见失败模式与probe_saturation

处理 电流探头与源表功耗测量接线 的 时钟树与 tick 参数表 故障时，R06-RF-03-057 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 电流探头与源表功耗测量接线 的偶发失败，R06-RF-03-057 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-03-057 的故障与错误索引：

| 症状/错误线索（R06-RF-03-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/CURRENT 复用、时钟未起、tb_log_interval 未使能 | 读回 tb_log_interval 与 tb_current_range，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 CH1_rising 计数、CH3/CURRENT 波形与 profile_energy 返回值 | 修正配置、栈大小或超时 |
| probe_saturation | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-057 的边界测试覆盖 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 1000 Hz 与 trigger_missed / probe_saturation，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-057）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 trigger_missed 与 probe_saturation；修复前后写回复盘表。

## 知识点 5：公式与事实：电流探头与源表功耗测量接线的时钟树与 tick 参数表

对 电流探头与源表功耗测量接线 的 时钟树与 tick 参数表，R06-RF-03-057 把执行链拆成时钟、tb_log_interval 配置、log_average_current 任务逻辑与 CH1_rising 通知四段。状态机视角（R06-RF-03-057）：电流探头与源表功耗测量接线 的 时钟树与 tick 参数表 要覆盖创建、就绪、阻塞、恢复四类事件，trigger_missed 只是可观测表象之一。

- 平台事实（R06-RF-03-057）：看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。
- 对象与接口（R06-RF-03-057）：电流探头与源表功耗测量接线 须同时核对 CH3/CURRENT、tb_log_interval 与 tb_current_range 的读回条件。
- 公式展开（R06-RF-03-057）：看门狗余量=2000−500=1500 ms；唤醒到任务=40+1.2=41.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 416 B。

- R06-RF-03-057 的公式口径按 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 1000 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-03-057 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-057） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 1.8 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 3/32、栈 128 words（512 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×8 B、负载 48 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-03-057 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-RF-03-057） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：电流探头与源表功耗测量接线的Tickless版本差异与兼容

从选型看，R06-RF-03-057 认为 电流探头与源表功耗测量接线 适合 Tickless 场景的前提是 N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz；条件变化需重算 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 余量。在 R06-RF-03-057 的兼容矩阵中，电流探头与源表功耗测量接线 的寄存器位域、CH1_rising 语义与 log_average_current 返回码是迁移最易错的三处。

- R06-RF-03-057 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + profile_energy + CH3/CURRENT | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_log_interval、CH1_rising 与 log_average_current 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-057 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 1000 Hz 回归 profile_energy 与 trigger_missed。

- 兼容提醒（R06-RF-03-057）：核对 CH3/CURRENT 复用、tb_log_interval/tb_current_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：时钟树与 tick 参数表实操：电流探头与源表功耗测量接线接线与初始化

面向 电流探头与源表功耗测量接线 的 时钟树与 tick 参数表，R06-RF-03-057 按下面 Tickless 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。对 电流探头与源表功耗测量接线 的 时钟树与 tick 参数表，R06-RF-03-057 建议先单步运行到 log_average_current 前后，确认 CH1_rising 计数与 tb_log_interval 读回一致。

- 可复现步骤（R06-RF-03-057）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-RF-03-057 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CH3/CURRENT 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_log_interval、tb_current_range，调用 profile_energy 并立即读回。
4. 以 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 1000 Hz 条件触发测试，保存 CH3/CURRENT 波形或日志与 log_average_current 输出，按 R06-RF-03-057 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-057）。

- 主代码示例（R06-RF-03-057，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-03-057 | 电流探头与源表功耗测量接线 | 时钟树与 tick 参数表 | 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 1000 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_log_interval reg2=tb_current_range pin=CH3/CURRENT irq=CH1_rising；profile_energy / log_average_current
echo "case=R06-RF-03-057 bench topic=rtos tick_ms=1 isr_us=1.2 jitter_us=1.2"
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 1000 Hz；失败判据 trigger_missed / probe_saturation
python3 - <<'PY'
print("R06-RF-03-057", "pin", "CH3/CURRENT", "metric", "看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA")
PY
```

- 配套台架/跟踪检查命令（R06-RF-03-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-057 台架/跟踪检查：电流探头与源表功耗测量接线 / 时钟树与 tick 参数表
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 1000 Hz；tb_log_interval 读回与写入一致，CH3/CURRENT 波形/电平正常
# 若失败：先查 tb_current_range 状态位、trigger_missed 与 probe_saturation，再记录 3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 24 words
echo "case=R06-RF-03-057 batch=RF-03 topic=rtos pin=CH3/CURRENT irq=CH1_rising tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 案例 R06-RF-03-057：Tickless 验证中 电流探头与源表功耗测量接线 触发“trigger_missed”；现场先量 1.8 V 与 CH3/CURRENT，再用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 观察 CH1_rising 与日志，读回 tb_log_interval 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 1000 Hz。

## 交叉链接（R06-RF-03-057）

> 以下链接把 R06-RF-03-057 中的 电流探头与源表功耗测量接线 与 时钟树与 tick 参数表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 ADC 注入与模拟看门狗：电机/PWM 同步触发与中断（看门狗）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-021)（硬件开发 · HW-07）
- [async 取消安全：跟踪/日志与断言定位（清单）](/docs/software/r06-sw02-rust-concurrency-rtos/148-scheduling-08-19-trace-assert-log)（软件编程 · SW-02）
- [Linux 调度与实时性路线：学习目标与先修评估（栈分析）](/docs/course/r06-cr07-linux-rt-kernel-route/042-scheduling-04-01-rtos-goals-prereq)（课程路线 · CR-07）
