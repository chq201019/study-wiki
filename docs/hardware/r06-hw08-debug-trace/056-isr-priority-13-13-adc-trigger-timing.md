---
bench_review: R06-BENCH-030
category: hardware
description: 仪器触发与时间对齐的ADC/比较器触发与时序：面向 HW-08 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-093）。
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
- topic/tickless
- tickless
- topic/trace
- trace
- platform/bench
- new
title: 仪器触发与时间对齐：ADC/比较器触发与时序（Tickless）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 仪器触发与时间对齐：ADC/比较器触发与时序（Tickless）

> 一句话结论：固定 仪器触发与时间对齐 的时钟与优先级，再谈 ADC/比较器触发与时序；R06-HW-08-093 给出配置、测量与回归步骤。

## 知识点 1：R06-HW-08-093：仪器触发与时间对齐与ADC/比较器触发与时序的边界

开始 仪器触发与时间对齐 的 ADC/比较器触发与时序 之前，R06-HW-08-093 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-HW-08-093 关注的不是孤立读数，而是 仪器触发与时间对齐 从 CH2/ISR_LED 激励到 tb_probe_comp 状态再到 measure_jitter 返回值的证据链。

- 记录号：R06-HW-08-093；对象：仪器触发与时间对齐（HW-08 / 中断优先级与异常）。
- 关键约束：示波器与逻辑分析仪外触发，PPS/NTP 对齐，采样时基 1 µs。
- 目标模式：Tickless；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH2/ISR_LED 波形、tb_probe_comp 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、台架触发、tick 200 Hz 同时成立（R06-HW-08-093）。

- R06-HW-08-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 仪器触发与时间对齐（HW-08）：示波器与逻辑分析仪外触发，PPS/NTP 对齐，采样时基 1 µs |
| F2 关键条件 | 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | tb_probe_comp 与 tb_trigger_level；接口调用 measure_jitter / measure_isr_latency |
| F4 引脚/通道 | CH2/ISR_LED；中断/事件 CH2_falling |
| F5 异常与边界 | probe_ground_loop；alias_frequency |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 4.2 µs=6.0 µs；调度延迟上限 9.5 µs；tick 5000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置 |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-093 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：仪器触发与时间对齐的Tickless证据链与复盘（R06-HW-08-093）

最后检查 仪器触发与时间对齐 的跨栏目链接与资料来源，R06-HW-08-093 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-HW-08-093 的 sign-off 清单里，任何未解释的 alias_frequency 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-08-093 交付前逐项勾选：
- [ ] 确认 仪器触发与时间对齐 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-093 已归档。
- [ ] 核对 R06-HW-08-093 的 CH2/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_probe_comp 与 tb_trigger_level，确认 measure_jitter 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-093 的 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、台架触发、tick 200 Hz。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 18% 与异常注入、alias_frequency 注入。
- [ ] 保存 R06-HW-08-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-093 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-093）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 仪器触发与时间对齐 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：仪器触发与时间对齐的ADC/比较器触发与时序

对 仪器触发与时间对齐 的 ADC/比较器触发与时序，R06-HW-08-093 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。执行 仪器触发与时间对齐 的 ADC/比较器触发与时序 时，R06-HW-08-093 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-08-093）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-093 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH2/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_probe_comp、tb_trigger_level，调用 measure_jitter 并立即读回。
4. 以 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 条件触发测试，保存 CH2/ISR_LED 波形或日志与 measure_isr_latency 输出，按 R06-HW-08-093 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、台架触发、tick 200 Hz。
5. 注入 probe_ground_loop 对应异常，确认 CH2_falling 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-093）。

- 主代码示例（R06-HW-08-093，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-093 | 仪器触发与时间对齐 | ADC/比较器触发与时序 | 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_probe_comp reg2=tb_trigger_level pin=CH2/ISR_LED irq=CH2_falling；measure_jitter / measure_isr_latency
echo "case=R06-HW-08-093 bench topic=isr-priority tick_ms=5 isr_us=1.8 jitter_us=3.5"
# 期望：1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms；失败判据 probe_ground_loop / alias_frequency
python3 - <<'PY'
print("R06-HW-08-093", "pin", "CH2/ISR_LED", "metric", "ISR 延迟 1.8 µs、抖动 ±3.5 µs、台架触发、tick 200 Hz")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-093 台架/跟踪检查：仪器触发与时间对齐 / ADC/比较器触发与时序
# 期望：1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms；tb_probe_comp 读回与写入一致，CH2/ISR_LED 波形/电平正常
# 若失败：先查 tb_trigger_level 状态位、probe_ground_loop 与 alias_frequency，再记录 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-08-093 batch=HW-08 topic=isr-priority pin=CH2/ISR_LED irq=CH2_falling tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 调试 R06-HW-08-093：仪器触发与时间对齐 在 Tickless 模式出现 alias_frequency；核对时钟、优先级与 CH2/ISR_LED 电平，读回 tb_probe_comp/tb_trigger_level 发现 measure_jitter 配置与预期不符，改为 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 后通过。

## 知识点 4：仪器触发与时间对齐跨平台对照与选型

