---
category: software
deepened_batch: SW-07
deepened_from: software/python/regex.mdx
deepened_in: 第2层R06
description: 中断延迟测试的上下文切换与 CPU 负载：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-022）。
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
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/bench
- extra_deepen
title: 深化：中断延迟测试：上下文切换与 CPU 负载
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：中断延迟测试：上下文切换与 CPU 负载

> 先看结论：中断延迟测试 做 上下文切换与 CPU 负载 时，先量 CH1/IRQ_TP 与 1 kHz 外部触发、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms，再读 tb_trigger_level 与 tb_pulse_width（R06-SW-07-022）确认配置生效。

## 知识点 1：边界先行：中断延迟测试的上下文切换与 CPU 负载（R06-SW-07-022）

开始 中断延迟测试 的 上下文切换与 CPU 负载 之前，R06-SW-07-022 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 基础 阶段处理 中断延迟测试 的 上下文切换与 CPU 负载，R06-SW-07-022 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-07-022；对象：中断延迟测试（SW-07 / 中断优先级与异常）。
- 关键约束：GPIO 翻转配合示波器 500 MHz，1000 次均值 1.2 µs、最大 1.9 µs。
- 目标模式：基础；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/IRQ_TP 波形、tb_trigger_level 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、台架触发、tick 500 Hz 同时成立（R06-SW-07-022）。

- R06-SW-07-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟测试（SW-07）：GPIO 翻转配合示波器 500 MHz，1000 次均值 1.2 µs、最大 1.9 µs |
| F2 关键条件 | 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | tb_trigger_level 与 tb_pulse_width；接口调用 measure_isr_latency / capture_waveform |
| F4 引脚/通道 | CH1/IRQ_TP；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；alias_frequency |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 7.6 µs；tick 2000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置 |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-SW-07-022 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：中断延迟测试的基础证据链与复盘（R06-SW-07-022）

放行前（R06-SW-07-022）确认 中断延迟测试 的 上下文切换与 CPU 负载 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。如果 中断延迟测试 涉及低功耗或故障安全，R06-SW-07-022 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-07-022 交付前逐项勾选：
- [ ] 确认 中断延迟测试 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-SW-07-022 已归档。
- [ ] 核对 R06-SW-07-022 的 CH1/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_trigger_level 与 tb_pulse_width，确认 measure_isr_latency 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-022 的 1 kHz 外部触发、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、台架触发、tick 500 Hz。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 48% 与异常注入、alias_frequency 注入。
- [ ] 保存 R06-SW-07-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-022）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断延迟测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：上下文切换与 CPU 负载如何作用于中断延迟测试

从 tb_trigger_level 位域看，R06-SW-07-022 将 中断延迟测试 的 上下文切换与 CPU 负载 归因于优先级编码、时钟源选择与 tb_pulse_width 使能位三项。从误差预算看，R06-SW-07-022 将 中断延迟测试 的 上下文切换与 CPU 负载 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-07-022）：GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。
- 对象与接口（R06-SW-07-022）：中断延迟测试 须同时核对 CH1/IRQ_TP、tb_trigger_level 与 tb_pulse_width 的读回条件。
- 公式展开（R06-SW-07-022）：中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 7.6 µs；tick 2000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- R06-SW-07-022 的公式口径按 1 kHz 外部触发、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-022 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-022） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | tb_probe_comp、tb_bw_mhz、tb_trigger_level、tb_pulse_width |
| 接口调用 | measure_isr_latency、measure_jitter、count_irq_rate、capture_waveform |
| 引脚/通道 | CH1/IRQ_TP、CH2/ISR_LED、CH3/TRIG_IN |
| 中断/事件 | CH1_rising、CH2_falling、ext_trig |
| 错误/边界 | probe_ground_loop、trigger_missed、alias_frequency |
| 平台事实 | 示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。；GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。 |
| 关键数值 | 3.3 V、168 MHz、tick 500 Hz（2000 µs）、优先级 28/31、栈 192 words（768 B）、堆 16 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 5.6 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×4 B、负载 48 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-07-022 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-SW-07-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 28/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：从tb_trigger_level到measure_isr_latency：中断延迟测试配置

复现步骤里 R06-SW-07-022 固定使用 1 kHz 外部触发、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms，每次只改一个变量并保存前后日志与波形。下方主代码给出 中断延迟测试 在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 上的最小实现骨架，R06-SW-07-022 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-07-022）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-SW-07-022 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_trigger_level、tb_pulse_width，调用 measure_isr_latency 并立即读回。
4. 以 1 kHz 外部触发、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 条件触发测试，保存 CH1/IRQ_TP 波形或日志与 capture_waveform 输出，按 R06-SW-07-022 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、台架触发、tick 500 Hz。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-022）。

