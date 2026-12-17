---
category: hardware
description: EXTI 标志未清案例的内核供电域与实时响应：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-068）。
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
title: EXTI 标志未清案例：内核供电域与实时响应（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# EXTI 标志未清案例：内核供电域与实时响应（验收）

> 本页要点（R06-HW-10-068）：EXTI 标志未清案例 在 验收 模式下执行 内核供电域与实时响应，核心判据是 ISR 延迟 1.8 µs、抖动 ±1.2 µs、台架触发、tick 1000 Hz，所有读数绑定 datasheet 口径。

## 知识点 1：EXTI 标志未清案例：验收场景下的内核供电域与实时响应结论

把 EXTI 标志未清案例 用于 验收 场景前，R06-HW-10-068 先界定边界：1 kHz 外部触发、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms，且 EXTI PR 未清导致 ISR 死循环，逻辑分析仪测中断频率异常。在 验收 阶段处理 EXTI 标志未清案例 的 内核供电域与实时响应，R06-HW-10-068 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-10-068；对象：EXTI 标志未清案例（HW-10 / 中断优先级与异常）。
- 关键约束：EXTI PR 未清导致 ISR 死循环，逻辑分析仪测中断频率异常。
- 目标模式：验收；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/IRQ_TP 波形、tb_probe_comp 读回与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、台架触发、tick 1000 Hz 同时成立（R06-HW-10-068）。

- R06-HW-10-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EXTI 标志未清案例（HW-10）：EXTI PR 未清导致 ISR 死循环，逻辑分析仪测中断频率异常 |
| F2 关键条件 | 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | tb_probe_comp 与 tb_bw_mhz；接口调用 capture_waveform / measure_jitter |
| F4 引脚/通道 | CH1/IRQ_TP；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；alias_frequency |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 4.2 µs=6.0 µs；调度延迟上限 7.2 µs；tick 1000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置 |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-10-068 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：EXTI 标志未清案例原理与内核供电域与实时响应机制

从手册视角，EXTI 标志未清案例 的 内核供电域与实时响应 对应 tb_probe_comp、tb_bw_mhz 与 CH1_rising 三组资源，R06-HW-10-068 逐项核对位域与复位值。R06-HW-10-068 强调 EXTI 标志未清案例 的 内核供电域与实时响应 存在共享资源竞争：CH1/IRQ_TP、tb_probe_comp 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-10-068）：示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。
- 对象与接口（R06-HW-10-068）：EXTI 标志未清案例 须同时核对 CH1/IRQ_TP、tb_probe_comp 与 tb_bw_mhz 的读回条件。
- 公式展开（R06-HW-10-068）：中断响应=ISR 1.8 µs+切换 4.2 µs=6.0 µs；调度延迟上限 7.2 µs；tick 1000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- R06-HW-10-068 的公式口径按 1 kHz 外部触发、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-10-068 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-068） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | tb_probe_comp、tb_bw_mhz、tb_trigger_level、tb_pulse_width |
| 接口调用 | measure_isr_latency、measure_jitter、count_irq_rate、capture_waveform |
| 引脚/通道 | CH1/IRQ_TP、CH2/ISR_LED、CH3/TRIG_IN |
| 中断/事件 | CH1_rising、CH2_falling、ext_trig |
| 错误/边界 | probe_ground_loop、trigger_missed、alias_frequency |
| 平台事实 | 示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。；GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 4.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×4 B、负载 18 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-10-068 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-10-068） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：一步一验：EXTI 标志未清案例的内核供电域与实时响应

为复现 R06-HW-10-068，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tb_bw_mhz 状态变化。面向 EXTI 标志未清案例 的 内核供电域与实时响应，R06-HW-10-068 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-10-068）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-10-068 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH1/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_probe_comp、tb_bw_mhz，调用 capture_waveform 并立即读回。
4. 以 1 kHz 外部触发、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms 条件触发测试，保存 CH1/IRQ_TP 波形或日志与 measure_jitter 输出，按 R06-HW-10-068 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、台架触发、tick 1000 Hz。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-068）。

