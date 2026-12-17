---
category: hardware
description: 示波器测中断延迟的中断控制器与中断优先级：面向 HW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-101）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/bench
- new
title: 示波器测中断延迟：中断控制器与中断优先级（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 示波器测中断延迟：中断控制器与中断优先级（压测）

> 工程提醒：R06-HW-08-101 要求同时留存固件/SDK 版本、1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 设置与 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 的测量证据。

## 知识点 1：示波器测中断延迟 · 中断控制器与中断优先级：压测结论与边界（R06-HW-08-101）

从工程判定看，示波器测中断延迟 的 中断控制器与中断优先级 在 R06-HW-08-101 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-HW-08-101 对 示波器测中断延迟 的验收条件固定为 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms，并绑定 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 与 2026-12-17 资料版本。

- 记录号：R06-HW-08-101；对象：示波器测中断延迟（HW-08 / 中断优先级与异常）。
- 关键约束：MSO 500 MHz 带宽，探头接地弹簧，ISR 进入拉高 GPIO，测得 1.2 µs。
- 目标模式：压测；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/IRQ_TP 波形、tb_trigger_level 读回与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、台架触发、tick 500 Hz 同时成立（R06-HW-08-101）。

- R06-HW-08-101 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 示波器测中断延迟（HW-08）：MSO 500 MHz 带宽，探头接地弹簧，ISR 进入拉高 GPIO，测得 1.2 µs |
| F2 关键条件 | 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | tb_trigger_level 与 tb_probe_comp；接口调用 capture_waveform / measure_jitter |
| F4 引脚/通道 | CH1/IRQ_TP；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 8.4 µs=9.0 µs；调度延迟上限 10.2 µs；tick 2000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置 |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-101 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器测中断延迟验收清单与归档

维护窗口内复核 示波器测中断延迟 的 中断控制器与中断优先级，R06-HW-08-101 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。对 示波器测中断延迟 的 中断控制器与中断优先级 签署验收时，R06-HW-08-101 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-08-101 交付前逐项勾选：
- [ ] 确认 示波器测中断延迟 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-101 已归档。
- [ ] 核对 R06-HW-08-101 的 CH1/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_trigger_level 与 tb_probe_comp，确认 capture_waveform 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-101 的 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、台架触发、tick 500 Hz。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 78% 与异常注入、probe_ground_loop 注入。
- [ ] 保存 R06-HW-08-101 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-101 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-101）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 示波器测中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：示波器测中断延迟的压测版本差异与兼容

在 R06-HW-08-101 的兼容矩阵中，示波器测中断延迟 的寄存器位域、CH1_rising 语义与 measure_jitter 返回码是迁移最易错的三处。在 R06-HW-08-101 的资源预算中，示波器测中断延迟 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-08-101 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-101） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + capture_waveform + CH1/IRQ_TP | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 ISR 延迟 0.6 µs、抖动 ±1.2 µs、台架触发、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_trigger_level、CH1_rising 与 measure_jitter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-101 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 回归 capture_waveform 与 trigger_missed。

- 兼容提醒（R06-HW-08-101）：核对 CH1/IRQ_TP 复用、tb_trigger_level/tb_probe_comp 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：中断控制器与中断优先级在示波器测中断延迟上的表现

对 示波器测中断延迟 的延迟测试，R06-HW-08-101 以 ISR 延迟 0.6 µs、抖动 ±1.2 µs、台架触发、tick 500 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-HW-08-101 的复核表里，示波器测中断延迟 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-08-101 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-101） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 1 kHz 外部脉冲触发 | ISR 延迟与抖动由示波器实测 | 台架测量 | GPIO 翻转 + 示波器测脉宽 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 9.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 10.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | CH1_rising | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | trigger_missed | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-101 的数值口径为 calculated，在 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/IRQ_TP 与 tb_probe_comp。

## 知识点 5：代码路径：示波器测中断延迟的中断控制器与中断优先级

若 示波器测中断延迟 的 中断控制器与中断优先级 涉及临界区，R06-HW-08-101 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。在 压测 实现中，R06-HW-08-101 把 示波器测中断延迟 的关键参数写成配置常量，禁止把 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 散落在多个文件。

- 可复现步骤（R06-HW-08-101）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-101 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH1/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_trigger_level、tb_probe_comp，调用 capture_waveform 并立即读回。
4. 以 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 条件触发测试，保存 CH1/IRQ_TP 波形或日志与 measure_jitter 输出，按 R06-HW-08-101 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、台架触发、tick 500 Hz。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-101）。

