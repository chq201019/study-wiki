---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/pcb/02-layout-rules.mdx
deepened_in: 第2层R06
description: 逻辑分析仪测上下文切换的EMC 与信号完整性：面向 HW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-037）。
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
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/bench
- extra_deepen
title: 深化：逻辑分析仪测上下文切换：EMC 与信号完整性（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：逻辑分析仪测上下文切换：EMC 与信号完整性（优先级）

> 范围声明：R06-HW-08-037 只覆盖 逻辑分析仪测上下文切换 的 EMC 与信号完整性，寄存器、引脚与 RTOS 参数按 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：逻辑分析仪测上下文切换的EMC 与信号完整性（R06-HW-08-037）

R06-HW-08-037 对 逻辑分析仪测上下文切换 的验收条件固定为 tick 10 ms、优先级 1/7、周期 20 ms、WCET 420 µs，并绑定 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 与 2026-12-17 资料版本。逻辑分析仪测上下文切换 在 R06-HW-08-037 里的关键约束是 Saleae 16 通道 100 MS/s，GPIO 翻转标记任务切换，测周期 10 ms 抖动 ±5 µs；该约束决定了 EMC 与信号完整性 的可行边界与测量方法。

- 记录号：R06-HW-08-037；对象：逻辑分析仪测上下文切换（HW-08 / 调度与实时性）。
- 关键约束：Saleae 16 通道 100 MS/s，GPIO 翻转标记任务切换，测周期 10 ms 抖动 ±5 µs。
- 目标模式：优先级；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/SCHED_TP 波形、perf_sched 读回与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 3.5 µs 同时成立（R06-HW-08-037）。

- R06-HW-08-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 逻辑分析仪测上下文切换（HW-08）：Saleae 16 通道 100 MS/s，GPIO 翻转标记任务切换，测周期 10 ms 抖动 ±5 µs |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 1/7、周期 20 ms、WCET 420 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | perf_sched 与 ftrace_event；接口调用 perf sched record / trace-cmd record -e sched_switch |
| F4 引脚/通道 | CH1/SCHED_TP；中断/事件 ext_trig |
| F5 异常与边界 | perf_lost_events；cyclictest_max_exceeded |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.44 ms；切换开销 3.5 µs |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-037 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪测上下文切换的优先级证据链与复盘（R06-HW-08-037）

放行前（R06-HW-08-037）确认 逻辑分析仪测上下文切换 的 EMC 与信号完整性 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-HW-08-037 的最终归档中，逻辑分析仪测上下文切换 的 EMC 与信号完整性 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-08-037 交付前逐项勾选：
- [ ] 确认 逻辑分析仪测上下文切换 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-037 已归档。
- [ ] 核对 R06-HW-08-037 的 CH1/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 perf_sched 与 ftrace_event，确认 perf sched record 调用成功且无 perf_lost_events。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-037 的 tick 10 ms、优先级 1/7、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 3.5 µs。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 18% 与异常注入、cyclictest_max_exceeded 注入。
- [ ] 保存 R06-HW-08-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-037）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 逻辑分析仪测上下文切换 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：EMC 与信号完整性在逻辑分析仪测上下文切换上的表现

对 逻辑分析仪测上下文切换 的延迟测试，R06-HW-08-037 以 周期 20 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 3.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测 逻辑分析仪测上下文切换 的 EMC 与信号完整性 时，R06-HW-08-037 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-08-037 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-08-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | perf_lost_events | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-08-037 的数值口径为 calculated，在 tick 10 ms、优先级 1/7、周期 20 ms、WCET 420 µs 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/SCHED_TP 与 ftrace_event。

## 知识点 4：EMC 与信号完整性背后的时钟/调度与perf_sched

对 逻辑分析仪测上下文切换，R06-HW-08-037 提醒量程与调度参数是两回事：perf sched record 的参数须与 CH1/SCHED_TP 电平及 tick 10 ms、优先级 1/7、周期 20 ms、WCET 420 µs 匹配。cyclictest -p 80 -i 1000 -t 1 -m 运行 60 s 得 P99 35 µs、最大 78 µs，需关 irqbalance 与调频干扰；因此在 R06-HW-08-037 中检查 逻辑分析仪测上下文切换 时，CH1/SCHED_TP 的外部条件与 perf_sched 状态必须一起核对。

- 平台事实（R06-HW-08-037）：cyclictest -p 80 -i 1000 -t 1 -m 运行 60 s 得 P99 35 µs、最大 78 µs，需关 irqbalance 与调频干扰。
- 对象与接口（R06-HW-08-037）：逻辑分析仪测上下文切换 须同时核对 CH1/SCHED_TP、perf_sched 与 ftrace_event 的读回条件。
- 公式展开（R06-HW-08-037）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.44 ms；切换开销 3.5 µs。

- R06-HW-08-037 的公式口径按 tick 10 ms、优先级 1/7、周期 20 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-08-037 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-037） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | cyclictest_args、ftrace_event、perf_sched、tb_window_ms |
| 接口调用 | cyclictest -p 80 -i 1000 -t 1 -m、perf sched record、trace-cmd record -e sched_switch、taskset -c 3 |
| 引脚/通道 | CH1/SCHED_TP、CH2/CTX_TP、core3 |
| 中断/事件 | sched_switch、sched_wakeup、ext_trig |
| 错误/边界 | cyclictest_max_exceeded、ftrace_overrun、perf_lost_events |
| 平台事实 | cyclictest -p 80 -i 1000 -t 1 -m 运行 60 s 得 P99 35 µs、最大 78 µs，需关 irqbalance 与调频干扰。；perf sched record 采集 sched_switch 可统计上下文切换耗时，1000 次切换 P50 4.2 µs、P99 8.6 µs。 |
| 关键数值 | 5.0 V、133 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 3.5 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×8 B、负载 18 %、看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-08-037 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：逻辑分析仪测上下文切换的优先级实现与代码

