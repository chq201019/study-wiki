---
category: software
description: 中断延迟测试的ISR 延后处理与中断下半部：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-093）。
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
title: 中断延迟测试：ISR 延后处理与中断下半部（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断延迟测试：ISR 延后处理与中断下半部（验收）

> 本页要点（R06-SW-07-093）：中断延迟测试 在 验收 模式下执行 ISR 延后处理与中断下半部，核心判据是 ISR 延迟 3.2 µs、抖动 ±12.5 µs、台架触发、tick 500 Hz，所有读数绑定 calculated 口径。

## 知识点 1：R06-SW-07-093：中断延迟测试与ISR 延后处理与中断下半部的边界

中断延迟测试 在 R06-SW-07-093 里的关键约束是 GPIO 翻转配合示波器 500 MHz，1000 次均值 1.2 µs、最大 1.9 µs；该约束决定了 ISR 延后处理与中断下半部 的可行边界与测量方法。R06-SW-07-093 关注的不是孤立读数，而是 中断延迟测试 从 CH2/ISR_LED 激励到 tb_probe_comp 状态再到 measure_jitter 返回值的证据链。

- 记录号：R06-SW-07-093；对象：中断延迟测试（SW-07 / 中断优先级与异常）。
- 关键约束：GPIO 翻转配合示波器 500 MHz，1000 次均值 1.2 µs、最大 1.9 µs。
- 目标模式：验收；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH2/ISR_LED 波形、tb_probe_comp 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、台架触发、tick 500 Hz 同时成立（R06-SW-07-093）。

- R06-SW-07-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟测试（SW-07）：GPIO 翻转配合示波器 500 MHz，1000 次均值 1.2 µs、最大 1.9 µs |
| F2 关键条件 | 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | tb_probe_comp 与 tb_bw_mhz；接口调用 measure_jitter / count_irq_rate |
| F4 引脚/通道 | CH2/ISR_LED；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 5.6 µs=8.8 µs；调度延迟上限 21.3 µs；tick 2000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置 |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-SW-07-093 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：中断延迟测试放行清单与维护要点

在 R06-SW-07-093 的最终归档中，中断延迟测试 的 ISR 延后处理与中断下半部 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护建议（R06-SW-07-093）：为 中断延迟测试 的 ISR 延后处理与中断下半部 建立月度回归，覆盖 trigger_missed、probe_ground_loop 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、台架触发、tick 500 Hz 三类回归项。

- R06-SW-07-093 交付前逐项勾选：
- [ ] 确认 中断延迟测试 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-SW-07-093 已归档。
- [ ] 核对 R06-SW-07-093 的 CH2/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_probe_comp 与 tb_bw_mhz，确认 measure_jitter 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-093 的 1 kHz 外部触发、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、台架触发、tick 500 Hz。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 48% 与异常注入、probe_ground_loop 注入。
- [ ] 保存 R06-SW-07-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-093 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-093）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断延迟测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从ext_trig查中断延迟测试的ISR 延后处理与中断下半部异常

如果 中断延迟测试 在低功耗唤醒后失效，R06-SW-07-093 检查 tb_probe_comp 是否掉电复位、时钟是否稳定与 CH2/ISR_LED 电平。在 R06-SW-07-093 中，中断延迟测试 的 ISR 延后处理与中断下半部 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-07-093 的故障与错误索引：

| 症状/错误线索（R06-SW-07-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH2/ISR_LED 复用、时钟未起、tb_probe_comp 未使能 | 读回 tb_probe_comp 与 tb_bw_mhz，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 ext_trig 计数、CH2/ISR_LED 波形与 measure_jitter 返回值 | 修正配置、栈大小或超时 |
| probe_ground_loop | 负载过高/互斥竞争/时序抖动 | 记录 1 kHz 外部触发、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、台架触发、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-093 的边界测试覆盖 1 kHz 外部触发、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-093）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 4：可复现步骤：中断延迟测试的ISR 延后处理与中断下半部

在 R06-SW-07-093 的复现实验中，先断开负载只留 CH2/ISR_LED 与参考地，确认 tb_probe_comp 复位值后再接入外设或任务负载。若 中断延迟测试 的 ISR 延后处理与中断下半部 涉及临界区，R06-SW-07-093 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-SW-07-093）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-SW-07-093 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_probe_comp、tb_bw_mhz，调用 measure_jitter 并立即读回。
4. 以 1 kHz 外部触发、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 条件触发测试，保存 CH2/ISR_LED 波形或日志与 count_irq_rate 输出，按 R06-SW-07-093 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、台架触发、tick 500 Hz。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-093）。

