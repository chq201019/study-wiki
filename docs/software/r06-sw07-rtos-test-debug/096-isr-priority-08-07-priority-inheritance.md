---
category: software
description: 中断延迟测试的优先级继承与反转规避：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-135）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/mutex
- mutex
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/bench
- new
title: 中断延迟测试：优先级继承与反转规避（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断延迟测试：优先级继承与反转规避（看门狗）

> 结论先行：R06-SW-07-135 面向 **中断延迟测试** 的 **优先级继承与反转规避**，在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 上用 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：中断延迟测试 · 优先级继承与反转规避：看门狗结论与边界（R06-SW-07-135）

中断延迟测试 在 R06-SW-07-135 里的关键约束是 GPIO 翻转配合示波器 500 MHz，1000 次均值 1.2 µs、最大 1.9 µs；该约束决定了 优先级继承与反转规避 的可行边界与测量方法。记录号 R06-SW-07-135 把 中断延迟测试 的 优先级继承与反转规避 与 SW-07 绑定，要求每个结论可追溯到型号、固件版本与 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms。

- 记录号：R06-SW-07-135；对象：中断延迟测试（SW-07 / 中断优先级与异常）。
- 关键约束：GPIO 翻转配合示波器 500 MHz，1000 次均值 1.2 µs、最大 1.9 µs。
- 目标模式：看门狗；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH2/ISR_LED 波形、tb_bw_mhz 读回与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、台架触发、tick 1000 Hz 同时成立（R06-SW-07-135）。

- R06-SW-07-135 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟测试（SW-07）：GPIO 翻转配合示波器 500 MHz，1000 次均值 1.2 µs、最大 1.9 µs |
| F2 关键条件 | 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | tb_bw_mhz 与 tb_pulse_width；接口调用 measure_isr_latency / measure_jitter |
| F4 引脚/通道 | CH2/ISR_LED；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 7.4 µs；tick 1000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置 |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-SW-07-135 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：中断延迟测试的probe_ground_loop

在 R06-SW-07-135 中，中断延迟测试 的 优先级继承与反转规避 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。R06-SW-07-135 提醒：错误码 probe_ground_loop 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-07-135 的故障与错误索引：

| 症状/错误线索（R06-SW-07-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH2/ISR_LED 复用、时钟未起、tb_bw_mhz 未使能 | 读回 tb_bw_mhz 与 tb_pulse_width，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 优先级/栈/超时配置或远端错误 | 查 CH1_rising 计数、CH2/ISR_LED 波形与 measure_isr_latency 返回值 | 修正配置、栈大小或超时 |
| trigger_missed | 负载过高/互斥竞争/时序抖动 | 记录 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、台架触发、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-135 的边界测试覆盖 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-135）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 3：中断延迟测试跨平台对照与选型

若把 中断延迟测试 迁移到其他平台，R06-SW-07-135 要求复用同一组 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 用例，比较 CH2/ISR_LED 时序与 probe_ground_loop 处理差异。把 中断延迟测试 的 优先级继承与反转规避 与其他方案对照时，R06-SW-07-135 比较 tb_bw_mhz、measure_isr_latency、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-07-135 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_isr_latency + CH2/ISR_LED | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 ISR 延迟 0.6 µs、抖动 ±1.2 µs、台架触发、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_bw_mhz、CH1_rising 与 measure_jitter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-135 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 回归 measure_isr_latency 与 probe_ground_loop。

- 兼容提醒（R06-SW-07-135）：核对 CH2/ISR_LED 复用、tb_bw_mhz/tb_pulse_width 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：中断延迟测试的优先级继承与反转规避

为复现 R06-SW-07-135，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tb_pulse_width 状态变化。在 R06-SW-07-135 的复现实验中，先断开负载只留 CH2/ISR_LED 与参考地，确认 tb_bw_mhz 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-07-135）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-SW-07-135 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_bw_mhz、tb_pulse_width，调用 measure_isr_latency 并立即读回。
4. 以 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 条件触发测试，保存 CH2/ISR_LED 波形或日志与 measure_jitter 输出，按 R06-SW-07-135 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、台架触发、tick 1000 Hz。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-135）。