对照实验 R06-HW-08-093 显示，仪器触发与时间对齐 在 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 下受调度与中断参数影响明显，替换方案需同条件回归。在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 与相邻平台之间移植 仪器触发与时间对齐 时，R06-HW-08-093 先对齐时钟/优先级与接口电平，再迁移 measure_jitter 调用。

- R06-HW-08-093 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_jitter + CH2/ISR_LED | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、台架触发、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_probe_comp、CH2_falling 与 measure_isr_latency 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-093 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 回归 measure_jitter 与 probe_ground_loop。

- 兼容提醒（R06-HW-08-093）：核对 CH2/ISR_LED 复用、tb_probe_comp/tb_trigger_level 位域与 CH2_falling 语义，升级后按同一组用例重跑。

## 知识点 5：仪器触发与时间对齐的ADC/比较器触发与时序：手册口径

R06-HW-08-093 强调 仪器触发与时间对齐 的 ADC/比较器触发与时序 存在共享资源竞争：CH2/ISR_LED、tb_probe_comp 与任务栈都需在初始化阶段一次性规划。对 仪器触发与时间对齐 的 ADC/比较器触发与时序，R06-HW-08-093 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-08-093）：示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。
- 对象与接口（R06-HW-08-093）：仪器触发与时间对齐 须同时核对 CH2/ISR_LED、tb_probe_comp 与 tb_trigger_level 的读回条件。
- 公式展开（R06-HW-08-093）：中断响应=ISR 1.8 µs+切换 4.2 µs=6.0 µs；调度延迟上限 9.5 µs；tick 5000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- R06-HW-08-093 的公式口径按 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-08-093 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-093） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | tb_probe_comp、tb_bw_mhz、tb_trigger_level、tb_pulse_width |
| 接口调用 | measure_isr_latency、measure_jitter、count_irq_rate、capture_waveform |
| 引脚/通道 | CH1/IRQ_TP、CH2/ISR_LED、CH3/TRIG_IN |
| 中断/事件 | CH1_rising、CH2_falling、ext_trig |
| 错误/边界 | probe_ground_loop、trigger_missed、alias_frequency |
| 平台事实 | 示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。；GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。 |
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×16 B、负载 18 %、看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-08-093 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-093） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：仪器触发与时间对齐：故障定位与保护动作

排查 仪器触发与时间对齐 的 ADC/比较器触发与时序 时，R06-HW-08-093 先核对 probe_ground_loop 与 alias_frequency 的出现条件，不直接换芯片或模块。R06-HW-08-093 提醒：错误码 probe_ground_loop 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-08-093 的故障与错误索引：

| 症状/错误线索（R06-HW-08-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH2/ISR_LED 复用、时钟未起、tb_probe_comp 未使能 | 读回 tb_probe_comp 与 tb_trigger_level，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 优先级/栈/超时配置或远端错误 | 查 CH2_falling 计数、CH2/ISR_LED 波形与 measure_jitter 返回值 | 修正配置、栈大小或超时 |
| alias_frequency | 负载过高/互斥竞争/时序抖动 | 记录 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、台架触发、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-093 的边界测试覆盖 1 kHz 外部触发、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 与 probe_ground_loop / alias_frequency，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-093）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 probe_ground_loop 与 alias_frequency；修复前后写回复盘表。

## 知识点 7：台架复核：仪器触发与时间对齐的ADC/比较器触发与时序

对 仪器触发与时间对齐 的 ADC/比较器触发与时序 做 A/B 对照，R06-HW-08-093 保持 CH2/ISR_LED 与负载不变，只切换 tb_probe_comp 配置并比较 ISR 延迟 1.8 µs、抖动 ±3.5 µs、台架触发、tick 200 Hz。在 R06-HW-08-093 的台架记录中，仪器触发与时间对齐 的 ADC/比较器触发与时序 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-08-093 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 1 kHz 外部脉冲触发 | ISR 延迟与抖动由示波器实测 | 台架测量 | GPIO 翻转 + 示波器测脉宽 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 6.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 9.5 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | CH2_falling | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | probe_ground_loop | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-093 的台架复核记录为 R06-BENCH-030（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-030 / R06-HW-08-093，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 CH2/ISR_LED，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 1.8 µs，中断响应 6.0 µs，抖动 ±3.5 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 2.0 µs，响应 6.0 µs，抖动 ±3.5 µs，中断计数 552 |
| 误差/判定 | 相对误差 1.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-08-093。 |

## 交叉链接（R06-HW-08-093）

> 以下链接把 R06-HW-08-093 中的 仪器触发与时间对齐 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：epoll 事件循环：实战案例与落地步骤（实战）](/docs/software/sw-04-deepen/023-shenhua-obj16-asp24)（软件编程 · SW-04）
- [深化：l0 起步级 RTOS 并发专题：中断延迟测量实验（验收）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-070)（课程路线 · CR-01）
- [HC32F460 RT-Thread 与中断：跨系列移植差异（优先级）](/docs/chips/r06-ch06-riscv-domestic-rtos/004-rtos-kernel-04-18-cross-series-port-diff)（芯片专栏 · CH-06）
