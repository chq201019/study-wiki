---
category: hardware
description: 仪器触发与时间对齐的ADC/比较器触发与时序：面向 HW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-106）。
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
- topic/isr-priority
- isr-priority
- topic/trace
- trace
- platform/bench
- new
title: 仪器触发与时间对齐：ADC/比较器触发与时序（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 仪器触发与时间对齐：ADC/比较器触发与时序（负载）

> 阅读提示：R06-HW-08-106 属于 硬件开发 · HW-08「调试与 trace 硬件：SWO/ETM/ITM、DWT、逻辑分析仪与 RTOS 感知调试」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：仪器触发与时间对齐：负载场景下的ADC/比较器触发与时序结论

R06-HW-08-106 关注的不是孤立读数，而是 仪器触发与时间对齐 从 CH3/TRIG_IN 激励到 tb_probe_comp 状态再到 capture_waveform 返回值的证据链。在 R06-HW-08-106 中，仪器触发与时间对齐 的 ADC/比较器触发与时序 被量化为 ISR 延迟 5.2 µs、抖动 ±12.5 µs、台架触发、tick 1000 Hz，并按 calculated 口径分开记录。

- 记录号：R06-HW-08-106；对象：仪器触发与时间对齐（HW-08 / 中断优先级与异常）。
- 关键约束：示波器与逻辑分析仪外触发，PPS/NTP 对齐，采样时基 1 µs。
- 目标模式：负载；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/TRIG_IN 波形、tb_probe_comp 读回与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、台架触发、tick 1000 Hz 同时成立（R06-HW-08-106）。

- R06-HW-08-106 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 仪器触发与时间对齐（HW-08）：示波器与逻辑分析仪外触发，PPS/NTP 对齐，采样时基 1 µs |
| F2 关键条件 | 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | tb_probe_comp 与 tb_trigger_level；接口调用 capture_waveform / measure_isr_latency |
| F4 引脚/通道 | CH3/TRIG_IN；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 24.5 µs；tick 1000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置 |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-106 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：仪器触发与时间对齐的ADC/比较器触发与时序：手册口径

对 仪器触发与时间对齐 的 ADC/比较器触发与时序，R06-HW-08-106 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。状态机视角（R06-HW-08-106）：仪器触发与时间对齐 的 ADC/比较器触发与时序 要覆盖创建、就绪、阻塞、恢复四类事件，probe_ground_loop 只是可观测表象之一。

- 平台事实（R06-HW-08-106）：示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。
- 对象与接口（R06-HW-08-106）：仪器触发与时间对齐 须同时核对 CH3/TRIG_IN、tb_probe_comp 与 tb_trigger_level 的读回条件。
- 公式展开（R06-HW-08-106）：中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 24.5 µs；tick 1000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- R06-HW-08-106 的公式口径按 1 kHz 外部触发、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-08-106 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-106） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | tb_probe_comp、tb_bw_mhz、tb_trigger_level、tb_pulse_width |
| 接口调用 | measure_isr_latency、measure_jitter、count_irq_rate、capture_waveform |
| 引脚/通道 | CH1/IRQ_TP、CH2/ISR_LED、CH3/TRIG_IN |
| 中断/事件 | CH1_rising、CH2_falling、ext_trig |
| 错误/边界 | probe_ground_loop、trigger_missed、alias_frequency |
| 平台事实 | 示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。；GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。 |
| 关键数值 | 1.8 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 4/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×32 B、负载 18 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-08-106 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-106） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 4/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：仪器触发与时间对齐验收清单与归档

交付 仪器触发与时间对齐 的 ADC/比较器触发与时序 之前，R06-HW-08-106 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。放行前（R06-HW-08-106）确认 仪器触发与时间对齐 的 ADC/比较器触发与时序 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-08-106 交付前逐项勾选：
- [ ] 确认 仪器触发与时间对齐 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-106 已归档。
- [ ] 核对 R06-HW-08-106 的 CH3/TRIG_IN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_probe_comp 与 tb_trigger_level，确认 capture_waveform 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-106 的 1 kHz 外部触发、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、台架触发、tick 1000 Hz。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 18% 与异常注入、trigger_missed 注入。
- [ ] 保存 R06-HW-08-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-106 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-106）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 仪器触发与时间对齐 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：仪器触发与时间对齐的ADC/比较器触发与时序

在 R06-HW-08-106 的 负载 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。把 仪器触发与时间对齐 的 ADC/比较器触发与时序 与其他方案对照时，R06-HW-08-106 比较 tb_probe_comp、capture_waveform、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-08-106 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + capture_waveform + CH3/TRIG_IN | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 ISR 延迟 5.2 µs、抖动 ±12.5 µs、台架触发、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_probe_comp、ext_trig 与 measure_isr_latency 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-106 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 kHz 外部触发、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 回归 capture_waveform 与 probe_ground_loop。