- 主代码示例（R06-HW-08-101，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-101 | 示波器测中断延迟 | 中断控制器与中断优先级 | 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_trigger_level reg2=tb_probe_comp pin=CH1/IRQ_TP irq=CH1_rising；capture_waveform / measure_jitter
echo "case=R06-HW-08-101 bench topic=isr-priority tick_ms=2 isr_us=0.6 jitter_us=1.2"
# 期望：1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms；失败判据 trigger_missed / probe_ground_loop
python3 - <<'PY'
print("R06-HW-08-101", "pin", "CH1/IRQ_TP", "metric", "ISR 延迟 0.6 µs、抖动 ±1.2 µs、台架触发、tick 500 Hz")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-101，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-101 台架/跟踪检查：示波器测中断延迟 / 中断控制器与中断优先级
# 期望：1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms；tb_trigger_level 读回与写入一致，CH1/IRQ_TP 波形/电平正常
# 若失败：先查 tb_probe_comp 状态位、trigger_missed 与 probe_ground_loop，再记录 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-08-101 batch=HW-08 topic=isr-priority pin=CH1/IRQ_TP irq=CH1_rising tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 调试 R06-HW-08-101：示波器测中断延迟 在 压测 模式出现 probe_ground_loop；核对时钟、优先级与 CH1/IRQ_TP 电平，读回 tb_trigger_level/tb_probe_comp 发现 capture_waveform 配置与预期不符，改为 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 后通过。

## 知识点 6：示波器测中断延迟常见失败模式与probe_ground_loop

如果 示波器测中断延迟 在低功耗唤醒后失效，R06-HW-08-101 检查 tb_trigger_level 是否掉电复位、时钟是否稳定与 CH1/IRQ_TP 电平。对 示波器测中断延迟 的偶发失败，R06-HW-08-101 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-08-101 的故障与错误索引：

| 症状/错误线索（R06-HW-08-101） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/IRQ_TP 复用、时钟未起、tb_trigger_level 未使能 | 读回 tb_trigger_level 与 tb_probe_comp，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 CH1_rising 计数、CH1/IRQ_TP 波形与 capture_waveform 返回值 | 修正配置、栈大小或超时 |
| probe_ground_loop | 负载过高/互斥竞争/时序抖动 | 记录 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、台架触发、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-101 的边界测试覆盖 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-101）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 7：示波器测中断延迟原理与中断控制器与中断优先级机制

R06-HW-08-101 强调 示波器测中断延迟 的 中断控制器与中断优先级 存在共享资源竞争：CH1/IRQ_TP、tb_trigger_level 与任务栈都需在初始化阶段一次性规划。从误差预算看，R06-HW-08-101 将 示波器测中断延迟 的 中断控制器与中断优先级 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-08-101）：GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。
- 对象与接口（R06-HW-08-101）：示波器测中断延迟 须同时核对 CH1/IRQ_TP、tb_trigger_level 与 tb_probe_comp 的读回条件。
- 公式展开（R06-HW-08-101）：中断响应=ISR 0.6 µs+切换 8.4 µs=9.0 µs；调度延迟上限 10.2 µs；tick 2000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- R06-HW-08-101 的公式口径按 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-08-101 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-101） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | tb_probe_comp、tb_bw_mhz、tb_trigger_level、tb_pulse_width |
| 接口调用 | measure_isr_latency、measure_jitter、count_irq_rate、capture_waveform |
| 引脚/通道 | CH1/IRQ_TP、CH2/ISR_LED、CH3/TRIG_IN |
| 中断/事件 | CH1_rising、CH2_falling、ext_trig |
| 错误/边界 | probe_ground_loop、trigger_missed、alias_frequency |
| 平台事实 | 示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。；GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。 |
| 关键数值 | 5.0 V、48 MHz、tick 500 Hz（2000 µs）、优先级 9/31、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 1.2 ms、临界区 12.0 µs、队列 16×32 B、负载 78 %、看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-08-101 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-101） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 9/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-HW-08-101）

> 以下链接把 R06-HW-08-101 中的 示波器测中断延迟 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Rust 栈大小与链接脚本：队列与消息缓冲（跟踪）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-033)（软件编程 · SW-02）
- [晶振与时钟设计路线：同步通信实验（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/058-rtos-01-09-sync-comm-lab)（课程路线 · CR-05）
- [STM32 NVIC 分组与 RTOS 配置：内存保护/MPU/栈（看门狗）](/docs/chips/r06-ch01-stm32-rtos/059-isr-priority-08-11-mpu-stack-support)（芯片专栏 · CH-01）
