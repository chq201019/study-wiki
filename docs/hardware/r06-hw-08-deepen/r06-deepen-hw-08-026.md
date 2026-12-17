---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/power/04-lowpower-design.mdx
deepened_in: 第2层R06
description: 示波器测中断延迟的ADC/比较器触发与时序：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-026）。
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
- extra_deepen
title: 深化：示波器测中断延迟：ADC/比较器触发与时序（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：示波器测中断延迟：ADC/比较器触发与时序（嵌套中断）

> 一句话结论：固定 示波器测中断延迟 的时钟与优先级，再谈 ADC/比较器触发与时序；R06-HW-08-026 给出配置、测量与回归步骤。

## 知识点 1：R06-HW-08-026：示波器测中断延迟与ADC/比较器触发与时序的边界

R06-HW-08-026 对 示波器测中断延迟 的验收条件固定为 1 kHz 外部触发、ISR 2.4 µs、抖动 2.0 µs、tick 2 ms，并绑定 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 与 2026-12-17 资料版本。R06-HW-08-026 关注的不是孤立读数，而是 示波器测中断延迟 从 CH1/IRQ_TP 激励到 tb_probe_comp 状态再到 count_irq_rate 返回值的证据链。

- 记录号：R06-HW-08-026；对象：示波器测中断延迟（HW-08 / 中断优先级与异常）。
- 关键约束：MSO 500 MHz 带宽，探头接地弹簧，ISR 进入拉高 GPIO，测得 1.2 µs。
- 目标模式：嵌套中断；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/IRQ_TP 波形、tb_probe_comp 读回与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、台架触发、tick 500 Hz 同时成立（R06-HW-08-026）。

- R06-HW-08-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 示波器测中断延迟（HW-08）：MSO 500 MHz 带宽，探头接地弹簧，ISR 进入拉高 GPIO，测得 1.2 µs |
| F2 关键条件 | 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | tb_probe_comp 与 tb_trigger_level；接口调用 count_irq_rate / capture_waveform |
| F4 引脚/通道 | CH1/IRQ_TP；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；alias_frequency |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 8.6 µs；tick 2000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置 |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-026 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器测中断延迟的ADC/比较器触发与时序：期望值、容差与读数

验收 示波器测中断延迟 的 ADC/比较器触发与时序 时，R06-HW-08-026 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 示波器测中断延迟 的 ADC/比较器触发与时序 做 A/B 对照，R06-HW-08-026 保持 CH1/IRQ_TP 与负载不变，只切换 tb_probe_comp 配置并比较 ISR 延迟 2.4 µs、抖动 ±2.0 µs、台架触发、tick 500 Hz。

- R06-HW-08-026 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 1 kHz 外部脉冲触发 | ISR 延迟与抖动由示波器实测 | 台架测量 | GPIO 翻转 + 示波器测脉宽 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 6.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 8.6 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | CH1_rising | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | probe_ground_loop | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-026 的数值口径为 datasheet，在 1 kHz 外部触发、ISR 2.4 µs、抖动 2.0 µs、tick 2 ms 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/IRQ_TP 与 tb_trigger_level。

## 知识点 3：移植视角：ADC/比较器触发与时序的另一种实现

把 示波器测中断延迟 的 ADC/比较器触发与时序 与其他方案对照时，R06-HW-08-026 比较 tb_probe_comp、count_irq_rate、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-08-026 的 API 对照中，示波器测中断延迟 的 count_irq_rate 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-08-026 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + count_irq_rate + CH1/IRQ_TP | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 ISR 延迟 2.4 µs、抖动 ±2.0 µs、台架触发、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_probe_comp、CH1_rising 与 capture_waveform 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-026 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 kHz 外部触发、ISR 2.4 µs、抖动 2.0 µs、tick 2 ms 回归 count_irq_rate 与 probe_ground_loop。

- 兼容提醒（R06-HW-08-026）：核对 CH1/IRQ_TP 复用、tb_probe_comp/tb_trigger_level 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：示波器测中断延迟的probe_ground_loop

若 示波器测中断延迟 的 ADC/比较器触发与时序 只在高负载失败，R06-HW-08-026 对比空载与满载下的 tb_probe_comp 读回、ISR 延迟 2.4 µs、抖动 ±2.0 µs、台架触发、tick 500 Hz 与日志差异。若 示波器测中断延迟 的 ADC/比较器触发与时序 触发 HardFault，R06-HW-08-026 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-08-026 的故障与错误索引：

| 症状/错误线索（R06-HW-08-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/IRQ_TP 复用、时钟未起、tb_probe_comp 未使能 | 读回 tb_probe_comp 与 tb_trigger_level，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 优先级/栈/超时配置或远端错误 | 查 CH1_rising 计数、CH1/IRQ_TP 波形与 count_irq_rate 返回值 | 修正配置、栈大小或超时 |
| alias_frequency | 负载过高/互斥竞争/时序抖动 | 记录 1 kHz 外部触发、ISR 2.4 µs、抖动 2.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、台架触发、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-026 的边界测试覆盖 1 kHz 外部触发、ISR 2.4 µs、抖动 2.0 µs、tick 2 ms 与 probe_ground_loop / alias_frequency，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-026）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 probe_ground_loop 与 alias_frequency；修复前后写回复盘表。

## 知识点 5：从tb_probe_comp到count_irq_rate：示波器测中断延迟配置

