---
category: hardware
description: EXTI 标志未清案例的实时测量测试点与探头：面向 HW-10 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-020）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-10
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/trace
- trace
- topic/interrupt
- interrupt
- platform/bench
- new
title: EXTI 标志未清案例：实时测量测试点与探头（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# EXTI 标志未清案例：实时测量测试点与探头（负载）

> 一句话结论：固定 EXTI 标志未清案例 的时钟与优先级，再谈 实时测量测试点与探头；R06-HW-10-020 给出配置、测量与回归步骤。

## 知识点 1：实时测量测试点与探头落点：EXTI 标志未清案例判定口径

把 EXTI 标志未清案例 用于 负载 场景前，R06-HW-10-020 先界定边界：1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms，且 EXTI PR 未清导致 ISR 死循环，逻辑分析仪测中断频率异常。记录号 R06-HW-10-020 把 EXTI 标志未清案例 的 实时测量测试点与探头 与 HW-10 绑定，要求每个结论可追溯到型号、固件版本与 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms。

- 记录号：R06-HW-10-020；对象：EXTI 标志未清案例（HW-10 / 中断优先级与异常）。
- 关键约束：EXTI PR 未清导致 ISR 死循环，逻辑分析仪测中断频率异常。
- 目标模式：负载；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/TRIG_IN 波形、tb_probe_comp 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、台架触发、tick 250 Hz 同时成立（R06-HW-10-020）。

- R06-HW-10-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EXTI 标志未清案例（HW-10）：EXTI PR 未清导致 ISR 死循环，逻辑分析仪测中断频率异常 |
| F2 关键条件 | 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | tb_probe_comp 与 tb_trigger_level；接口调用 measure_isr_latency / measure_jitter |
| F4 引脚/通道 | CH3/TRIG_IN；中断/事件 CH2_falling |
| F5 异常与边界 | alias_frequency；probe_ground_loop |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 2.8 µs=4.6 µs；调度延迟上限 8.1 µs；tick 4000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置 |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-10-020 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：EXTI 标志未清案例的实时测量测试点与探头

对 EXTI 标志未清案例 的延迟测试，R06-HW-10-020 以 ISR 延迟 1.8 µs、抖动 ±3.5 µs、台架触发、tick 250 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-HW-10-020 的复核表里，EXTI 标志未清案例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-10-020 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-10-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 1 kHz 外部脉冲触发 | ISR 延迟与抖动由示波器实测 | 台架测量 | GPIO 翻转 + 示波器测脉宽 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 4.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 8.1 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | CH2_falling | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | alias_frequency | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-10-020 的数值口径为 calculated，在 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/TRIG_IN 与 tb_trigger_level。

## 知识点 3：EXTI 标志未清案例故障树与实时测量测试点与探头错误码

如果 EXTI 标志未清案例 在低功耗唤醒后失效，R06-HW-10-020 检查 tb_probe_comp 是否掉电复位、时钟是否稳定与 CH3/TRIG_IN 电平。对 EXTI 标志未清案例 的 实时测量测试点与探头 看门狗复位，R06-HW-10-020 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-10-020 的故障与错误索引：

| 症状/错误线索（R06-HW-10-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/TRIG_IN 复用、时钟未起、tb_probe_comp 未使能 | 读回 tb_probe_comp 与 tb_trigger_level，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| alias_frequency | 优先级/栈/超时配置或远端错误 | 查 CH2_falling 计数、CH3/TRIG_IN 波形与 measure_isr_latency 返回值 | 修正配置、栈大小或超时 |
| probe_ground_loop | 负载过高/互斥竞争/时序抖动 | 记录 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、台架触发、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-020 的边界测试覆盖 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与 alias_frequency / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-020）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 alias_frequency 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 4：移植视角：实时测量测试点与探头的另一种实现

从维护角度，R06-HW-10-020 建议把 EXTI 标志未清案例 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R06-HW-10-020）：EXTI 标志未清案例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-10-020 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_isr_latency + CH3/TRIG_IN | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、台架触发、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_probe_comp、CH2_falling 与 measure_jitter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-020 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 回归 measure_isr_latency 与 alias_frequency。

- 兼容提醒（R06-HW-10-020）：核对 CH3/TRIG_IN 复用、tb_probe_comp/tb_trigger_level 位域与 CH2_falling 语义，升级后按同一组用例重跑。

## 知识点 5：EXTI 标志未清案例的实时测量测试点与探头归档与下一步