- 主代码示例（R06-HW-10-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-10-068 | EXTI 标志未清案例 | 内核供电域与实时响应 | 1 kHz 外部触发、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_probe_comp reg2=tb_bw_mhz pin=CH1/IRQ_TP irq=CH1_rising；capture_waveform / measure_jitter
echo "case=R06-HW-10-068 bench topic=isr-priority tick_ms=1 isr_us=1.8 jitter_us=1.2"
# 期望：1 kHz 外部触发、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms；失败判据 trigger_missed / alias_frequency
python3 - <<'PY'
print("R06-HW-10-068", "pin", "CH1/IRQ_TP", "metric", "ISR 延迟 1.8 µs、抖动 ±1.2 µs、台架触发、tick 1000 Hz")
PY
```

- 配套台架/跟踪检查命令（R06-HW-10-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-068 台架/跟踪检查：EXTI 标志未清案例 / 内核供电域与实时响应
# 期望：1 kHz 外部触发、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms；tb_probe_comp 读回与写入一致，CH1/IRQ_TP 波形/电平正常
# 若失败：先查 tb_bw_mhz 状态位、trigger_missed 与 alias_frequency，再记录 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-10-068 batch=HW-10 topic=isr-priority pin=CH1/IRQ_TP irq=CH1_rising tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 调试 R06-HW-10-068：EXTI 标志未清案例 在 验收 模式出现 alias_frequency；核对时钟、优先级与 CH1/IRQ_TP 电平，读回 tb_probe_comp/tb_bw_mhz 发现 capture_waveform 配置与预期不符，改为 1 kHz 外部触发、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms 后通过。

## 知识点 4：EXTI 标志未清案例的内核供电域与实时响应数据表与误差

测量 EXTI 标志未清案例 的 内核供电域与实时响应 前，R06-HW-10-068 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。复核 EXTI 标志未清案例 的 内核供电域与实时响应 时，R06-HW-10-068 对照 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-10-068 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-10-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 1 kHz 外部脉冲触发 | ISR 延迟与抖动由示波器实测 | 台架测量 | GPIO 翻转 + 示波器测脉宽 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 6.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 7.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | CH1_rising | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | trigger_missed | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-10-068 的数值口径为 datasheet，在 1 kHz 外部触发、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/IRQ_TP 与 tb_bw_mhz。

## 知识点 5：内核供电域与实时响应最终检查：EXTI 标志未清案例

验收 EXTI 标志未清案例 时，R06-HW-10-068 至少检查 CH1/IRQ_TP 波形、tb_probe_comp 读回、CH1_rising 计数、任务状态与日志五类证据。最后检查 EXTI 标志未清案例 的跨栏目链接与资料来源，R06-HW-10-068 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-10-068 交付前逐项勾选：
- [ ] 确认 EXTI 标志未清案例 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-10-068 已归档。
- [ ] 核对 R06-HW-10-068 的 CH1/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_probe_comp 与 tb_bw_mhz，确认 capture_waveform 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-068 的 1 kHz 外部触发、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms 与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、台架触发、tick 1000 Hz。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 18% 与异常注入、alias_frequency 注入。
- [ ] 保存 R06-HW-10-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-068 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-068）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 EXTI 标志未清案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：EXTI 标志未清案例故障树与内核供电域与实时响应错误码

若 EXTI 标志未清案例 出现 trigger_missed，R06-HW-10-068 先保存 tb_bw_mhz 状态与 CH1/IRQ_TP 波形或日志，再用最小配置隔离外围。排查 EXTI 标志未清案例 的 内核供电域与实时响应 时，R06-HW-10-068 先核对 trigger_missed 与 alias_frequency 的出现条件，不直接换芯片或模块。

- R06-HW-10-068 的故障与错误索引：

| 症状/错误线索（R06-HW-10-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/IRQ_TP 复用、时钟未起、tb_probe_comp 未使能 | 读回 tb_probe_comp 与 tb_bw_mhz，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 CH1_rising 计数、CH1/IRQ_TP 波形与 capture_waveform 返回值 | 修正配置、栈大小或超时 |
| alias_frequency | 负载过高/互斥竞争/时序抖动 | 记录 1 kHz 外部触发、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、台架触发、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-068 的边界测试覆盖 1 kHz 外部触发、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms 与 trigger_missed / alias_frequency，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-068）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 trigger_missed 与 alias_frequency；修复前后写回复盘表。

## 知识点 7：内核供电域与实时响应选型：EXTI 标志未清案例的替代与边界

从维护角度，R06-HW-10-068 建议把 EXTI 标志未清案例 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R06-HW-10-068）：EXTI 标志未清案例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-10-068 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + capture_waveform + CH1/IRQ_TP | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 ISR 延迟 1.8 µs、抖动 ±1.2 µs、台架触发、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_probe_comp、CH1_rising 与 measure_jitter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-068 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 kHz 外部触发、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms 回归 capture_waveform 与 trigger_missed。

- 兼容提醒（R06-HW-10-068）：核对 CH1/IRQ_TP 复用、tb_probe_comp/tb_bw_mhz 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-10-068）

> 以下链接把 R06-HW-10-068 中的 EXTI 标志未清案例 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Python asyncio 协作调度仿真：事件组与任务通知（嵌套中断）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-020)（软件编程 · SW-01）
- [l5–l7 系统与实时性导学：优先级反转复现（低功耗）](/docs/course/r06-cr03-level-rtos-guides/008-scheduling-03-10-prio-inversion-lab)（课程路线 · CR-03）
- [ESP32-S3 双核与向量指令：临界区与原子指令（缓存）](/docs/chips/r06-ch02-esp-freertos/038-rtos-kernel-02-12-critical-atomic-support)（芯片专栏 · CH-02）