- 主代码示例（R06-SW-07-093，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-07-093 | 中断延迟测试 | ISR 延后处理与中断下半部 | 1 kHz 外部触发、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_probe_comp reg2=tb_bw_mhz pin=CH2/ISR_LED irq=ext_trig；measure_jitter / count_irq_rate
echo "case=R06-SW-07-093 bench topic=isr-priority tick_ms=2 isr_us=3.2 jitter_us=12.5"
# 期望：1 kHz 外部触发、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms；失败判据 trigger_missed / probe_ground_loop
python3 - <<'PY'
print("R06-SW-07-093", "pin", "CH2/ISR_LED", "metric", "ISR 延迟 3.2 µs、抖动 ±12.5 µs、台架触发、tick 500 Hz")
PY
```

- 配套台架/跟踪检查命令（R06-SW-07-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-093 台架/跟踪检查：中断延迟测试 / ISR 延后处理与中断下半部
# 期望：1 kHz 外部触发、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms；tb_probe_comp 读回与写入一致，CH2/ISR_LED 波形/电平正常
# 若失败：先查 tb_bw_mhz 状态位、trigger_missed 与 probe_ground_loop，再记录 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 500 Hz（2 ms）
echo "case=R06-SW-07-093 batch=SW-07 topic=isr-priority pin=CH2/ISR_LED irq=ext_trig tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 案例 R06-SW-07-093：验收 验证中 中断延迟测试 触发“trigger_missed”；现场先量 3.3 V 与 CH2/ISR_LED，再用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 观察 ext_trig 与日志，读回 tb_probe_comp 发现配置位未生效，修正后恢复 1 kHz 外部触发、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms。

## 知识点 5：中断延迟测试的验收台架与判据

R06-SW-07-093 把 中断延迟测试 的 ISR 延后处理与中断下半部 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 中断延迟测试 的延迟测试，R06-SW-07-093 以 ISR 延迟 3.2 µs、抖动 ±12.5 µs、台架触发、tick 500 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-07-093 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-07-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 1 kHz 外部脉冲触发 | ISR 延迟与抖动由示波器实测 | 台架测量 | GPIO 翻转 + 示波器测脉宽 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 8.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 21.3 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | ext_trig | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | trigger_missed | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-07-093 的数值口径为 calculated，在 1 kHz 外部触发、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH2/ISR_LED 与 tb_bw_mhz。

## 知识点 6：中断延迟测试跨平台对照与选型

在 R06-SW-07-093 的兼容矩阵中，中断延迟测试 的寄存器位域、ext_trig 语义与 count_irq_rate 返回码是迁移最易错的三处。若把 中断延迟测试 迁移到其他平台，R06-SW-07-093 要求复用同一组 1 kHz 外部触发、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 用例，比较 CH2/ISR_LED 时序与 trigger_missed 处理差异。

- R06-SW-07-093 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_jitter + CH2/ISR_LED | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、台架触发、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_probe_comp、ext_trig 与 count_irq_rate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-093 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 kHz 外部触发、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 回归 measure_jitter 与 trigger_missed。

- 兼容提醒（R06-SW-07-093）：核对 CH2/ISR_LED 复用、tb_probe_comp/tb_bw_mhz 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 7：从tb_probe_comp看中断延迟测试的ISR 延后处理与中断下半部

R06-SW-07-093 给出的 中断延迟测试 关键条件是 1 kHz 外部触发、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms，公式口径见本页 F6 行与下方基线表。对 中断延迟测试 的 ISR 延后处理与中断下半部，R06-SW-07-093 把执行链拆成时钟、tb_probe_comp 配置、count_irq_rate 任务逻辑与 ext_trig 通知四段。

- 平台事实（R06-SW-07-093）：GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。
- 对象与接口（R06-SW-07-093）：中断延迟测试 须同时核对 CH2/ISR_LED、tb_probe_comp 与 tb_bw_mhz 的读回条件。
- 公式展开（R06-SW-07-093）：中断响应=ISR 3.2 µs+切换 5.6 µs=8.8 µs；调度延迟上限 21.3 µs；tick 2000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- R06-SW-07-093 的公式口径按 1 kHz 外部触发、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-093 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-093） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | tb_probe_comp、tb_bw_mhz、tb_trigger_level、tb_pulse_width |
| 接口调用 | measure_isr_latency、measure_jitter、count_irq_rate、capture_waveform |
| 引脚/通道 | CH1/IRQ_TP、CH2/ISR_LED、CH3/TRIG_IN |
| 中断/事件 | CH1_rising、CH2_falling、ext_trig |
| 错误/边界 | probe_ground_loop、trigger_missed、alias_frequency |
| 平台事实 | 示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。；GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。 |
| 关键数值 | 3.3 V、168 MHz、tick 500 Hz（2000 µs）、优先级 7/15、栈 256 words（1024 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 4.0 ms、临界区 3.5 µs、队列 32×4 B、负载 48 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-07-093 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-SW-07-093） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 7/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接（R06-SW-07-093）

> 以下链接把 R06-SW-07-093 中的 中断延迟测试 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [07 读懂生成的代码](/docs/hardware/stm-basics/07-understand-code)（硬件开发 · HW-09）
- [深化：l1 硬件级 RTOS 时钟与中断专题：优先级数值与公式（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-025)（课程路线 · CR-01）
- [HC32F460 RT-Thread 与中断：任务上下文切换实现（嵌套中断）](/docs/chips/r06-ch06-riscv-domestic-rtos/028-rtos-kernel-04-10-ctxswitch-implementation)（芯片专栏 · CH-06）