验收 EXTI 标志未清案例 时，R06-HW-10-020 至少检查 CH3/TRIG_IN 波形、tb_probe_comp 读回、CH2_falling 计数、任务状态与日志五类证据。在 R06-HW-10-020 的最终归档中，EXTI 标志未清案例 的 实时测量测试点与探头 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-10-020 交付前逐项勾选：
- [ ] 确认 EXTI 标志未清案例 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-10-020 已归档。
- [ ] 核对 R06-HW-10-020 的 CH3/TRIG_IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_probe_comp 与 tb_trigger_level，确认 measure_isr_latency 调用成功且无 alias_frequency。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-020 的 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、台架触发、tick 250 Hz。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 18% 与异常注入、probe_ground_loop 注入。
- [ ] 保存 R06-HW-10-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-020）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 EXTI 标志未清案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：实时测量测试点与探头如何作用于EXTI 标志未清案例

在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 上配置 EXTI 标志未清案例，R06-HW-10-020 先经 measure_isr_latency 初始化，再读回 tb_probe_comp 确认时钟与优先级设置生效。R06-HW-10-020 给出的 EXTI 标志未清案例 关键条件是 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-10-020）：示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。
- 对象与接口（R06-HW-10-020）：EXTI 标志未清案例 须同时核对 CH3/TRIG_IN、tb_probe_comp 与 tb_trigger_level 的读回条件。
- 公式展开（R06-HW-10-020）：中断响应=ISR 1.8 µs+切换 2.8 µs=4.6 µs；调度延迟上限 8.1 µs；tick 4000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- R06-HW-10-020 的公式口径按 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-10-020 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-020） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | tb_probe_comp、tb_bw_mhz、tb_trigger_level、tb_pulse_width |
| 接口调用 | measure_isr_latency、measure_jitter、count_irq_rate、capture_waveform |
| 引脚/通道 | CH1/IRQ_TP、CH2/ISR_LED、CH3/TRIG_IN |
| 中断/事件 | CH1_rising、CH2_falling、ext_trig |
| 错误/边界 | probe_ground_loop、trigger_missed、alias_frequency |
| 平台事实 | 示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。；GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。 |
| 关键数值 | 5.0 V、24 MHz、tick 250 Hz（4000 µs）、优先级 24/31、栈 128 words（512 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 2.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×8 B、负载 18 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-10-020 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-10-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 24/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：一步一验：EXTI 标志未清案例的实时测量测试点与探头

为避免把配置错误误判为硬件故障，R06-HW-10-020 先用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 检查时钟、复位与引脚复用，再看 CH3/TRIG_IN 波形。若 EXTI 标志未清案例 的 实时测量测试点与探头 涉及临界区，R06-HW-10-020 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-HW-10-020）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-10-020 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH3/TRIG_IN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_probe_comp、tb_trigger_level，调用 measure_isr_latency 并立即读回。
4. 以 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 CH3/TRIG_IN 波形或日志与 measure_jitter 输出，按 R06-HW-10-020 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、台架触发、tick 250 Hz。
5. 注入 alias_frequency 对应异常，确认 CH2_falling 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-020）。

- 主代码示例（R06-HW-10-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-10-020 | EXTI 标志未清案例 | 实时测量测试点与探头 | 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_probe_comp reg2=tb_trigger_level pin=CH3/TRIG_IN irq=CH2_falling；measure_isr_latency / measure_jitter
echo "case=R06-HW-10-020 bench topic=isr-priority tick_ms=4 isr_us=1.8 jitter_us=3.5"
# 期望：1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms；失败判据 alias_frequency / probe_ground_loop
python3 - <<'PY'
print("R06-HW-10-020", "pin", "CH3/TRIG_IN", "metric", "ISR 延迟 1.8 µs、抖动 ±3.5 µs、台架触发、tick 250 Hz")
PY
```

- 配套台架/跟踪检查命令（R06-HW-10-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-020 台架/跟踪检查：EXTI 标志未清案例 / 实时测量测试点与探头
# 期望：1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms；tb_probe_comp 读回与写入一致，CH3/TRIG_IN 波形/电平正常
# 若失败：先查 tb_trigger_level 状态位、alias_frequency 与 probe_ground_loop，再记录 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-10-020 batch=HW-10 topic=isr-priority pin=CH3/TRIG_IN irq=CH2_falling tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 案例 R06-HW-10-020：负载 验证中 EXTI 标志未清案例 触发“alias_frequency”；现场先量 5.0 V 与 CH3/TRIG_IN，再用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 观察 CH2_falling 与日志，读回 tb_probe_comp 发现配置位未生效，修正后恢复 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms。

## 交叉链接（R06-HW-10-020）

> 以下链接把 R06-HW-10-020 中的 EXTI 标志未清案例 与 实时测量测试点与探头 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [单元测试 mock HAL：ISR 延后处理与中断下半部](/docs/software/r06-sw07-rtos-test-debug/089-rtos-14-10-isr-deferred-work)（软件编程 · SW-07）
- [深化：l5 无线阶段：导学与第一课（对照）](/docs/course/cr-01-deepen/215-shenhua-obj06-asp31)（课程路线 · CR-01）
- [深化：STM32WB 无线双核与 HSEM：内核与中断控制器实例（栈分析）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-043)（芯片专栏 · CH-01）
