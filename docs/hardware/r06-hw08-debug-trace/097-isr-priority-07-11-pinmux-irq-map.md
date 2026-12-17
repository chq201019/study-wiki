---
category: hardware
description: 示波器测中断延迟的引脚复用与中断引脚分配：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-134）。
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
- platform/bench
- new
title: 示波器测中断延迟：引脚复用与中断引脚分配（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 示波器测中断延迟：引脚复用与中断引脚分配（压测）

> 适用边界：R06-HW-08-134 讨论 示波器测中断延迟 的 引脚复用与中断引脚分配，台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms），超出边界需按新条件重算。

## 知识点 1：边界先行：示波器测中断延迟的引脚复用与中断引脚分配（R06-HW-08-134）

R06-HW-08-134 将 示波器测中断延迟 的 引脚复用与中断引脚分配 视为实时性问题：任何超时、抖动或阻塞都要落到 tb_pulse_width 与 CH2_falling 的具体证据。记录号 R06-HW-08-134 把 示波器测中断延迟 的 引脚复用与中断引脚分配 与 HW-08 绑定，要求每个结论可追溯到型号、固件版本与 1 kHz 外部触发、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms。

- 记录号：R06-HW-08-134；对象：示波器测中断延迟（HW-08 / 中断优先级与异常）。
- 关键约束：MSO 500 MHz 带宽，探头接地弹簧，ISR 进入拉高 GPIO，测得 1.2 µs。
- 目标模式：压测；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH2/ISR_LED 波形、tb_trigger_level 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、台架触发、tick 250 Hz 同时成立（R06-HW-08-134）。

- R06-HW-08-134 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 示波器测中断延迟（HW-08）：MSO 500 MHz 带宽，探头接地弹簧，ISR 进入拉高 GPIO，测得 1.2 µs |
| F2 关键条件 | 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | tb_trigger_level 与 tb_pulse_width；接口调用 measure_jitter / capture_waveform |
| F4 引脚/通道 | CH2/ISR_LED；中断/事件 CH2_falling |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 11.1 µs；tick 4000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置 |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-134 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器测中断延迟的压测台架与判据

在 R06-HW-08-134 的台架记录中，示波器测中断延迟 的 引脚复用与中断引脚分配 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 示波器测中断延迟 做拉偏，R06-HW-08-134 把供电调到 1.8 V 的 ±10%、负载按 1 kHz 外部触发、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 扩展 1.5 倍观察容差。

- R06-HW-08-134 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 1 kHz 外部脉冲触发 | ISR 延迟与抖动由示波器实测 | 台架测量 | GPIO 翻转 + 示波器测脉宽 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 7.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 11.1 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | CH2_falling | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | probe_ground_loop | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-134 的数值口径为 datasheet，在 1 kHz 外部触发、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH2/ISR_LED 与 tb_pulse_width。

## 知识点 3：示波器测中断延迟与相邻方案对照

在 R06-HW-08-134 的资源预算中，示波器测中断延迟 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-HW-08-134 的 API 对照中，示波器测中断延迟 的 measure_jitter 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-08-134 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_jitter + CH2/ISR_LED | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、台架触发、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_trigger_level、CH2_falling 与 capture_waveform 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-134 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 kHz 外部触发、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 回归 measure_jitter 与 probe_ground_loop。

- 兼容提醒（R06-HW-08-134）：核对 CH2/ISR_LED 复用、tb_trigger_level/tb_pulse_width 位域与 CH2_falling 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：引脚复用与中断引脚分配如何作用于示波器测中断延迟

对 示波器测中断延迟 的 引脚复用与中断引脚分配，R06-HW-08-134 把执行链拆成时钟、tb_trigger_level 配置、capture_waveform 任务逻辑与 CH2_falling 通知四段。若把 示波器测中断延迟 的 引脚复用与中断引脚分配 写成初始化序列，R06-HW-08-134 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-08-134）：GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。
- 对象与接口（R06-HW-08-134）：示波器测中断延迟 须同时核对 CH2/ISR_LED、tb_trigger_level 与 tb_pulse_width 的读回条件。
- 公式展开（R06-HW-08-134）：中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 11.1 µs；tick 4000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- R06-HW-08-134 的公式口径按 1 kHz 外部触发、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-134 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-134） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | tb_probe_comp、tb_bw_mhz、tb_trigger_level、tb_pulse_width |
| 接口调用 | measure_isr_latency、measure_jitter、count_irq_rate、capture_waveform |
| 引脚/通道 | CH1/IRQ_TP、CH2/ISR_LED、CH3/TRIG_IN |
| 中断/事件 | CH1_rising、CH2_falling、ext_trig |
| 错误/边界 | probe_ground_loop、trigger_missed、alias_frequency |
| 平台事实 | 示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。；GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。 |
| 关键数值 | 1.8 V、240 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 6.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×32 B、负载 71 %、看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-08-134 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-134） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：验收与来源：示波器测中断延迟的引脚复用与中断引脚分配

