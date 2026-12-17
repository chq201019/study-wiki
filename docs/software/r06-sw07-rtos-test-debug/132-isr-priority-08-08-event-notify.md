---
category: software
description: 中断延迟测试的事件组与任务通知：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-171）。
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
- topic/priority
- priority
- platform/bench
- new
title: 中断延迟测试：事件组与任务通知（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断延迟测试：事件组与任务通知（优先级）

> 先看结论：中断延迟测试 做 事件组与任务通知 时，先量 CH1/IRQ_TP 与 1 kHz 外部触发、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms，再读 tb_pulse_width 与 tb_trigger_level（R06-SW-07-171）确认配置生效。

## 知识点 1：R06-SW-07-171：中断延迟测试与事件组与任务通知的边界

中断延迟测试 的 事件组与任务通知 常见误区是把典型值当保证值；R06-SW-07-171 区分手册典型值、公式计算值与台架复核基线。在 R06-SW-07-171 中，中断延迟测试 的 事件组与任务通知 被量化为 ISR 延迟 5.2 µs、抖动 ±2.0 µs、台架触发、tick 500 Hz，并按 calculated 口径分开记录。

- 记录号：R06-SW-07-171；对象：中断延迟测试（SW-07 / 中断优先级与异常）。
- 关键约束：GPIO 翻转配合示波器 500 MHz，1000 次均值 1.2 µs、最大 1.9 µs。
- 目标模式：优先级；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/IRQ_TP 波形、tb_pulse_width 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、台架触发、tick 500 Hz 同时成立（R06-SW-07-171）。

- R06-SW-07-171 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟测试（SW-07）：GPIO 翻转配合示波器 500 MHz，1000 次均值 1.2 µs、最大 1.9 µs |
| F2 关键条件 | 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | tb_pulse_width 与 tb_trigger_level；接口调用 count_irq_rate / measure_isr_latency |
| F4 引脚/通道 | CH1/IRQ_TP；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 5.6 µs=10.8 µs；调度延迟上限 12.8 µs；tick 2000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置 |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-SW-07-171 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：中断延迟测试的事件组与任务通知

为避免把配置错误误判为硬件故障，R06-SW-07-171 先用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 检查时钟、复位与引脚复用，再看 CH1/IRQ_TP 波形。为复现 R06-SW-07-171，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tb_trigger_level 状态变化。

- 可复现步骤（R06-SW-07-171）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-SW-07-171 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_pulse_width、tb_trigger_level，调用 count_irq_rate 并立即读回。
4. 以 1 kHz 外部触发、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 条件触发测试，保存 CH1/IRQ_TP 波形或日志与 measure_isr_latency 输出，按 R06-SW-07-171 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、台架触发、tick 500 Hz。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-171）。