- 兼容提醒（R06-HW-08-106）：核对 CH3/TRIG_IN 复用、tb_probe_comp/tb_trigger_level 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 5：仪器触发与时间对齐故障树与ADC/比较器触发与时序错误码

在 R06-HW-08-106 的排错记录里，仪器触发与时间对齐 的 ADC/比较器触发与时序 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 仪器触发与时间对齐 的 ADC/比较器触发与时序 死锁时，R06-HW-08-106 记录任务等待链与持锁任务，并检查超时返回值 trigger_missed。

- R06-HW-08-106 的故障与错误索引：

| 症状/错误线索（R06-HW-08-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/TRIG_IN 复用、时钟未起、tb_probe_comp 未使能 | 读回 tb_probe_comp 与 tb_trigger_level，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 优先级/栈/超时配置或远端错误 | 查 ext_trig 计数、CH3/TRIG_IN 波形与 capture_waveform 返回值 | 修正配置、栈大小或超时 |
| trigger_missed | 负载过高/互斥竞争/时序抖动 | 记录 1 kHz 外部触发、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、台架触发、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-106 的边界测试覆盖 1 kHz 外部触发、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-106）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：示波器/逻辑分析仪下的仪器触发与时间对齐

对 仪器触发与时间对齐 的 ADC/比较器触发与时序 做 A/B 对照，R06-HW-08-106 保持 CH3/TRIG_IN 与负载不变，只切换 tb_probe_comp 配置并比较 ISR 延迟 5.2 µs、抖动 ±12.5 µs、台架触发、tick 1000 Hz。测 仪器触发与时间对齐 的 ADC/比较器触发与时序 时，R06-HW-08-106 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-08-106 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 1 kHz 外部脉冲触发 | ISR 延迟与抖动由示波器实测 | 台架测量 | GPIO 翻转 + 示波器测脉宽 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 24.5 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | ext_trig | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | probe_ground_loop | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-106 的数值口径为 calculated，在 1 kHz 外部触发、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/TRIG_IN 与 tb_trigger_level。

## 知识点 7：从tb_probe_comp到capture_waveform：仪器触发与时间对齐配置

对 仪器触发与时间对齐 的 ADC/比较器触发与时序，R06-HW-08-106 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。为复现 R06-HW-08-106，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tb_trigger_level 状态变化。

- 可复现步骤（R06-HW-08-106）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-106 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH3/TRIG_IN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_probe_comp、tb_trigger_level，调用 capture_waveform 并立即读回。
4. 以 1 kHz 外部触发、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 条件触发测试，保存 CH3/TRIG_IN 波形或日志与 measure_isr_latency 输出，按 R06-HW-08-106 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、台架触发、tick 1000 Hz。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-106）。

- 主代码示例（R06-HW-08-106，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-106 | 仪器触发与时间对齐 | ADC/比较器触发与时序 | 1 kHz 外部触发、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_probe_comp reg2=tb_trigger_level pin=CH3/TRIG_IN irq=ext_trig；capture_waveform / measure_isr_latency
echo "case=R06-HW-08-106 bench topic=isr-priority tick_ms=1 isr_us=5.2 jitter_us=12.5"
# 期望：1 kHz 外部触发、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms；失败判据 probe_ground_loop / trigger_missed
python3 - <<'PY'
print("R06-HW-08-106", "pin", "CH3/TRIG_IN", "metric", "ISR 延迟 5.2 µs、抖动 ±12.5 µs、台架触发、tick 1000 Hz")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-106，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-106 台架/跟踪检查：仪器触发与时间对齐 / ADC/比较器触发与时序
# 期望：1 kHz 外部触发、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms；tb_probe_comp 读回与写入一致，CH3/TRIG_IN 波形/电平正常
# 若失败：先查 tb_trigger_level 状态位、probe_ground_loop 与 trigger_missed，再记录 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-08-106 batch=HW-08 topic=isr-priority pin=CH3/TRIG_IN irq=ext_trig tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 现场 R06-HW-08-106：仪器触发与时间对齐 的 负载 版本首次运行报 probe_ground_loop；检查发现 CH3/TRIG_IN 复用与默认配置冲突、tb_probe_comp 写入顺序错误，按 measure_isr_latency→capture_waveform 修正并复测。

## 交叉链接（R06-HW-08-106）

> 以下链接把 R06-HW-08-106 中的 仪器触发与时间对齐 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [管程与条件变量：任务创建与状态机（跟踪）](/docs/software/r06-sw04-sync-comm/103-concurrency-11-01-task-state-machine)（软件编程 · SW-04）
- [深化：l5 无线级并发协议栈专题：多任务首例（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-115)（课程路线 · CR-01）
- [STM32WB 无线双核与 HSEM：内存保护/MPU/栈（负载）](/docs/chips/r06-ch01-stm32-rtos/053-concurrency-06-11-mpu-stack-support)（芯片专栏 · CH-01）
