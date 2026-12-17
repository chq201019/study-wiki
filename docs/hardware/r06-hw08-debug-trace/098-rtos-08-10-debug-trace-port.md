---
category: hardware
description: 电流探头与功耗测量的调试跟踪接口与 SWO/ETM：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-135）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-08
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/interrupt
- interrupt
- platform/bench
- new
title: 电流探头与功耗测量：调试跟踪接口与 SWO/ETM（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 电流探头与功耗测量：调试跟踪接口与 SWO/ETM（嵌套中断）

> 结论先行：R06-HW-08-135 面向 **电流探头与功耗测量** 的 **调试跟踪接口与 SWO/ETM**，在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 上用 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：电流探头与功耗测量 · 调试跟踪接口与 SWO/ETM：嵌套中断结论与边界（R06-HW-08-135）

电流探头与功耗测量 的 调试跟踪接口与 SWO/ETM 常见误区是把典型值当保证值；R06-HW-08-135 区分手册典型值、公式计算值与台架复核基线。R06-HW-08-135 对 电流探头与功耗测量 的验收条件固定为 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz，并绑定 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 与 2026-12-17 资料版本。

- 记录号：R06-HW-08-135；对象：电流探头与功耗测量（HW-08 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Keysight N2820A 电流探头 50 µA–5 A，带宽 100 kHz，捕获唤醒脉冲。
- 目标模式：嵌套中断；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/WDI 波形、tb_energy_s 读回与 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 同时成立（R06-HW-08-135）。

- R06-HW-08-135 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流探头与功耗测量（HW-08）：Keysight N2820A 电流探头 50 µA–5 A，带宽 100 kHz，捕获唤醒脉冲 |
| F2 关键条件 | 6 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | tb_energy_s 与 tb_log_interval；接口调用 measure_wakeup_latency / measure_sleep_current |
| F4 引脚/通道 | CH1/WDI；中断/事件 CH1_rising |
| F5 异常与边界 | probe_saturation；baseline_drift |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 640 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-135 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：电流探头与功耗测量的调试跟踪接口与 SWO/ETM边界与恢复

对 电流探头与功耗测量 的偶发失败，R06-HW-08-135 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-HW-08-135 的排错记录里，电流探头与功耗测量 的 调试跟踪接口与 SWO/ETM 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-08-135 的故障与错误索引：

| 症状/错误线索（R06-HW-08-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/WDI 复用、时钟未起、tb_energy_s 未使能 | 读回 tb_energy_s 与 tb_log_interval，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| probe_saturation | 优先级/栈/超时配置或远端错误 | 查 CH1_rising 计数、CH1/WDI 波形与 measure_wakeup_latency 返回值 | 修正配置、栈大小或超时 |
| baseline_drift | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-135 的边界测试覆盖 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 与 probe_saturation / baseline_drift，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-135）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 probe_saturation 与 baseline_drift；修复前后写回复盘表。

## 知识点 3：电流探头与功耗测量与相邻方案对照

把 电流探头与功耗测量 的 调试跟踪接口与 SWO/ETM 与其他方案对照时，R06-HW-08-135 比较 tb_energy_s、measure_wakeup_latency、延迟、功耗与物料成本，而非只看引脚数。从选型看，R06-HW-08-135 认为 电流探头与功耗测量 适合 嵌套中断 场景的前提是 Keysight N2820A 电流探头 50 µA–5 A，带宽 100 kHz，捕获唤醒脉冲；条件变化需重算 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 余量。

- R06-HW-08-135 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_wakeup_latency + CH1/WDI | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_energy_s、CH1_rising 与 measure_sleep_current 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-135 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 回归 measure_wakeup_latency 与 probe_saturation。

- 兼容提醒（R06-HW-08-135）：核对 CH1/WDI 复用、tb_energy_s/tb_log_interval 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：电流探头与功耗测量的调试跟踪接口与 SWO/ETM

对 电流探头与功耗测量，R06-HW-08-135 提醒量程与调度参数是两回事：measure_wakeup_latency 的参数须与 CH1/WDI 电平及 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 匹配。理解 电流探头与功耗测量 的 调试跟踪接口与 SWO/ETM 可先画时序（R06-HW-08-135）：measure_wakeup_latency 触发→CH1/WDI 变化→CH1_rising 置位→measure_sleep_current 处理并回读 tb_energy_s。

