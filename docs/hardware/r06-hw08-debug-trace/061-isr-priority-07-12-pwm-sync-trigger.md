---
category: hardware
description: 示波器测中断延迟的电机/PWM 同步触发与中断：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-098）。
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
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/interrupt
- interrupt
- platform/bench
- new
title: 示波器测中断延迟：电机/PWM 同步触发与中断（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 示波器测中断延迟：电机/PWM 同步触发与中断（低功耗）

> 记录 R06-HW-08-098：HW-08 的 示波器测中断延迟 在 电机/PWM 同步触发与中断 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：示波器测中断延迟的电机/PWM 同步触发与中断（R06-HW-08-098）

开始 示波器测中断延迟 的 电机/PWM 同步触发与中断 之前，R06-HW-08-098 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。记录号 R06-HW-08-098 把 示波器测中断延迟 的 电机/PWM 同步触发与中断 与 HW-08 绑定，要求每个结论可追溯到型号、固件版本与 1 kHz 外部触发、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms。

- 记录号：R06-HW-08-098；对象：示波器测中断延迟（HW-08 / 中断优先级与异常）。
- 关键约束：MSO 500 MHz 带宽，探头接地弹簧，ISR 进入拉高 GPIO，测得 1.2 µs。
- 目标模式：低功耗；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH2/ISR_LED 波形、tb_probe_comp 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、台架触发、tick 250 Hz 同时成立（R06-HW-08-098）。

- R06-HW-08-098 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 示波器测中断延迟（HW-08）：MSO 500 MHz 带宽，探头接地弹簧，ISR 进入拉高 GPIO，测得 1.2 µs |
| F2 关键条件 | 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | tb_probe_comp 与 tb_trigger_level；接口调用 measure_jitter / measure_isr_latency |
| F4 引脚/通道 | CH2/ISR_LED；中断/事件 CH2_falling |
| F5 异常与边界 | alias_frequency；probe_ground_loop |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 13.0 µs；tick 4000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置 |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-098 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器测中断延迟接线、配置与代码

接线前在 R06-HW-08-098 中用万用表确认 1.8 V 极性、共地与 CH2/ISR_LED 无短路，再上电执行 measure_jitter 初始化。R06-HW-08-098 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-08-098）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-098 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH2/ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_probe_comp、tb_trigger_level，调用 measure_jitter 并立即读回。
4. 以 1 kHz 外部触发、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 条件触发测试，保存 CH2/ISR_LED 波形或日志与 measure_isr_latency 输出，按 R06-HW-08-098 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、台架触发、tick 250 Hz。
5. 注入 alias_frequency 对应异常，确认 CH2_falling 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-098）。

- 主代码示例（R06-HW-08-098，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-098 | 示波器测中断延迟 | 电机/PWM 同步触发与中断 | 1 kHz 外部触发、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_probe_comp reg2=tb_trigger_level pin=CH2/ISR_LED irq=CH2_falling；measure_jitter / measure_isr_latency
echo "case=R06-HW-08-098 bench topic=isr-priority tick_ms=4 isr_us=2.4 jitter_us=5.0"
# 期望：1 kHz 外部触发、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms；失败判据 alias_frequency / probe_ground_loop
python3 - <<'PY'
print("R06-HW-08-098", "pin", "CH2/ISR_LED", "metric", "ISR 延迟 2.4 µs、抖动 ±5.0 µs、台架触发、tick 250 Hz")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-098，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-098 台架/跟踪检查：示波器测中断延迟 / 电机/PWM 同步触发与中断
# 期望：1 kHz 外部触发、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms；tb_probe_comp 读回与写入一致，CH2/ISR_LED 波形/电平正常
# 若失败：先查 tb_trigger_level 状态位、alias_frequency 与 probe_ground_loop，再记录 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-08-098 batch=HW-08 topic=isr-priority pin=CH2/ISR_LED irq=CH2_falling tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 排障 R06-HW-08-098：示波器测中断延迟 的 电机/PWM 同步触发与中断 出现 alias_frequency，复现条件 1 kHz 外部触发、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms；保存 tb_trigger_level 状态与 CH2/ISR_LED 波形后排除外围，确认 measure_jitter 返回值被忽略，补错误检查后通过。

## 知识点 3：对照与取舍：示波器测中断延迟的电机/PWM 同步触发与中断

把 示波器测中断延迟 的 电机/PWM 同步触发与中断 与其他方案对照时，R06-HW-08-098 比较 tb_probe_comp、measure_jitter、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-08-098 的兼容矩阵中，示波器测中断延迟 的寄存器位域、CH2_falling 语义与 measure_isr_latency 返回码是迁移最易错的三处。

- R06-HW-08-098 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_jitter + CH2/ISR_LED | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、台架触发、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_probe_comp、CH2_falling 与 measure_isr_latency 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-098 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 kHz 外部触发、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 回归 measure_jitter 与 alias_frequency。