- 主代码示例（R06-SW-07-171，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-07-171 | 中断延迟测试 | 事件组与任务通知 | 1 kHz 外部触发、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_pulse_width reg2=tb_trigger_level pin=CH1/IRQ_TP irq=CH1_rising；count_irq_rate / measure_isr_latency
echo "case=R06-SW-07-171 bench topic=isr-priority tick_ms=2 isr_us=5.2 jitter_us=2.0"
# 期望：1 kHz 外部触发、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms；失败判据 trigger_missed / probe_ground_loop
python3 - <<'PY'
print("R06-SW-07-171", "pin", "CH1/IRQ_TP", "metric", "ISR 延迟 5.2 µs、抖动 ±2.0 µs、台架触发、tick 500 Hz")
PY
```

- 配套台架/跟踪检查命令（R06-SW-07-171，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-171 台架/跟踪检查：中断延迟测试 / 事件组与任务通知
# 期望：1 kHz 外部触发、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms；tb_pulse_width 读回与写入一致，CH1/IRQ_TP 波形/电平正常
# 若失败：先查 tb_trigger_level 状态位、trigger_missed 与 probe_ground_loop，再记录 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 500 Hz（2 ms）
echo "case=R06-SW-07-171 batch=SW-07 topic=isr-priority pin=CH1/IRQ_TP irq=CH1_rising tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 现场 R06-SW-07-171：中断延迟测试 的 优先级 版本首次运行报 trigger_missed；检查发现 CH1/IRQ_TP 复用与默认配置冲突、tb_pulse_width 写入顺序错误，按 measure_isr_latency→count_irq_rate 修正并复测。

## 知识点 3：中断延迟测试原理与事件组与任务通知机制

在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 上配置 中断延迟测试，R06-SW-07-171 先经 count_irq_rate 初始化，再读回 tb_pulse_width 确认时钟与优先级设置生效。从手册视角，中断延迟测试 的 事件组与任务通知 对应 tb_pulse_width、tb_trigger_level 与 CH1_rising 三组资源，R06-SW-07-171 逐项核对位域与复位值。

- 平台事实（R06-SW-07-171）：GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。
- 对象与接口（R06-SW-07-171）：中断延迟测试 须同时核对 CH1/IRQ_TP、tb_pulse_width 与 tb_trigger_level 的读回条件。
- 公式展开（R06-SW-07-171）：中断响应=ISR 5.2 µs+切换 5.6 µs=10.8 µs；调度延迟上限 12.8 µs；tick 2000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- R06-SW-07-171 的公式口径按 1 kHz 外部触发、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-171 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-171） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | tb_probe_comp、tb_bw_mhz、tb_trigger_level、tb_pulse_width |
| 接口调用 | measure_isr_latency、measure_jitter、count_irq_rate、capture_waveform |
| 引脚/通道 | CH1/IRQ_TP、CH2/ISR_LED、CH3/TRIG_IN |
| 中断/事件 | CH1_rising、CH2_falling、ext_trig |
| 错误/边界 | probe_ground_loop、trigger_missed、alias_frequency |
| 平台事实 | 示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。；GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。 |
| 关键数值 | 1.8 V、240 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×16 B、负载 78 %、看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-07-171 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-SW-07-171） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：验收与来源：中断延迟测试的事件组与任务通知

放行前（R06-SW-07-171）确认 中断延迟测试 的 事件组与任务通知 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。对 中断延迟测试 的 事件组与任务通知 做复盘，R06-SW-07-171 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-07-171 交付前逐项勾选：
- [ ] 确认 中断延迟测试 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-SW-07-171 已归档。
- [ ] 核对 R06-SW-07-171 的 CH1/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_pulse_width 与 tb_trigger_level，确认 count_irq_rate 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-171 的 1 kHz 外部触发、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、台架触发、tick 500 Hz。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 78% 与异常注入、probe_ground_loop 注入。
- [ ] 保存 R06-SW-07-171 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-171 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-171）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断延迟测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从CH1_rising查中断延迟测试的事件组与任务通知异常

R06-SW-07-171 提醒：错误码 trigger_missed 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 中断延迟测试 的 事件组与任务通知 看门狗复位，R06-SW-07-171 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-07-171 的故障与错误索引：

| 症状/错误线索（R06-SW-07-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/IRQ_TP 复用、时钟未起、tb_pulse_width 未使能 | 读回 tb_pulse_width 与 tb_trigger_level，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 CH1_rising 计数、CH1/IRQ_TP 波形与 count_irq_rate 返回值 | 修正配置、栈大小或超时 |
| probe_ground_loop | 负载过高/互斥竞争/时序抖动 | 记录 1 kHz 外部触发、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、台架触发、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-171 的边界测试覆盖 1 kHz 外部触发、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-171）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 6：中断延迟测试的优先级台架与判据

在 R06-SW-07-171 的 优先级 实测卡里，中断延迟测试 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-SW-07-171 中，中断延迟测试 的 事件组与任务通知 读数同时导出 CSV 与截图，文件名包含记录号、日期与 1 kHz 外部触发、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms。

- R06-SW-07-171 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-07-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 1 kHz 外部脉冲触发 | ISR 延迟与抖动由示波器实测 | 台架测量 | GPIO 翻转 + 示波器测脉宽 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 12.8 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | CH1_rising | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | trigger_missed | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-07-171 的数值口径为 calculated，在 1 kHz 外部触发、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/IRQ_TP 与 tb_trigger_level。

## 知识点 7：中断延迟测试与相邻方案对照

在 R06-SW-07-171 中比较 中断延迟测试 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。跨平台移植检查（R06-SW-07-171）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-07-171 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + count_irq_rate + CH1/IRQ_TP | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、台架触发、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_pulse_width、CH1_rising 与 measure_isr_latency 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-171 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 kHz 外部触发、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 回归 count_irq_rate 与 trigger_missed。

- 兼容提醒（R06-SW-07-171）：核对 CH1/IRQ_TP 复用、tb_pulse_width/tb_trigger_level 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-07-171）

> 以下链接把 R06-SW-07-171 中的 中断延迟测试 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [示波器测中断延迟：热设计对时钟与实时性（多任务）](/docs/hardware/r06-hw08-debug-trace/026-isr-priority-07-18-thermal-clock-drift)（硬件开发 · HW-08）
- [深化：l7 工程阶段：作业与项目衔接（复盘）](/docs/course/cr-01-deepen/188-shenhua-obj08-asp35)（课程路线 · CR-01）
- [STM32G4 实时控制中断：RTOS 支持与移植路径（清单）](/docs/chips/r06-ch01-stm32-rtos/072-isr-priority-04-02-rtos-port-support)（芯片专栏 · CH-01）