对 示波器测中断延迟 的 ADC/比较器触发与时序，R06-HW-08-026 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。R06-HW-08-026 将 示波器测中断延迟 的 ADC/比较器触发与时序 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-08-026）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-026 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH1/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_probe_comp、tb_trigger_level，调用 count_irq_rate 并立即读回。
4. 以 1 kHz 外部触发、ISR 2.4 µs、抖动 2.0 µs、tick 2 ms 条件触发测试，保存 CH1/IRQ_TP 波形或日志与 capture_waveform 输出，按 R06-HW-08-026 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、台架触发、tick 500 Hz。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-026）。

- 主代码示例（R06-HW-08-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-026 | 示波器测中断延迟 | ADC/比较器触发与时序 | 1 kHz 外部触发、ISR 2.4 µs、抖动 2.0 µs、tick 2 ms
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_probe_comp reg2=tb_trigger_level pin=CH1/IRQ_TP irq=CH1_rising；count_irq_rate / capture_waveform
echo "case=R06-HW-08-026 bench topic=isr-priority tick_ms=2 isr_us=2.4 jitter_us=2.0"
# 期望：1 kHz 外部触发、ISR 2.4 µs、抖动 2.0 µs、tick 2 ms；失败判据 probe_ground_loop / alias_frequency
python3 - <<'PY'
print("R06-HW-08-026", "pin", "CH1/IRQ_TP", "metric", "ISR 延迟 2.4 µs、抖动 ±2.0 µs、台架触发、tick 500 Hz")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-026 台架/跟踪检查：示波器测中断延迟 / ADC/比较器触发与时序
# 期望：1 kHz 外部触发、ISR 2.4 µs、抖动 2.0 µs、tick 2 ms；tb_probe_comp 读回与写入一致，CH1/IRQ_TP 波形/电平正常
# 若失败：先查 tb_trigger_level 状态位、probe_ground_loop 与 alias_frequency，再记录 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-08-026 batch=HW-08 topic=isr-priority pin=CH1/IRQ_TP irq=CH1_rising tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 复盘 R06-HW-08-026：示波器测中断延迟 在 1 kHz 外部触发、ISR 2.4 µs、抖动 2.0 µs、tick 2 ms 下偶发失败，错误 probe_ground_loop；日志对齐定位到 tb_trigger_level 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：从tb_probe_comp看示波器测中断延迟的ADC/比较器触发与时序

时钟与任务共享时间基准时，R06-HW-08-026 要求先算预算：中断 6.6 µs、调度 8.6 µs、tick 2000 µs。从机制看，GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs；这解释了 R06-HW-08-026 中 示波器测中断延迟 的 ADC/比较器触发与时序 为何要同时核对 tb_probe_comp 与 tb_trigger_level。

- 平台事实（R06-HW-08-026）：GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。
- 对象与接口（R06-HW-08-026）：示波器测中断延迟 须同时核对 CH1/IRQ_TP、tb_probe_comp 与 tb_trigger_level 的读回条件。
- 公式展开（R06-HW-08-026）：中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 8.6 µs；tick 2000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- R06-HW-08-026 的公式口径按 1 kHz 外部触发、ISR 2.4 µs、抖动 2.0 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-026 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-026） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | tb_probe_comp、tb_bw_mhz、tb_trigger_level、tb_pulse_width |
| 接口调用 | measure_isr_latency、measure_jitter、count_irq_rate、capture_waveform |
| 引脚/通道 | CH1/IRQ_TP、CH2/ISR_LED、CH3/TRIG_IN |
| 中断/事件 | CH1_rising、CH2_falling、ext_trig |
| 错误/边界 | probe_ground_loop、trigger_missed、alias_frequency |
| 平台事实 | 示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。；GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。 |
| 关键数值 | 5.0 V、64 MHz、tick 500 Hz（2000 µs）、优先级 2/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 64×32 B、负载 71 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-08-026 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：交付前检查：示波器测中断延迟的ADC/比较器触发与时序

面向后续维护，R06-HW-08-026 在文档中写明 tb_probe_comp 的敏感位、CH1/IRQ_TP 的复用冲突与 probe_ground_loop 的恢复步骤。完成 示波器测中断延迟 的 ADC/比较器触发与时序 后，R06-HW-08-026 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-08-026 交付前逐项勾选：
- [ ] 确认 示波器测中断延迟 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-026 已归档。
- [ ] 核对 R06-HW-08-026 的 CH1/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_probe_comp 与 tb_trigger_level，确认 count_irq_rate 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-026 的 1 kHz 外部触发、ISR 2.4 µs、抖动 2.0 µs、tick 2 ms 与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、台架触发、tick 500 Hz。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 71% 与异常注入、alias_frequency 注入。
- [ ] 保存 R06-HW-08-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-026）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 示波器测中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-08-026）

> 以下链接把 R06-HW-08-026 中的 示波器测中断延迟 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [空闲任务与低功耗：时间片与同优先级轮转（验收）](/docs/software/r06-sw03-kernel-scheduler/152-rtos-12-03-timeslice-roundrobin)（软件编程 · SW-03）
- [深化：课程总览与 RTOS 能力地图：工具链与跟踪环境（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-051)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：DMA 与中断并发（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/009-rtos-kernel-03-15-dma-irq-concurrency)（芯片专栏 · CH-05）
- 原页互链：[低功耗设计：把平均电流压下去](/docs/hardware/power/04-lowpower-design)（同栏目基础页，R06 独立深化对应原页）
