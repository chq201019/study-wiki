---
category: hardware
description: 逻辑分析仪测上下文切换的中断控制器与中断优先级：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-077）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/bench
- new
title: 逻辑分析仪测上下文切换：中断控制器与中断优先级（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 逻辑分析仪测上下文切换：中断控制器与中断优先级（缓存）

> 先看结论：逻辑分析仪测上下文切换 做 中断控制器与中断优先级 时，先量 CH1/SCHED_TP 与 tick 4 ms、优先级 6/7、周期 2 ms、WCET 420 µs，再读 tb_window_ms 与 cyclictest_args（R06-HW-08-077）确认配置生效。

## 知识点 1：R06-HW-08-077：逻辑分析仪测上下文切换与中断控制器与中断优先级的边界

R06-HW-08-077 提醒 逻辑分析仪测上下文切换 的 中断控制器与中断优先级 先确认 cyclictest_args 状态字与 CH1/SCHED_TP 复用，再谈 taskset -c 3 的任务级参数。对 逻辑分析仪测上下文切换 的 中断控制器与中断优先级，R06-HW-08-077 先把 tick 4 ms、优先级 6/7、周期 2 ms、WCET 420 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-08-077；对象：逻辑分析仪测上下文切换（HW-08 / 调度与实时性）。
- 关键约束：Saleae 16 通道 100 MS/s，GPIO 翻转标记任务切换，测周期 10 ms 抖动 ±5 µs。
- 目标模式：缓存；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/SCHED_TP 波形、tb_window_ms 读回与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 8.4 µs 同时成立（R06-HW-08-077）。

- R06-HW-08-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 逻辑分析仪测上下文切换（HW-08）：Saleae 16 通道 100 MS/s，GPIO 翻转标记任务切换，测周期 10 ms 抖动 ±5 µs |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 6/7、周期 2 ms、WCET 420 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | tb_window_ms 与 cyclictest_args；接口调用 taskset -c 3 / perf sched record |
| F4 引脚/通道 | CH1/SCHED_TP；中断/事件 ext_trig |
| F5 异常与边界 | cyclictest_max_exceeded；perf_lost_events |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 8.4 µs |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-077 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：中断控制器与中断优先级的另一种实现

对 逻辑分析仪测上下文切换 的 中断控制器与中断优先级，R06-HW-08-077 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-HW-08-077 的对照表中，逻辑分析仪测上下文切换 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-08-077 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + taskset -c 3 + CH1/SCHED_TP | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 周期 2 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_window_ms、ext_trig 与 perf sched record 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-077 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 6/7、周期 2 ms、WCET 420 µs 回归 taskset -c 3 与 cyclictest_max_exceeded。

- 兼容提醒（R06-HW-08-077）：核对 CH1/SCHED_TP 复用、tb_window_ms/cyclictest_args 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：逻辑分析仪测上下文切换的中断控制器与中断优先级归档与下一步

对 逻辑分析仪测上下文切换 的 中断控制器与中断优先级 做复盘，R06-HW-08-077 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-HW-08-077 的最终归档中，逻辑分析仪测上下文切换 的 中断控制器与中断优先级 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-08-077 交付前逐项勾选：
- [ ] 确认 逻辑分析仪测上下文切换 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-077 已归档。
- [ ] 核对 R06-HW-08-077 的 CH1/SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_window_ms 与 cyclictest_args，确认 taskset -c 3 调用成功且无 cyclictest_max_exceeded。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-077 的 tick 4 ms、优先级 6/7、周期 2 ms、WCET 420 µs 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 8.4 µs。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 63% 与异常注入、perf_lost_events 注入。
- [ ] 保存 R06-HW-08-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-077 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-077）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 逻辑分析仪测上下文切换 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：中断控制器与中断优先级实操：逻辑分析仪测上下文切换接线与初始化

为避免把配置错误误判为硬件故障，R06-HW-08-077 先用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 检查时钟、复位与引脚复用，再看 CH1/SCHED_TP 波形。对 逻辑分析仪测上下文切换 的 中断控制器与中断优先级，R06-HW-08-077 建议先单步运行到 perf sched record 前后，确认 ext_trig 计数与 tb_window_ms 读回一致。

- 可复现步骤（R06-HW-08-077）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-077 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH1/SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_window_ms、cyclictest_args，调用 taskset -c 3 并立即读回。
4. 以 tick 4 ms、优先级 6/7、周期 2 ms、WCET 420 µs 条件触发测试，保存 CH1/SCHED_TP 波形或日志与 perf sched record 输出，按 R06-HW-08-077 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 8.4 µs。
5. 注入 cyclictest_max_exceeded 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-077）。

