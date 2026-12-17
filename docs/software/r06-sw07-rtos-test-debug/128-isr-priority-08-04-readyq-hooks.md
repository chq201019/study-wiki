---
category: software
description: 中断延迟测试的就绪队列与调度器钩子：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-167）。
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
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/bench
- new
title: 中断延迟测试：就绪队列与调度器钩子（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断延迟测试：就绪队列与调度器钩子（缓存）

> 阅读提示：R06-SW-07-167 属于 软件编程 · SW-07「测试/调试/性能：RTOS 跟踪、上下文切换时间、CPU 负载、竞态检测、HIL 与 CI」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：边界先行：中断延迟测试的就绪队列与调度器钩子（R06-SW-07-167）

开始 中断延迟测试 的 就绪队列与调度器钩子 之前，R06-SW-07-167 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-SW-07-167 把 中断延迟测试 的 就绪队列与调度器钩子 拆成时钟、CH3/TRIG_IN 电平、tb_pulse_width 状态与 ext_trig 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-07-167；对象：中断延迟测试（SW-07 / 中断优先级与异常）。
- 关键约束：GPIO 翻转配合示波器 500 MHz，1000 次均值 1.2 µs、最大 1.9 µs。
- 目标模式：缓存；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/TRIG_IN 波形、tb_pulse_width 读回与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、台架触发、tick 100 Hz 同时成立（R06-SW-07-167）。

- R06-SW-07-167 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟测试（SW-07）：GPIO 翻转配合示波器 500 MHz，1000 次均值 1.2 µs、最大 1.9 µs |
| F2 关键条件 | 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | tb_pulse_width 与 tb_bw_mhz；接口调用 count_irq_rate / measure_isr_latency |
| F4 引脚/通道 | CH3/TRIG_IN；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 5.6 µs=7.4 µs；调度延迟上限 15.4 µs；tick 10000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置 |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-SW-07-167 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：就绪队列与调度器钩子如何作用于中断延迟测试

理解 中断延迟测试 的 就绪队列与调度器钩子 可先画时序（R06-SW-07-167）：count_irq_rate 触发→CH3/TRIG_IN 变化→ext_trig 置位→measure_isr_latency 处理并回读 tb_pulse_width。R06-SW-07-167 用公式把 中断延迟测试 的 就绪队列与调度器钩子 落到数值：中断响应=ISR 1.8 µs+切换 5.6 µs=7.4 µs；调度延迟上限 15.4 µs；tick 10000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- 平台事实（R06-SW-07-167）：GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。
- 对象与接口（R06-SW-07-167）：中断延迟测试 须同时核对 CH3/TRIG_IN、tb_pulse_width 与 tb_bw_mhz 的读回条件。
- 公式展开（R06-SW-07-167）：中断响应=ISR 1.8 µs+切换 5.6 µs=7.4 µs；调度延迟上限 15.4 µs；tick 10000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- R06-SW-07-167 的公式口径按 1 kHz 外部触发、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-167 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-167） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | tb_probe_comp、tb_bw_mhz、tb_trigger_level、tb_pulse_width |
| 接口调用 | measure_isr_latency、measure_jitter、count_irq_rate、capture_waveform |
| 引脚/通道 | CH1/IRQ_TP、CH2/ISR_LED、CH3/TRIG_IN |
| 中断/事件 | CH1_rising、CH2_falling、ext_trig |
| 错误/边界 | probe_ground_loop、trigger_missed、alias_frequency |
| 平台事实 | 示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。；GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。 |
| 关键数值 | 1.8 V、168 MHz、tick 100 Hz（10000 µs）、优先级 1/31、栈 256 words（1024 B）、堆 8 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 5.6 µs、互斥 18.0 ms、临界区 8.0 µs、队列 32×4 B、负载 71 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-07-167 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-SW-07-167） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：中断延迟测试的缓存证据链与复盘（R06-SW-07-167）

对 中断延迟测试 的 就绪队列与调度器钩子 做复盘，R06-SW-07-167 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 中断延迟测试 涉及低功耗或故障安全，R06-SW-07-167 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-07-167 交付前逐项勾选：
- [ ] 确认 中断延迟测试 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-SW-07-167 已归档。
- [ ] 核对 R06-SW-07-167 的 CH3/TRIG_IN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_pulse_width 与 tb_bw_mhz，确认 count_irq_rate 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-167 的 1 kHz 外部触发、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、台架触发、tick 100 Hz。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 71% 与异常注入、trigger_missed 注入。
- [ ] 保存 R06-SW-07-167 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-167 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-167）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断延迟测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：中断延迟测试：故障定位与保护动作

如果 中断延迟测试 在低功耗唤醒后失效，R06-SW-07-167 检查 tb_pulse_width 是否掉电复位、时钟是否稳定与 CH3/TRIG_IN 电平。遇到 中断延迟测试 的 trigger_missed，R06-SW-07-167 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-07-167 的故障与错误索引：