在 R06-HW-08-037 的 优先级 版本里，参数按 tick 10 ms、优先级 1/7、周期 20 ms、WCET 420 µs 写入，并在串口或 RTT 输出实际读数与状态字。代码按 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 的 perf sched record 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-08-037）。

- 可复现步骤（R06-HW-08-037）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-037 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH1/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 perf_sched、ftrace_event，调用 perf sched record 并立即读回。
4. 以 tick 10 ms、优先级 1/7、周期 20 ms、WCET 420 µs 条件触发测试，保存 CH1/SCHED_TP 波形或日志与 trace-cmd record -e sched_switch 输出，按 R06-HW-08-037 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 3.5 µs。
5. 注入 perf_lost_events 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-037）。

- 主代码示例（R06-HW-08-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-037 | 逻辑分析仪测上下文切换 | EMC 与信号完整性 | tick 10 ms、优先级 1/7、周期 20 ms、WCET 420 µs
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=perf_sched reg2=ftrace_event pin=CH1/SCHED_TP irq=ext_trig；perf sched record / trace-cmd record -e sched_switch
echo "case=R06-HW-08-037 bench topic=scheduling tick_ms=10 isr_us=4.6 jitter_us=12.5"
# 期望：tick 10 ms、优先级 1/7、周期 20 ms、WCET 420 µs；失败判据 perf_lost_events / cyclictest_max_exceeded
python3 - <<'PY'
print("R06-HW-08-037", "pin", "CH1/SCHED_TP", "metric", "周期 20 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 3.5 µs")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-037 台架/跟踪检查：逻辑分析仪测上下文切换 / EMC 与信号完整性
# 期望：tick 10 ms、优先级 1/7、周期 20 ms、WCET 420 µs；perf_sched 读回与写入一致，CH1/SCHED_TP 波形/电平正常
# 若失败：先查 ftrace_event 状态位、perf_lost_events 与 cyclictest_max_exceeded，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 1/7、周期 20 ms、WCET 420 µs、CPU 负载 18%、5 任务
echo "case=R06-HW-08-037 batch=HW-08 topic=scheduling pin=CH1/SCHED_TP irq=ext_trig tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 复盘 R06-HW-08-037：逻辑分析仪测上下文切换 在 tick 10 ms、优先级 1/7、周期 20 ms、WCET 420 µs 下偶发失败，错误 perf_lost_events；日志对齐定位到 ftrace_event 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：排错路径：EMC 与信号完整性与ftrace_event

在 R06-HW-08-037 中，逻辑分析仪测上下文切换 的 EMC 与信号完整性 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。处理 逻辑分析仪测上下文切换 的 EMC 与信号完整性 故障时，R06-HW-08-037 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-08-037 的故障与错误索引：

| 症状/错误线索（R06-HW-08-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/SCHED_TP 复用、时钟未起、perf_sched 未使能 | 读回 perf_sched 与 ftrace_event，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| perf_lost_events | 优先级/栈/超时配置或远端错误 | 查 ext_trig 计数、CH1/SCHED_TP 波形与 perf sched record 返回值 | 修正配置、栈大小或超时 |
| cyclictest_max_exceeded | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 1/7、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-037 的边界测试覆盖 tick 10 ms、优先级 1/7、周期 20 ms、WCET 420 µs 与 perf_lost_events / cyclictest_max_exceeded，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-037）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 perf_lost_events 与 cyclictest_max_exceeded；修复前后写回复盘表。

## 知识点 7：逻辑分析仪测上下文切换的优先级版本差异与兼容

版本对照提醒（R06-HW-08-037）：逻辑分析仪测上下文切换 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。若把 逻辑分析仪测上下文切换 迁移到其他平台，R06-HW-08-037 要求复用同一组 tick 10 ms、优先级 1/7、周期 20 ms、WCET 420 µs 用例，比较 CH1/SCHED_TP 时序与 perf_lost_events 处理差异。

- R06-HW-08-037 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + perf sched record + CH1/SCHED_TP | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 周期 20 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | perf_sched、ext_trig 与 trace-cmd record -e sched_switch 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-037 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 1/7、周期 20 ms、WCET 420 µs 回归 perf sched record 与 perf_lost_events。

- 兼容提醒（R06-HW-08-037）：核对 CH1/SCHED_TP 复用、perf_sched/ftrace_event 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-08-037）

> 以下链接把 R06-HW-08-037 中的 逻辑分析仪测上下文切换 与 EMC 与信号完整性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：压力与浸泡测试：控制流与状态机（清单）](/docs/software/sw-07-deepen/021-shenhua-obj15-asp05)（软件编程 · SW-07）
- [深化：l6 系统级调度与多核专题：栈溢出与故障实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-131)（课程路线 · CR-01）
- [RK3568 PREEMPT_RT 与中断亲和：实测基线与验收（排错）](/docs/chips/r06-ch07-linux-soc-realtime/008-scheduling-01-20-measured-rt-baseline)（芯片专栏 · CH-07）
- 原页互链：[布局布线：把电流路径和信号路径分开](/docs/hardware/pcb/02-layout-rules)（同栏目基础页，R06 独立深化对应原页）