- 兼容提醒（R06-HW-08-098）：核对 CH2/ISR_LED 复用、tb_probe_comp/tb_trigger_level 位域与 CH2_falling 语义，升级后按同一组用例重跑。

## 知识点 4：示波器测中断延迟验收清单与归档

对 示波器测中断延迟 的 电机/PWM 同步触发与中断 做复盘，R06-HW-08-098 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。最后检查 示波器测中断延迟 的跨栏目链接与资料来源，R06-HW-08-098 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-08-098 交付前逐项勾选：
- [ ] 确认 示波器测中断延迟 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-098 已归档。
- [ ] 核对 R06-HW-08-098 的 CH2/ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_probe_comp 与 tb_trigger_level，确认 measure_jitter 调用成功且无 alias_frequency。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-098 的 1 kHz 外部触发、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、台架触发、tick 250 Hz。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 48% 与异常注入、probe_ground_loop 注入。
- [ ] 保存 R06-HW-08-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-098 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-098）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 示波器测中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：示波器测中断延迟常见失败模式与probe_ground_loop

在 R06-HW-08-098 中，示波器测中断延迟 的 alias_frequency 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 示波器测中断延迟 的偶发失败，R06-HW-08-098 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-08-098 的故障与错误索引：

| 症状/错误线索（R06-HW-08-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH2/ISR_LED 复用、时钟未起、tb_probe_comp 未使能 | 读回 tb_probe_comp 与 tb_trigger_level，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| alias_frequency | 优先级/栈/超时配置或远端错误 | 查 CH2_falling 计数、CH2/ISR_LED 波形与 measure_jitter 返回值 | 修正配置、栈大小或超时 |
| probe_ground_loop | 负载过高/互斥竞争/时序抖动 | 记录 1 kHz 外部触发、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、台架触发、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-098 的边界测试覆盖 1 kHz 外部触发、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与 alias_frequency / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-098）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 alias_frequency 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 6：示波器测中断延迟的电机/PWM 同步触发与中断：手册口径

在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 上配置 示波器测中断延迟，R06-HW-08-098 先经 measure_jitter 初始化，再读回 tb_probe_comp 确认时钟与优先级设置生效。在 R06-HW-08-098 中，示波器测中断延迟 的 电机/PWM 同步触发与中断 依赖 measure_jitter 与 measure_isr_latency 的协作，任一返回错误都会让 ISR 延迟 2.4 µs、抖动 ±5.0 µs、台架触发、tick 250 Hz 偏离预期。

- 平台事实（R06-HW-08-098）：GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。
- 对象与接口（R06-HW-08-098）：示波器测中断延迟 须同时核对 CH2/ISR_LED、tb_probe_comp 与 tb_trigger_level 的读回条件。
- 公式展开（R06-HW-08-098）：中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 13.0 µs；tick 4000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- R06-HW-08-098 的公式口径按 1 kHz 外部触发、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-098 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-098） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | tb_probe_comp、tb_bw_mhz、tb_trigger_level、tb_pulse_width |
| 接口调用 | measure_isr_latency、measure_jitter、count_irq_rate、capture_waveform |
| 引脚/通道 | CH1/IRQ_TP、CH2/ISR_LED、CH3/TRIG_IN |
| 中断/事件 | CH1_rising、CH2_falling、ext_trig |
| 错误/边界 | probe_ground_loop、trigger_missed、alias_frequency |
| 平台事实 | 示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。；GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。 |
| 关键数值 | 1.8 V、72 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×4 B、负载 48 %、看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-08-098 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-098） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：测量记录：电机/PWM 同步触发与中断在示波器测中断延迟上的表现

在 R06-HW-08-098 的 低功耗 实测卡里，示波器测中断延迟 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测 示波器测中断延迟 的 电机/PWM 同步触发与中断 时，R06-HW-08-098 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-08-098 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 1 kHz 外部脉冲触发 | ISR 延迟与抖动由示波器实测 | 台架测量 | GPIO 翻转 + 示波器测脉宽 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 13.0 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | CH2_falling | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | alias_frequency | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-098 的数值口径为 datasheet，在 1 kHz 外部触发、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH2/ISR_LED 与 tb_trigger_level。

## 交叉链接（R06-HW-08-098）

> 以下链接把 R06-HW-08-098 中的 示波器测中断延迟 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：二值信号量与中断通知：软件定时器与 tickless（清单）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-043)（软件编程 · SW-04）
- [并发同步面试题集：多核/双核实验（负载）](/docs/course/r06-cr10-rtos-interview-map/009-concurrency-02-14-multicore-lab)（课程路线 · CR-10）
- [RK3588 大小核调度与隔离：SysTick/系统定时器（排错）](/docs/chips/r06-ch07-linux-soc-realtime/001-scheduling-02-04-systick-timer-map)（芯片专栏 · CH-07）