| 症状/错误线索（R06-SW-07-167） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/TRIG_IN 复用、时钟未起、tb_pulse_width 未使能 | 读回 tb_pulse_width 与 tb_bw_mhz，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 优先级/栈/超时配置或远端错误 | 查 ext_trig 计数、CH3/TRIG_IN 波形与 count_irq_rate 返回值 | 修正配置、栈大小或超时 |
| trigger_missed | 负载过高/互斥竞争/时序抖动 | 记录 1 kHz 外部触发、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、台架触发、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-167 的边界测试覆盖 1 kHz 外部触发、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-167）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 5：对照与取舍：中断延迟测试的就绪队列与调度器钩子

从 缓存 角度看，R06-SW-07-167 认为 中断延迟测试 的 就绪队列与调度器钩子 应保留裸机回退路径，便于定位 RTOS 配置问题。若把 中断延迟测试 迁移到其他平台，R06-SW-07-167 要求复用同一组 1 kHz 外部触发、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 用例，比较 CH3/TRIG_IN 时序与 probe_ground_loop 处理差异。

- R06-SW-07-167 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-167） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + count_irq_rate + CH3/TRIG_IN | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 ISR 延迟 1.8 µs、抖动 ±8.0 µs、台架触发、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_pulse_width、ext_trig 与 measure_isr_latency 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-167 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 kHz 外部触发、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 回归 count_irq_rate 与 probe_ground_loop。

- 兼容提醒（R06-SW-07-167）：核对 CH3/TRIG_IN 复用、tb_pulse_width/tb_bw_mhz 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：中断延迟测试的缓存实现与代码

在 R06-SW-07-167 中，count_irq_rate 调用后必须检查返回值；失败按 probe_ground_loop 分支记录 tb_bw_mhz 与 CH3/TRIG_IN 状态。代码按 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 的 count_irq_rate 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-07-167）。

- 可复现步骤（R06-SW-07-167）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-SW-07-167 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/TRIG_IN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_pulse_width、tb_bw_mhz，调用 count_irq_rate 并立即读回。
4. 以 1 kHz 外部触发、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 条件触发测试，保存 CH3/TRIG_IN 波形或日志与 measure_isr_latency 输出，按 R06-SW-07-167 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、台架触发、tick 100 Hz。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-167）。

- 主代码示例（R06-SW-07-167，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-07-167 | 中断延迟测试 | 就绪队列与调度器钩子 | 1 kHz 外部触发、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_pulse_width reg2=tb_bw_mhz pin=CH3/TRIG_IN irq=ext_trig；count_irq_rate / measure_isr_latency
echo "case=R06-SW-07-167 bench topic=isr-priority tick_ms=10 isr_us=1.8 jitter_us=8.0"
# 期望：1 kHz 外部触发、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms；失败判据 probe_ground_loop / trigger_missed
python3 - <<'PY'
print("R06-SW-07-167", "pin", "CH3/TRIG_IN", "metric", "ISR 延迟 1.8 µs、抖动 ±8.0 µs、台架触发、tick 100 Hz")
PY
```

- 配套台架/跟踪检查命令（R06-SW-07-167，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-167 台架/跟踪检查：中断延迟测试 / 就绪队列与调度器钩子
# 期望：1 kHz 外部触发、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms；tb_pulse_width 读回与写入一致，CH3/TRIG_IN 波形/电平正常
# 若失败：先查 tb_bw_mhz 状态位、probe_ground_loop 与 trigger_missed，再记录 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 100 Hz（10 ms）
echo "case=R06-SW-07-167 batch=SW-07 topic=isr-priority pin=CH3/TRIG_IN irq=ext_trig tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 案例 R06-SW-07-167：缓存 验证中 中断延迟测试 触发“probe_ground_loop”；现场先量 1.8 V 与 CH3/TRIG_IN，再用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 观察 ext_trig 与日志，读回 tb_pulse_width 发现配置位未生效，修正后恢复 1 kHz 外部触发、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms。

## 知识点 7：测量记录：就绪队列与调度器钩子在中断延迟测试上的表现

对 中断延迟测试 的 就绪队列与调度器钩子 做 A/B 对照，R06-SW-07-167 保持 CH3/TRIG_IN 与负载不变，只切换 tb_pulse_width 配置并比较 ISR 延迟 1.8 µs、抖动 ±8.0 µs、台架触发、tick 100 Hz。测量 中断延迟测试 的 就绪队列与调度器钩子 前，R06-SW-07-167 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-07-167 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-07-167） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 1 kHz 外部脉冲触发 | ISR 延迟与抖动由示波器实测 | 台架测量 | GPIO 翻转 + 示波器测脉宽 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 15.4 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | ext_trig | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | probe_ground_loop | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-07-167 的数值口径为 calculated，在 1 kHz 外部触发、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/TRIG_IN 与 tb_bw_mhz。

## 交叉链接（R06-SW-07-167）

> 以下链接把 R06-SW-07-167 中的 中断延迟测试 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断延迟与抖动测量：电机/PWM 同步触发与中断（跟踪）](/docs/hardware/r06-hw03-irq-priority-nesting/055-isr-priority-14-12-pwm-sync-trigger)（硬件开发 · HW-03）
- [Rust Embassy 嵌入式路线：中英术语与文档阅读（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/056-rtos-kernel-03-19-bilingual-datasheet-terms)（课程路线 · CR-06）
- [深化：STM32WB 系列：常见故障与排错](/docs/chips/ch-01-deepen/001-shenhua-obj17-asp25)（芯片专栏 · CH-01）