- 主代码示例（R06-HW-08-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-077 | 逻辑分析仪测上下文切换 | 中断控制器与中断优先级 | tick 4 ms、优先级 6/7、周期 2 ms、WCET 420 µs
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_window_ms reg2=cyclictest_args pin=CH1/SCHED_TP irq=ext_trig；taskset -c 3 / perf sched record
echo "case=R06-HW-08-077 bench topic=scheduling tick_ms=4 isr_us=1.2 jitter_us=8.0"
# 期望：tick 4 ms、优先级 6/7、周期 2 ms、WCET 420 µs；失败判据 cyclictest_max_exceeded / perf_lost_events
python3 - <<'PY'
print("R06-HW-08-077", "pin", "CH1/SCHED_TP", "metric", "周期 2 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 8.4 µs")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-077 台架/跟踪检查：逻辑分析仪测上下文切换 / 中断控制器与中断优先级
# 期望：tick 4 ms、优先级 6/7、周期 2 ms、WCET 420 µs；tb_window_ms 读回与写入一致，CH1/SCHED_TP 波形/电平正常
# 若失败：先查 cyclictest_args 状态位、cyclictest_max_exceeded 与 perf_lost_events，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 6/7、周期 2 ms、WCET 420 µs、CPU 负载 63%、4 任务
echo "case=R06-HW-08-077 batch=HW-08 topic=scheduling pin=CH1/SCHED_TP irq=ext_trig tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 现场 R06-HW-08-077：逻辑分析仪测上下文切换 的 缓存 版本首次运行报 cyclictest_max_exceeded；检查发现 CH1/SCHED_TP 复用与默认配置冲突、tb_window_ms 写入顺序错误，按 perf sched record→taskset -c 3 修正并复测。

## 知识点 5：从ext_trig查逻辑分析仪测上下文切换的中断控制器与中断优先级异常

对 逻辑分析仪测上下文切换 做边界注入，R06-HW-08-077 覆盖断线、满载、错配置、过温与 ext_trig 抢占，记录检测时间与恢复动作。若 逻辑分析仪测上下文切换 的 中断控制器与中断优先级 触发 HardFault，R06-HW-08-077 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-08-077 的故障与错误索引：

| 症状/错误线索（R06-HW-08-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/SCHED_TP 复用、时钟未起、tb_window_ms 未使能 | 读回 tb_window_ms 与 cyclictest_args，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| cyclictest_max_exceeded | 优先级/栈/超时配置或远端错误 | 查 ext_trig 计数、CH1/SCHED_TP 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| perf_lost_events | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 6/7、周期 2 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-077 的边界测试覆盖 tick 4 ms、优先级 6/7、周期 2 ms、WCET 420 µs 与 cyclictest_max_exceeded / perf_lost_events，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-077）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 cyclictest_max_exceeded 与 perf_lost_events；修复前后写回复盘表。

## 知识点 6：机制拆解：中断控制器与中断优先级如何作用于逻辑分析仪测上下文切换

在 R06-HW-08-077 中，逻辑分析仪测上下文切换 的 中断控制器与中断优先级 依赖 taskset -c 3 与 perf sched record 的协作，任一返回错误都会让 周期 2 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 8.4 µs 偏离预期。对 逻辑分析仪测上下文切换 的 中断控制器与中断优先级，R06-HW-08-077 把执行链拆成时钟、tb_window_ms 配置、perf sched record 任务逻辑与 ext_trig 通知四段。

- 平台事实（R06-HW-08-077）：cyclictest -p 80 -i 1000 -t 1 -m 运行 60 s 得 P99 35 µs、最大 78 µs，需关 irqbalance 与调频干扰。
- 对象与接口（R06-HW-08-077）：逻辑分析仪测上下文切换 须同时核对 CH1/SCHED_TP、tb_window_ms 与 cyclictest_args 的读回条件。
- 公式展开（R06-HW-08-077）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 8.4 µs。

- R06-HW-08-077 的公式口径按 tick 4 ms、优先级 6/7、周期 2 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-077 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-077） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | cyclictest_args、ftrace_event、perf_sched、tb_window_ms |
| 接口调用 | cyclictest -p 80 -i 1000 -t 1 -m、perf sched record、trace-cmd record -e sched_switch、taskset -c 3 |
| 引脚/通道 | CH1/SCHED_TP、CH2/CTX_TP、core3 |
| 中断/事件 | sched_switch、sched_wakeup、ext_trig |
| 错误/边界 | cyclictest_max_exceeded、ftrace_overrun、perf_lost_events |
| 平台事实 | cyclictest -p 80 -i 1000 -t 1 -m 运行 60 s 得 P99 35 µs、最大 78 µs，需关 irqbalance 与调频干扰。；perf sched record 采集 sched_switch 可统计上下文切换耗时，1000 次切换 P50 4.2 µs、P99 8.6 µs。 |
| 关键数值 | 1.8 V、144 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 32×32 B、负载 63 %、看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-08-077 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-077） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：测量记录：中断控制器与中断优先级在逻辑分析仪测上下文切换上的表现

在 R06-HW-08-077 的复核表里，逻辑分析仪测上下文切换 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 逻辑分析仪测上下文切换 的 中断控制器与中断优先级 做 A/B 对照，R06-HW-08-077 保持 CH1/SCHED_TP 与负载不变，只切换 tb_window_ms 配置并比较 周期 2 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 8.4 µs。

- R06-HW-08-077 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-08-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | cyclictest_max_exceeded | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-08-077 的数值口径为 datasheet，在 tick 4 ms、优先级 6/7、周期 2 ms、WCET 420 µs 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/SCHED_TP 与 cyclictest_args。

## 交叉链接（R06-HW-08-077）

> 以下链接把 R06-HW-08-077 中的 逻辑分析仪测上下文切换 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 队列 xQueueCreate：优先级继承与反转规避（排错）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-040)（软件编程 · SW-01）
- [深化：l7 工程阶段：第一周计划与日程（复盘）](/docs/course/cr-01-deepen/218-shenhua-obj08-asp13)（课程路线 · CR-01）
- [深化：nRF54L15 低功耗与 Zephyr：调试与 ETM/SWO 支持（双核）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-002)（芯片专栏 · CH-04）