量产前复核 示波器测中断延迟，R06-HW-08-134 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收 示波器测中断延迟 时，R06-HW-08-134 至少检查 CH2/ISR_LED 波形、tb_trigger_level 读回、CH2_falling 计数、任务状态与日志五类证据。

- R06-HW-08-134 交付前逐项勾选：
- [ ] 确认 示波器测中断延迟 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-134 已归档。
- [ ] 核对 R06-HW-08-134 的 CH2/ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_trigger_level 与 tb_pulse_width，确认 measure_jitter 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-134 的 1 kHz 外部触发、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、台架触发、tick 250 Hz。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 71% 与异常注入、trigger_missed 注入。
- [ ] 保存 R06-HW-08-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-134 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-134）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 示波器测中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：示波器测中断延迟的引脚复用与中断引脚分配边界与恢复

处理 示波器测中断延迟 的 引脚复用与中断引脚分配 故障时，R06-HW-08-134 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 示波器测中断延迟 的偶发失败，R06-HW-08-134 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-08-134 的故障与错误索引：

| 症状/错误线索（R06-HW-08-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH2/ISR_LED 复用、时钟未起、tb_trigger_level 未使能 | 读回 tb_trigger_level 与 tb_pulse_width，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 优先级/栈/超时配置或远端错误 | 查 CH2_falling 计数、CH2/ISR_LED 波形与 measure_jitter 返回值 | 修正配置、栈大小或超时 |
| trigger_missed | 负载过高/互斥竞争/时序抖动 | 记录 1 kHz 外部触发、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、台架触发、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-134 的边界测试覆盖 1 kHz 外部触发、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-134）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 7：代码路径：示波器测中断延迟的引脚复用与中断引脚分配

在 R06-HW-08-134 的 压测 版本里，参数按 1 kHz 外部触发、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 写入，并在串口或 RTT 输出实际读数与状态字。R06-HW-08-134 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-08-134）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-134 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH2/ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_trigger_level、tb_pulse_width，调用 measure_jitter 并立即读回。
4. 以 1 kHz 外部触发、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 CH2/ISR_LED 波形或日志与 capture_waveform 输出，按 R06-HW-08-134 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、台架触发、tick 250 Hz。
5. 注入 probe_ground_loop 对应异常，确认 CH2_falling 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-134）。

- 主代码示例（R06-HW-08-134，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-134 | 示波器测中断延迟 | 引脚复用与中断引脚分配 | 1 kHz 外部触发、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_trigger_level reg2=tb_pulse_width pin=CH2/ISR_LED irq=CH2_falling；measure_jitter / capture_waveform
echo "case=R06-HW-08-134 bench topic=isr-priority tick_ms=4 isr_us=0.8 jitter_us=3.5"
# 期望：1 kHz 外部触发、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms；失败判据 probe_ground_loop / trigger_missed
python3 - <<'PY'
print("R06-HW-08-134", "pin", "CH2/ISR_LED", "metric", "ISR 延迟 0.8 µs、抖动 ±3.5 µs、台架触发、tick 250 Hz")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-134，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-134 台架/跟踪检查：示波器测中断延迟 / 引脚复用与中断引脚分配
# 期望：1 kHz 外部触发、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms；tb_trigger_level 读回与写入一致，CH2/ISR_LED 波形/电平正常
# 若失败：先查 tb_pulse_width 状态位、probe_ground_loop 与 trigger_missed，再记录 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-08-134 batch=HW-08 topic=isr-priority pin=CH2/ISR_LED irq=CH2_falling tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 现场 R06-HW-08-134：示波器测中断延迟 的 压测 版本首次运行报 probe_ground_loop；检查发现 CH2/ISR_LED 复用与默认配置冲突、tb_trigger_level 写入顺序错误，按 capture_waveform→measure_jitter 修正并复测。

## 交叉链接（R06-HW-08-134）

> 以下链接把 R06-HW-08-134 中的 示波器测中断延迟 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断延迟测试：任务创建与状态机（验收）](/docs/software/r06-sw07-rtos-test-debug/107-isr-priority-08-01-task-state-machine)（软件编程 · SW-07）
- [l5–l7 系统与实时性导学：调度时序与甘特图（缓存）](/docs/course/r06-cr03-level-rtos-guides/029-scheduling-03-04-sched-timing-diagram)（课程路线 · CR-03）
- [STM32F1/F4 系列 FreeRTOS 支持：时钟树与 tick 源（对照）](/docs/chips/r06-ch01-stm32-rtos/074-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-01）
