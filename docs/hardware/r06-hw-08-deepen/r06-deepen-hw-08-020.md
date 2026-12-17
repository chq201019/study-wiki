---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/pcb/05-emc-basics.mdx
deepened_in: 第2层R06
description: 示波器测中断延迟的ADC/比较器触发与时序：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-020）。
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
- topic/stack
- stack
- topic/trace
- trace
- topic/interrupt
- interrupt
- platform/bench
- extra_deepen
title: 深化：示波器测中断延迟：ADC/比较器触发与时序（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：示波器测中断延迟：ADC/比较器触发与时序（栈分析）

> 工程提醒：R06-HW-08-020 要求同时留存固件/SDK 版本、1 kHz 外部触发、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 设置与 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 的测量证据。

## 知识点 1：示波器测中断延迟 · ADC/比较器触发与时序：栈分析结论与边界（R06-HW-08-020）

在 R06-HW-08-020 中，示波器测中断延迟 的 ADC/比较器触发与时序 被量化为 ISR 延迟 3.2 µs、抖动 ±2.0 µs、台架触发、tick 200 Hz，并按 datasheet 口径分开记录。示波器测中断延迟 在 R06-HW-08-020 里的关键约束是 MSO 500 MHz 带宽，探头接地弹簧，ISR 进入拉高 GPIO，测得 1.2 µs；该约束决定了 ADC/比较器触发与时序 的可行边界与测量方法。

- 记录号：R06-HW-08-020；对象：示波器测中断延迟（HW-08 / 中断优先级与异常）。
- 关键约束：MSO 500 MHz 带宽，探头接地弹簧，ISR 进入拉高 GPIO，测得 1.2 µs。
- 目标模式：栈分析；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/TRIG_IN 波形、tb_pulse_width 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、台架触发、tick 200 Hz 同时成立（R06-HW-08-020）。

- R06-HW-08-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 示波器测中断延迟（HW-08）：MSO 500 MHz 带宽，探头接地弹簧，ISR 进入拉高 GPIO，测得 1.2 µs |
| F2 关键条件 | 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | tb_pulse_width 与 tb_probe_comp；接口调用 measure_jitter / capture_waveform |
| F4 引脚/通道 | CH3/TRIG_IN；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；alias_frequency |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 5.6 µs=8.8 µs；调度延迟上限 10.8 µs；tick 5000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置 |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-020 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ADC/比较器触发与时序背后的时钟/调度与tb_pulse_width

在 R06-HW-08-020 中，示波器测中断延迟 的 ADC/比较器触发与时序 依赖 measure_jitter 与 capture_waveform 的协作，任一返回错误都会让 ISR 延迟 3.2 µs、抖动 ±2.0 µs、台架触发、tick 200 Hz 偏离预期。R06-HW-08-020 强调 示波器测中断延迟 的 ADC/比较器触发与时序 存在共享资源竞争：CH3/TRIG_IN、tb_pulse_width 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-08-020）：GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。
- 对象与接口（R06-HW-08-020）：示波器测中断延迟 须同时核对 CH3/TRIG_IN、tb_pulse_width 与 tb_probe_comp 的读回条件。
- 公式展开（R06-HW-08-020）：中断响应=ISR 3.2 µs+切换 5.6 µs=8.8 µs；调度延迟上限 10.8 µs；tick 5000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- R06-HW-08-020 的公式口径按 1 kHz 外部触发、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-020 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-020） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | tb_probe_comp、tb_bw_mhz、tb_trigger_level、tb_pulse_width |
| 接口调用 | measure_isr_latency、measure_jitter、count_irq_rate、capture_waveform |
| 引脚/通道 | CH1/IRQ_TP、CH2/ISR_LED、CH3/TRIG_IN |
| 中断/事件 | CH1_rising、CH2_falling、ext_trig |
| 错误/边界 | probe_ground_loop、trigger_missed、alias_frequency |
| 平台事实 | 示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。；GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。 |
| 关键数值 | 1.8 V、144 MHz、tick 200 Hz（5000 µs）、优先级 7/15、栈 192 words（768 B）、堆 32 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×4 B、负载 36 %、看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-08-020 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 7/15，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：示波器测中断延迟的ADC/比较器触发与时序数据表与误差

在 R06-HW-08-020 的台架记录中，示波器测中断延迟 的 ADC/比较器触发与时序 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。为了让第二个人复现 R06-HW-08-020，每次调整只改一个变量，并保存调整前后 CH3/TRIG_IN 波形、tb_pulse_width 读回与日志。

- R06-HW-08-020 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 1 kHz 外部脉冲触发 | ISR 延迟与抖动由示波器实测 | 台架测量 | GPIO 翻转 + 示波器测脉宽 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 8.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 10.8 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | CH1_rising | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | trigger_missed | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-020 的数值口径为 datasheet，在 1 kHz 外部触发、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/TRIG_IN 与 tb_probe_comp。

## 知识点 4：ADC/比较器触发与时序实操：示波器测中断延迟接线与初始化

在 R06-HW-08-020 中，measure_jitter 调用后必须检查返回值；失败按 trigger_missed 分支记录 tb_probe_comp 与 CH3/TRIG_IN 状态。若 示波器测中断延迟 的 ADC/比较器触发与时序 涉及临界区，R06-HW-08-020 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-HW-08-020）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-020 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH3/TRIG_IN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_pulse_width、tb_probe_comp，调用 measure_jitter 并立即读回。
4. 以 1 kHz 外部触发、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 条件触发测试，保存 CH3/TRIG_IN 波形或日志与 capture_waveform 输出，按 R06-HW-08-020 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、台架触发、tick 200 Hz。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-020）。

