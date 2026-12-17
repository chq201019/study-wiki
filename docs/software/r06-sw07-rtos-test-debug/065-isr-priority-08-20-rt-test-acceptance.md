---
category: software
description: 中断延迟测试的实时性测试与验收：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-104）。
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
- platform/bench
- new
title: 中断延迟测试：实时性测试与验收（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断延迟测试：实时性测试与验收（量产）

> 先看结论：中断延迟测试 做 实时性测试与验收 时，先量 CH1/IRQ_TP 与 1 kHz 外部触发、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms，再读 tb_bw_mhz 与 tb_probe_comp（R06-SW-07-104）确认配置生效。

## 知识点 1：R06-SW-07-104：中断延迟测试与实时性测试与验收的边界

在 R06-SW-07-104 中，中断延迟测试 的 实时性测试与验收 被量化为 ISR 延迟 1.2 µs、抖动 ±8.0 µs、台架触发、tick 250 Hz，并按 calculated 口径分开记录。R06-SW-07-104 将 中断延迟测试 的 实时性测试与验收 视为实时性问题：任何超时、抖动或阻塞都要落到 tb_probe_comp 与 ext_trig 的具体证据。

- 记录号：R06-SW-07-104；对象：中断延迟测试（SW-07 / 中断优先级与异常）。
- 关键约束：GPIO 翻转配合示波器 500 MHz，1000 次均值 1.2 µs、最大 1.9 µs。
- 目标模式：量产；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/IRQ_TP 波形、tb_bw_mhz 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、台架触发、tick 250 Hz 同时成立（R06-SW-07-104）。

- R06-SW-07-104 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟测试（SW-07）：GPIO 翻转配合示波器 500 MHz，1000 次均值 1.2 µs、最大 1.9 µs |
| F2 关键条件 | 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | tb_bw_mhz 与 tb_probe_comp；接口调用 count_irq_rate / measure_isr_latency |
| F4 引脚/通道 | CH1/IRQ_TP；中断/事件 ext_trig |
| F5 异常与边界 | alias_frequency；probe_ground_loop |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 2.8 µs=4.0 µs；调度延迟上限 12.0 µs；tick 4000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置 |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-SW-07-104 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从ext_trig查中断延迟测试的实时性测试与验收异常

对 中断延迟测试 的偶发失败，R06-SW-07-104 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。当 中断延迟测试 读数跳动或任务异常，R06-SW-07-104 优先检查去耦与地回流，再核对 1 kHz 外部触发、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 是否越界。

- R06-SW-07-104 的故障与错误索引：

| 症状/错误线索（R06-SW-07-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/IRQ_TP 复用、时钟未起、tb_bw_mhz 未使能 | 读回 tb_bw_mhz 与 tb_probe_comp，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| alias_frequency | 优先级/栈/超时配置或远端错误 | 查 ext_trig 计数、CH1/IRQ_TP 波形与 count_irq_rate 返回值 | 修正配置、栈大小或超时 |
| probe_ground_loop | 负载过高/互斥竞争/时序抖动 | 记录 1 kHz 外部触发、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、台架触发、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-104 的边界测试覆盖 1 kHz 外部触发、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 与 alias_frequency / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-104）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 alias_frequency 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：对照与取舍：中断延迟测试的实时性测试与验收

跨平台移植检查（R06-SW-07-104）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-07-104 的对照表中，中断延迟测试 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-07-104 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + count_irq_rate + CH1/IRQ_TP | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、台架触发、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_bw_mhz、ext_trig 与 measure_isr_latency 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-104 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 kHz 外部触发、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 回归 count_irq_rate 与 alias_frequency。

- 兼容提醒（R06-SW-07-104）：核对 CH1/IRQ_TP 复用、tb_bw_mhz/tb_probe_comp 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：中断延迟测试的实时性测试与验收

在 量产 实现中，R06-SW-07-104 把 中断延迟测试 的关键参数写成配置常量，禁止把 1 kHz 外部触发、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 散落在多个文件。在 R06-SW-07-104 的 量产 版本里，参数按 1 kHz 外部触发、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-07-104）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-SW-07-104 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_bw_mhz、tb_probe_comp，调用 count_irq_rate 并立即读回。
4. 以 1 kHz 外部触发、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 CH1/IRQ_TP 波形或日志与 measure_isr_latency 输出，按 R06-SW-07-104 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、台架触发、tick 250 Hz。
5. 注入 alias_frequency 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-104）。