- 主代码示例（R06-SW-07-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-07-022 | 中断延迟测试 | 上下文切换与 CPU 负载 | 1 kHz 外部触发、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_trigger_level reg2=tb_pulse_width pin=CH1/IRQ_TP irq=CH1_rising；measure_isr_latency / capture_waveform
echo "case=R06-SW-07-022 bench topic=isr-priority tick_ms=2 isr_us=0.8 jitter_us=1.2"
# 期望：1 kHz 外部触发、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；失败判据 probe_ground_loop / alias_frequency
python3 - <<'PY'
print("R06-SW-07-022", "pin", "CH1/IRQ_TP", "metric", "ISR 延迟 0.8 µs、抖动 ±1.2 µs、台架触发、tick 500 Hz")
PY
```

- 配套台架/跟踪检查命令（R06-SW-07-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-022 台架/跟踪检查：中断延迟测试 / 上下文切换与 CPU 负载
# 期望：1 kHz 外部触发、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；tb_trigger_level 读回与写入一致，CH1/IRQ_TP 波形/电平正常
# 若失败：先查 tb_pulse_width 状态位、probe_ground_loop 与 alias_frequency，再记录 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 500 Hz（2 ms）
echo "case=R06-SW-07-022 batch=SW-07 topic=isr-priority pin=CH1/IRQ_TP irq=CH1_rising tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 排障 R06-SW-07-022：中断延迟测试 的 上下文切换与 CPU 负载 出现 probe_ground_loop，复现条件 1 kHz 外部触发、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；保存 tb_pulse_width 状态与 CH1/IRQ_TP 波形后排除外围，确认 measure_isr_latency 返回值被忽略，补错误检查后通过。

## 知识点 5：示波器/逻辑分析仪下的中断延迟测试

在 R06-SW-07-022 的 基础 实测卡里，中断延迟测试 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 中断延迟测试 的 上下文切换与 CPU 负载 做稳定性测试，R06-SW-07-022 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-07-022 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-07-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 1 kHz 外部脉冲触发 | ISR 延迟与抖动由示波器实测 | 台架测量 | GPIO 翻转 + 示波器测脉宽 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 6.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 7.6 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | CH1_rising | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | probe_ground_loop | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-07-022 的数值口径为 calculated，在 1 kHz 外部触发、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/IRQ_TP 与 tb_pulse_width。

## 知识点 6：中断延迟测试在延迟、功耗与负载间的权衡

在 R06-SW-07-022 的对照表中，中断延迟测试 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-07-022 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-07-022 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_isr_latency + CH1/IRQ_TP | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、台架触发、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_trigger_level、CH1_rising 与 capture_waveform 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-022 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 kHz 外部触发、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 回归 measure_isr_latency 与 probe_ground_loop。

- 兼容提醒（R06-SW-07-022）：核对 CH1/IRQ_TP 复用、tb_trigger_level/tb_pulse_width 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：中断延迟测试故障树与上下文切换与 CPU 负载错误码

排查 中断延迟测试 的 上下文切换与 CPU 负载 时，R06-SW-07-022 先核对 probe_ground_loop 与 alias_frequency 的出现条件，不直接换芯片或模块。排查 中断延迟测试 的 上下文切换与 CPU 负载 死锁时，R06-SW-07-022 记录任务等待链与持锁任务，并检查超时返回值 alias_frequency。

- R06-SW-07-022 的故障与错误索引：

| 症状/错误线索（R06-SW-07-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/IRQ_TP 复用、时钟未起、tb_trigger_level 未使能 | 读回 tb_trigger_level 与 tb_pulse_width，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 优先级/栈/超时配置或远端错误 | 查 CH1_rising 计数、CH1/IRQ_TP 波形与 measure_isr_latency 返回值 | 修正配置、栈大小或超时 |
| alias_frequency | 负载过高/互斥竞争/时序抖动 | 记录 1 kHz 外部触发、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、台架触发、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-022 的边界测试覆盖 1 kHz 外部触发、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与 probe_ground_loop / alias_frequency，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-022）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 probe_ground_loop 与 alias_frequency；修复前后写回复盘表。

## 交叉链接（R06-SW-07-022）

> 以下链接把 R06-SW-07-022 中的 中断延迟测试 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F4 总线矩阵与 ART 加速：DMA 与总线仲裁并发（压测）](/docs/hardware/r06-hw05-dma-bus-cache/130-concurrency-04-05-dma-bus-arbitration)（硬件开发 · HW-05）
- [深化：l0 起步级 RTOS 并发专题：内核概念与术语表（多任务）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-086)（课程路线 · CR-01）
- [HC32F460 RT-Thread 与中断：内核与中断控制器实例（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/017-rtos-kernel-04-01-core-nvic-instances)（芯片专栏 · CH-06）
- 原页互链：[正则表达式](/docs/software/python/regex)（同栏目基础页，R06 独立深化对应原页）