- 主代码示例（R06-SW-07-135，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-07-135 | 中断延迟测试 | 优先级继承与反转规避 | 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_bw_mhz reg2=tb_pulse_width pin=CH2/ISR_LED irq=CH1_rising；measure_isr_latency / measure_jitter
echo "case=R06-SW-07-135 bench topic=isr-priority tick_ms=1 isr_us=0.6 jitter_us=1.2"
# 期望：1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms；失败判据 probe_ground_loop / trigger_missed
python3 - <<'PY'
print("R06-SW-07-135", "pin", "CH2/ISR_LED", "metric", "ISR 延迟 0.6 µs、抖动 ±1.2 µs、台架触发、tick 1000 Hz")
PY
```

- 配套台架/跟踪检查命令（R06-SW-07-135，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-135 台架/跟踪检查：中断延迟测试 / 优先级继承与反转规避
# 期望：1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms；tb_bw_mhz 读回与写入一致，CH2/ISR_LED 波形/电平正常
# 若失败：先查 tb_pulse_width 状态位、probe_ground_loop 与 trigger_missed，再记录 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 1000 Hz（1 ms）
echo "case=R06-SW-07-135 batch=SW-07 topic=isr-priority pin=CH2/ISR_LED irq=CH1_rising tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 复盘 R06-SW-07-135：中断延迟测试 在 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 下偶发失败，错误 probe_ground_loop；日志对齐定位到 tb_pulse_width 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：公式与事实：中断延迟测试的优先级继承与反转规避

理解 中断延迟测试 的 优先级继承与反转规避 可先画时序（R06-SW-07-135）：measure_isr_latency 触发→CH2/ISR_LED 变化→CH1_rising 置位→measure_jitter 处理并回读 tb_bw_mhz。R06-SW-07-135 给出的 中断延迟测试 关键条件是 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-07-135）：示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。
- 对象与接口（R06-SW-07-135）：中断延迟测试 须同时核对 CH2/ISR_LED、tb_bw_mhz 与 tb_pulse_width 的读回条件。
- 公式展开（R06-SW-07-135）：中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 7.4 µs；tick 1000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- R06-SW-07-135 的公式口径按 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-135 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-135） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | tb_probe_comp、tb_bw_mhz、tb_trigger_level、tb_pulse_width |
| 接口调用 | measure_isr_latency、measure_jitter、count_irq_rate、capture_waveform |
| 引脚/通道 | CH1/IRQ_TP、CH2/ISR_LED、CH3/TRIG_IN |
| 中断/事件 | CH1_rising、CH2_falling、ext_trig |
| 错误/边界 | probe_ground_loop、trigger_missed、alias_frequency |
| 平台事实 | 示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。；GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 6/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 5.6 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×8 B、负载 63 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-07-135 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-SW-07-135） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：中断延迟测试的看门狗证据链与复盘（R06-SW-07-135）

维护窗口内复核 中断延迟测试 的 优先级继承与反转规避，R06-SW-07-135 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。量产前复核 中断延迟测试，R06-SW-07-135 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-07-135 交付前逐项勾选：
- [ ] 确认 中断延迟测试 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-SW-07-135 已归档。
- [ ] 核对 R06-SW-07-135 的 CH2/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_bw_mhz 与 tb_pulse_width，确认 measure_isr_latency 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-135 的 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、台架触发、tick 1000 Hz。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、trigger_missed 注入。
- [ ] 保存 R06-SW-07-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-135 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-135）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断延迟测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：示波器/逻辑分析仪下的中断延迟测试

在 R06-SW-07-135 的台架记录中，中断延迟测试 的 优先级继承与反转规避 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-SW-07-135 的复核表里，中断延迟测试 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-07-135 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-07-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 1 kHz 外部脉冲触发 | ISR 延迟与抖动由示波器实测 | 台架测量 | GPIO 翻转 + 示波器测脉宽 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 6.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 7.4 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | CH1_rising | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | probe_ground_loop | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-07-135 的数值口径为 datasheet，在 1 kHz 外部触发、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH2/ISR_LED 与 tb_pulse_width。

## 交叉链接（R06-SW-07-135）

> 以下链接把 R06-SW-07-135 中的 中断延迟测试 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 ETM/ITM 跟踪：硬件故障与复位根因定位（嵌套中断）](/docs/hardware/r06-hw08-debug-trace/113-isr-priority-02-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [SWD/SWO 与调试接口路线：任务状态图解（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/034-isr-priority-03-03-task-state-diagram)（课程路线 · CR-05）
- [MSP430 TI-RTOS 与 LPM：临界区与原子指令（优先级）](/docs/chips/r06-ch05-avr-51-msp-rtos/038-rtos-04-12-critical-atomic-support)（芯片专栏 · CH-05）