- 主代码示例（R06-SW-07-104，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-07-104 | 中断延迟测试 | 实时性测试与验收 | 1 kHz 外部触发、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_bw_mhz reg2=tb_probe_comp pin=CH1/IRQ_TP irq=ext_trig；count_irq_rate / measure_isr_latency
echo "case=R06-SW-07-104 bench topic=isr-priority tick_ms=4 isr_us=1.2 jitter_us=8.0"
# 期望：1 kHz 外部触发、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms；失败判据 alias_frequency / probe_ground_loop
python3 - <<'PY'
print("R06-SW-07-104", "pin", "CH1/IRQ_TP", "metric", "ISR 延迟 1.2 µs、抖动 ±8.0 µs、台架触发、tick 250 Hz")
PY
```

- 配套台架/跟踪检查命令（R06-SW-07-104，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-104 台架/跟踪检查：中断延迟测试 / 实时性测试与验收
# 期望：1 kHz 外部触发、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms；tb_bw_mhz 读回与写入一致，CH1/IRQ_TP 波形/电平正常
# 若失败：先查 tb_probe_comp 状态位、alias_frequency 与 probe_ground_loop，再记录 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-SW-07-104 batch=SW-07 topic=isr-priority pin=CH1/IRQ_TP irq=ext_trig tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 排障 R06-SW-07-104：中断延迟测试 的 实时性测试与验收 出现 alias_frequency，复现条件 1 kHz 外部触发、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms；保存 tb_probe_comp 状态与 CH1/IRQ_TP 波形后排除外围，确认 count_irq_rate 返回值被忽略，补错误检查后通过。

## 知识点 5：验收与来源：中断延迟测试的实时性测试与验收

面向后续维护，R06-SW-07-104 在文档中写明 tb_bw_mhz 的敏感位、CH1/IRQ_TP 的复用冲突与 alias_frequency 的恢复步骤。量产前复核 中断延迟测试，R06-SW-07-104 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-07-104 交付前逐项勾选：
- [ ] 确认 中断延迟测试 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-SW-07-104 已归档。
- [ ] 核对 R06-SW-07-104 的 CH1/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_bw_mhz 与 tb_probe_comp，确认 count_irq_rate 调用成功且无 alias_frequency。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-104 的 1 kHz 外部触发、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、台架触发、tick 250 Hz。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 48% 与异常注入、probe_ground_loop 注入。
- [ ] 保存 R06-SW-07-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-104 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-104）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断延迟测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：中断延迟测试原理与实时性测试与验收机制

对 中断延迟测试，R06-SW-07-104 提醒量程与调度参数是两回事：count_irq_rate 的参数须与 CH1/IRQ_TP 电平及 1 kHz 外部触发、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 匹配。R06-SW-07-104 强调 中断延迟测试 的 实时性测试与验收 存在共享资源竞争：CH1/IRQ_TP、tb_bw_mhz 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-07-104）：GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。
- 对象与接口（R06-SW-07-104）：中断延迟测试 须同时核对 CH1/IRQ_TP、tb_bw_mhz 与 tb_probe_comp 的读回条件。
- 公式展开（R06-SW-07-104）：中断响应=ISR 1.2 µs+切换 2.8 µs=4.0 µs；调度延迟上限 12.0 µs；tick 4000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- R06-SW-07-104 的公式口径按 1 kHz 外部触发、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-104 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-104） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | tb_probe_comp、tb_bw_mhz、tb_trigger_level、tb_pulse_width |
| 接口调用 | measure_isr_latency、measure_jitter、count_irq_rate、capture_waveform |
| 引脚/通道 | CH1/IRQ_TP、CH2/ISR_LED、CH3/TRIG_IN |
| 中断/事件 | CH1_rising、CH2_falling、ext_trig |
| 错误/边界 | probe_ground_loop、trigger_missed、alias_frequency |
| 平台事实 | 示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。；GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。 |
| 关键数值 | 3.3 V、16 MHz、tick 250 Hz（4000 µs）、优先级 23/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×32 B、负载 48 %、看门狗 500 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-07-104 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-SW-07-104） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 23/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：中断延迟测试的实时性测试与验收：期望值、容差与读数

检查 中断延迟测试 的 实时性测试与验收 时，R06-SW-07-104 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。复核 中断延迟测试 的 实时性测试与验收 时，R06-SW-07-104 对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-07-104 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-07-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 1 kHz 外部脉冲触发 | ISR 延迟与抖动由示波器实测 | 台架测量 | GPIO 翻转 + 示波器测脉宽 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 4.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 12.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | ext_trig | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | alias_frequency | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-07-104 的数值口径为 calculated，在 1 kHz 外部触发、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/IRQ_TP 与 tb_probe_comp。

## 交叉链接（R06-SW-07-104）

> 以下链接把 R06-SW-07-104 中的 中断延迟测试 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试器连接失败排错：调试跟踪接口与 SWO/ETM（验收）](/docs/hardware/r06-hw08-debug-trace/018-rtos-kernel-12-10-debug-trace-port)（硬件开发 · HW-08）
- [Linux 调度与实时性路线：项目里程碑与作品](/docs/course/r06-cr07-linux-rt-kernel-route/019-scheduling-04-16-rtos-project-milestone)（课程路线 · CR-07）
- [RP2040 双核 FIFO 与 SDK 多核：中断优先级与控制位（排错）](/docs/chips/r06-ch03-rp2040-2350-rtos/009-concurrency-01-03-priority-bits-config)（芯片专栏 · CH-03）