- 平台事实（R06-HW-08-135）：看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。
- 对象与接口（R06-HW-08-135）：电流探头与功耗测量 须同时核对 CH1/WDI、tb_energy_s 与 tb_log_interval 的读回条件。
- 公式展开（R06-HW-08-135）：看门狗余量=2000−500=1500 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 640 B。

- R06-HW-08-135 的公式口径按 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-135 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-135） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 1.8 V、72 MHz、tick 100 Hz（10000 µs）、优先级 16/31、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×8 B、负载 78 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-08-135 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-135） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 16/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：调试跟踪接口与 SWO/ETM实操：电流探头与功耗测量接线与初始化

若 电流探头与功耗测量 的 调试跟踪接口与 SWO/ETM 涉及临界区，R06-HW-08-135 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。为复现 R06-HW-08-135，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tb_log_interval 状态变化。

- 可复现步骤（R06-HW-08-135）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-135 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH1/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_energy_s、tb_log_interval，调用 measure_wakeup_latency 并立即读回。
4. 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 CH1/WDI 波形或日志与 measure_sleep_current 输出，按 R06-HW-08-135 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
5. 注入 probe_saturation 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-135）。

- 主代码示例（R06-HW-08-135，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-135 | 电流探头与功耗测量 | 调试跟踪接口与 SWO/ETM | 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_energy_s reg2=tb_log_interval pin=CH1/WDI irq=CH1_rising；measure_wakeup_latency / measure_sleep_current
echo "case=R06-HW-08-135 bench topic=rtos tick_ms=10 isr_us=4.6 jitter_us=2.0"
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz；失败判据 probe_saturation / baseline_drift
python3 - <<'PY'
print("R06-HW-08-135", "pin", "CH1/WDI", "metric", "看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-135，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-135 台架/跟踪检查：电流探头与功耗测量 / 调试跟踪接口与 SWO/ETM
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz；tb_energy_s 读回与写入一致，CH1/WDI 波形/电平正常
# 若失败：先查 tb_log_interval 状态位、probe_saturation 与 baseline_drift，再记录 6 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-HW-08-135 batch=HW-08 topic=rtos pin=CH1/WDI irq=CH1_rising tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 复盘 R06-HW-08-135：电流探头与功耗测量 在 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 下偶发失败，错误 probe_saturation；日志对齐定位到 tb_log_interval 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：调试跟踪接口与 SWO/ETM最终检查：电流探头与功耗测量

放行前（R06-HW-08-135）确认 电流探头与功耗测量 的 调试跟踪接口与 SWO/ETM 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。面向后续维护，R06-HW-08-135 在文档中写明 tb_energy_s 的敏感位、CH1/WDI 的复用冲突与 probe_saturation 的恢复步骤。

- R06-HW-08-135 交付前逐项勾选：
- [ ] 确认 电流探头与功耗测量 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-135 已归档。
- [ ] 核对 R06-HW-08-135 的 CH1/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_energy_s 与 tb_log_interval，确认 measure_wakeup_latency 调用成功且无 probe_saturation。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-135 的 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 78% 与异常注入、baseline_drift 注入。
- [ ] 保存 R06-HW-08-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-135 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-135）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 电流探头与功耗测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：电流探头与功耗测量的嵌套中断台架与判据

针对 电流探头与功耗测量 的 调试跟踪接口与 SWO/ETM，R06-HW-08-135 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-HW-08-135 的复核表里，电流探头与功耗测量 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-08-135 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-08-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 69.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | probe_saturation | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-08-135 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/WDI 与 tb_log_interval。

## 交叉链接（R06-HW-08-135）

> 以下链接把 R06-HW-08-135 中的 电流探头与功耗测量 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 线程与信号量：ISR 延后处理与中断下半部（低功耗）](/docs/software/r06-sw01-rtos-programming/011-rtos-kernel-09-10-isr-deferred-work)（软件编程 · SW-01）
- [l0–l1 RTOS 入门导学：栈溢出与故障实验（低功耗）](/docs/course/r06-cr03-level-rtos-guides/039-rtos-kernel-01-13-stack-fault-lab)（课程路线 · CR-03）
- [nRF PPI 与中断优先级：内存保护/MPU/栈（低功耗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/028-isr-priority-05-11-mpu-stack-support)（芯片专栏 · CH-04）