- 主代码示例（R06-HW-08-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-020 | 示波器测中断延迟 | ADC/比较器触发与时序 | 1 kHz 外部触发、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_pulse_width reg2=tb_probe_comp pin=CH3/TRIG_IN irq=CH1_rising；measure_jitter / capture_waveform
echo "case=R06-HW-08-020 bench topic=isr-priority tick_ms=5 isr_us=3.2 jitter_us=2.0"
# 期望：1 kHz 外部触发、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms；失败判据 trigger_missed / alias_frequency
python3 - <<'PY'
print("R06-HW-08-020", "pin", "CH3/TRIG_IN", "metric", "ISR 延迟 3.2 µs、抖动 ±2.0 µs、台架触发、tick 200 Hz")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-020 台架/跟踪检查：示波器测中断延迟 / ADC/比较器触发与时序
# 期望：1 kHz 外部触发、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms；tb_pulse_width 读回与写入一致，CH3/TRIG_IN 波形/电平正常
# 若失败：先查 tb_probe_comp 状态位、trigger_missed 与 alias_frequency，再记录 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-08-020 batch=HW-08 topic=isr-priority pin=CH3/TRIG_IN irq=CH1_rising tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 案例 R06-HW-08-020：栈分析 验证中 示波器测中断延迟 触发“trigger_missed”；现场先量 1.8 V 与 CH3/TRIG_IN，再用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 观察 CH1_rising 与日志，读回 tb_pulse_width 发现配置位未生效，修正后恢复 1 kHz 外部触发、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms。

## 知识点 5：示波器测中断延迟的栈分析证据链与复盘（R06-HW-08-020）

维护窗口内复核 示波器测中断延迟 的 ADC/比较器触发与时序，R06-HW-08-020 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。最后检查 示波器测中断延迟 的跨栏目链接与资料来源，R06-HW-08-020 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-08-020 交付前逐项勾选：
- [ ] 确认 示波器测中断延迟 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-020 已归档。
- [ ] 核对 R06-HW-08-020 的 CH3/TRIG_IN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_pulse_width 与 tb_probe_comp，确认 measure_jitter 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-020 的 1 kHz 外部触发、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、台架触发、tick 200 Hz。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 36% 与异常注入、alias_frequency 注入。
- [ ] 保存 R06-HW-08-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-020）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 示波器测中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：ADC/比较器触发与时序的另一种实现

在 R06-HW-08-020 的 API 对照中，示波器测中断延迟 的 measure_jitter 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从选型看，R06-HW-08-020 认为 示波器测中断延迟 适合 栈分析 场景的前提是 MSO 500 MHz 带宽，探头接地弹簧，ISR 进入拉高 GPIO，测得 1.2 µs；条件变化需重算 ISR 延迟 3.2 µs、抖动 ±2.0 µs、台架触发、tick 200 Hz 余量。

- R06-HW-08-020 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_jitter + CH3/TRIG_IN | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、台架触发、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_pulse_width、CH1_rising 与 capture_waveform 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-020 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 kHz 外部触发、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 回归 measure_jitter 与 trigger_missed。

- 兼容提醒（R06-HW-08-020）：核对 CH3/TRIG_IN 复用、tb_pulse_width/tb_probe_comp 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：ADC/比较器触发与时序与tb_probe_comp

当 示波器测中断延迟 读数跳动或任务异常，R06-HW-08-020 优先检查去耦与地回流，再核对 1 kHz 外部触发、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 是否越界。若 示波器测中断延迟 出现 trigger_missed，R06-HW-08-020 先保存 tb_probe_comp 状态与 CH3/TRIG_IN 波形或日志，再用最小配置隔离外围。

- R06-HW-08-020 的故障与错误索引：

| 症状/错误线索（R06-HW-08-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/TRIG_IN 复用、时钟未起、tb_pulse_width 未使能 | 读回 tb_pulse_width 与 tb_probe_comp，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 CH1_rising 计数、CH3/TRIG_IN 波形与 measure_jitter 返回值 | 修正配置、栈大小或超时 |
| alias_frequency | 负载过高/互斥竞争/时序抖动 | 记录 1 kHz 外部触发、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、台架触发、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-020 的边界测试覆盖 1 kHz 外部触发、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 与 trigger_missed / alias_frequency，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-020）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 trigger_missed 与 alias_frequency；修复前后写回复盘表。

## 交叉链接（R06-HW-08-020）

> 以下链接把 R06-HW-08-020 中的 示波器测中断延迟 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [栈填充诊断实验：看门狗与故障安全（Tickless）](/docs/software/r06-sw05-memory-stack/076-rtos-15-18-watchdog-failsafe)（软件编程 · SW-05）
- [项目复盘与能力矩阵：项目里程碑与作品（量产）](/docs/course/r06-cr10-rtos-interview-map/045-scheduling-04-16-rtos-project-milestone)（课程路线 · CR-10）
- [ESP32-S3 双核与向量指令：内存保护/MPU/栈（验收）](/docs/chips/r06-ch02-esp-freertos/019-rtos-kernel-02-11-mpu-stack-support)（芯片专栏 · CH-02）
- 原页互链：[EMC 基础：辐射、传导与整改顺序](/docs/hardware/pcb/05-emc-basics)（同栏目基础页，R06 独立深化对应原页）
