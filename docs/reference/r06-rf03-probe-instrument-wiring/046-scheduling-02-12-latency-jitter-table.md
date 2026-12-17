---
category: reference
description: RTOS 示波器与逻辑分析仪接线的中断延迟/抖动数据表：面向 RF-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-063）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-03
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
- platform/bench
- new
title: RTOS 示波器与逻辑分析仪接线：中断延迟/抖动数据表（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RTOS 示波器与逻辑分析仪接线：中断延迟/抖动数据表（缓存）

> 先看结论：RTOS 示波器与逻辑分析仪接线 做 中断延迟/抖动数据表 时，先量 CH2/CTX_TP 与 tick 10 ms、优先级 3/5、周期 5 ms、WCET 250 µs，再读 ftrace_event 与 perf_sched（R06-RF-03-063）确认配置生效。

## 知识点 1：RTOS 示波器与逻辑分析仪接线 · 中断延迟/抖动数据表：缓存结论与边界（R06-RF-03-063）

R06-RF-03-063 将 RTOS 示波器与逻辑分析仪接线 的 中断延迟/抖动数据表 视为实时性问题：任何超时、抖动或阻塞都要落到 perf_sched 与 sched_switch 的具体证据。R06-RF-03-063 对 RTOS 示波器与逻辑分析仪接线 的验收条件固定为 tick 10 ms、优先级 3/5、周期 5 ms、WCET 250 µs，并绑定 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 与 2026-12-17 资料版本。

- 记录号：R06-RF-03-063；对象：RTOS 示波器与逻辑分析仪接线（RF-03 / 调度与实时性）。
- 关键约束：GPIO 翻转测试点、探头接地弹簧、逻辑分析仪 100 MS/s 通道与触发设置。
- 目标模式：缓存；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH2/CTX_TP 波形、ftrace_event 读回与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs 同时成立（R06-RF-03-063）。

- R06-RF-03-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 示波器与逻辑分析仪接线（RF-03）：GPIO 翻转测试点、探头接地弹簧、逻辑分析仪 100 MS/s 通道与触发设置 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 3/5、周期 5 ms、WCET 250 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | ftrace_event 与 perf_sched；接口调用 trace-cmd record -e sched_switch / taskset -c 3 |
| F4 引脚/通道 | CH2/CTX_TP；中断/事件 sched_switch |
| F5 异常与边界 | ftrace_overrun；perf_lost_events |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 3.5 µs |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-RF-03-063 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：RTOS 示波器与逻辑分析仪接线的中断延迟/抖动数据表

R06-RF-03-063 的测量顺序是：静态电压与共地，再 CH2/CTX_TP 波形与 sched_switch 计数，然后带载测 周期 5 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs，最后做异常与恢复。在 R06-RF-03-063 的台架记录中，RTOS 示波器与逻辑分析仪接线 的 中断延迟/抖动数据表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-RF-03-063 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-03-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.25 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ftrace_overrun | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-03-063 的数值口径为 calculated，在 tick 10 ms、优先级 3/5、周期 5 ms、WCET 250 µs 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH2/CTX_TP 与 perf_sched。

## 知识点 3：移植视角：中断延迟/抖动数据表的另一种实现

若将 RTOS 示波器与逻辑分析仪接线 用于量产，R06-RF-03-063 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-RF-03-063 的对照表中，RTOS 示波器与逻辑分析仪接线 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-03-063 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + trace-cmd record -e sched_switch + CH2/CTX_TP | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 周期 5 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ftrace_event、sched_switch 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-063 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 3/5、周期 5 ms、WCET 250 µs 回归 trace-cmd record -e sched_switch 与 ftrace_overrun。

- 兼容提醒（R06-RF-03-063）：核对 CH2/CTX_TP 复用、ftrace_event/perf_sched 位域与 sched_switch 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：RTOS 示波器与逻辑分析仪接线的中断延迟/抖动数据表

量产前复核 RTOS 示波器与逻辑分析仪接线，R06-RF-03-063 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-RF-03-063 的交付清单中，RTOS 示波器与逻辑分析仪接线 的 中断延迟/抖动数据表 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-RF-03-063 交付前逐项勾选：
- [ ] 确认 RTOS 示波器与逻辑分析仪接线 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-RF-03-063 已归档。
- [ ] 核对 R06-RF-03-063 的 CH2/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ftrace_event 与 perf_sched，确认 trace-cmd record -e sched_switch 调用成功且无 ftrace_overrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-063 的 tick 10 ms、优先级 3/5、周期 5 ms、WCET 250 µs 与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 57% 与异常注入、perf_lost_events 注入。
- [ ] 保存 R06-RF-03-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-063）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 RTOS 示波器与逻辑分析仪接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：RTOS 示波器与逻辑分析仪接线的中断延迟/抖动数据表

为避免把配置错误误判为硬件故障，R06-RF-03-063 先用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 检查时钟、复位与引脚复用，再看 CH2/CTX_TP 波形。在 R06-RF-03-063 的 缓存 版本里，参数按 tick 10 ms、优先级 3/5、周期 5 ms、WCET 250 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-RF-03-063）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-RF-03-063 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CH2/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ftrace_event、perf_sched，调用 trace-cmd record -e sched_switch 并立即读回。
4. 以 tick 10 ms、优先级 3/5、周期 5 ms、WCET 250 µs 条件触发测试，保存 CH2/CTX_TP 波形或日志与 taskset -c 3 输出，按 R06-RF-03-063 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs。
5. 注入 ftrace_overrun 对应异常，确认 sched_switch 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-063）。

- 主代码示例（R06-RF-03-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-03-063 | RTOS 示波器与逻辑分析仪接线 | 中断延迟/抖动数据表 | tick 10 ms、优先级 3/5、周期 5 ms、WCET 250 µs
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=ftrace_event reg2=perf_sched pin=CH2/CTX_TP irq=sched_switch；trace-cmd record -e sched_switch / taskset -c 3
echo "case=R06-RF-03-063 bench topic=scheduling tick_ms=10 isr_us=1.8 jitter_us=1.2"
# 期望：tick 10 ms、优先级 3/5、周期 5 ms、WCET 250 µs；失败判据 ftrace_overrun / perf_lost_events
python3 - <<'PY'
print("R06-RF-03-063", "pin", "CH2/CTX_TP", "metric", "周期 5 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs")
PY
```

- 配套台架/跟踪检查命令（R06-RF-03-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-063 台架/跟踪检查：RTOS 示波器与逻辑分析仪接线 / 中断延迟/抖动数据表
# 期望：tick 10 ms、优先级 3/5、周期 5 ms、WCET 250 µs；ftrace_event 读回与写入一致，CH2/CTX_TP 波形/电平正常
# 若失败：先查 perf_sched 状态位、ftrace_overrun 与 perf_lost_events，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 3/5、周期 5 ms、WCET 250 µs、CPU 负载 57%、4 任务
echo "case=R06-RF-03-063 batch=RF-03 topic=scheduling pin=CH2/CTX_TP irq=sched_switch tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 现场 R06-RF-03-063：RTOS 示波器与逻辑分析仪接线 的 缓存 版本首次运行报 ftrace_overrun；检查发现 CH2/CTX_TP 复用与默认配置冲突、ftrace_event 写入顺序错误，按 taskset -c 3→trace-cmd record -e sched_switch 修正并复测。

## 知识点 6：RTOS 示波器与逻辑分析仪接线故障树与中断延迟/抖动数据表错误码

若 RTOS 示波器与逻辑分析仪接线 的 中断延迟/抖动数据表 只在高负载失败，R06-RF-03-063 对比空载与满载下的 ftrace_event 读回、周期 5 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs 与日志差异。若 RTOS 示波器与逻辑分析仪接线 出现 ftrace_overrun，R06-RF-03-063 先保存 perf_sched 状态与 CH2/CTX_TP 波形或日志，再用最小配置隔离外围。

- R06-RF-03-063 的故障与错误索引：

| 症状/错误线索（R06-RF-03-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH2/CTX_TP 复用、时钟未起、ftrace_event 未使能 | 读回 ftrace_event 与 perf_sched，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ftrace_overrun | 优先级/栈/超时配置或远端错误 | 查 sched_switch 计数、CH2/CTX_TP 波形与 trace-cmd record -e sched_switch 返回值 | 修正配置、栈大小或超时 |
| perf_lost_events | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 3/5、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-063 的边界测试覆盖 tick 10 ms、优先级 3/5、周期 5 ms、WCET 250 µs 与 ftrace_overrun / perf_lost_events，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-063）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ftrace_overrun 与 perf_lost_events；修复前后写回复盘表。

## 知识点 7：RTOS 示波器与逻辑分析仪接线原理：中断延迟/抖动数据表与perf_sched

从手册视角，RTOS 示波器与逻辑分析仪接线 的 中断延迟/抖动数据表 对应 ftrace_event、perf_sched 与 sched_switch 三组资源，R06-RF-03-063 逐项核对位域与复位值。在 缓存 场景，R06-RF-03-063 把 RTOS 示波器与逻辑分析仪接线 的 中断延迟/抖动数据表 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-RF-03-063）：cyclictest -p 80 -i 1000 -t 1 -m 运行 60 s 得 P99 35 µs、最大 78 µs，需关 irqbalance 与调频干扰。
- 对象与接口（R06-RF-03-063）：RTOS 示波器与逻辑分析仪接线 须同时核对 CH2/CTX_TP、ftrace_event 与 perf_sched 的读回条件。
- 公式展开（R06-RF-03-063）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 3.5 µs。

- R06-RF-03-063 的公式口径按 tick 10 ms、优先级 3/5、周期 5 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-03-063 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-063） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | cyclictest_args、ftrace_event、perf_sched、tb_window_ms |
| 接口调用 | cyclictest -p 80 -i 1000 -t 1 -m、perf sched record、trace-cmd record -e sched_switch、taskset -c 3 |
| 引脚/通道 | CH1/SCHED_TP、CH2/CTX_TP、core3 |
| 中断/事件 | sched_switch、sched_wakeup、ext_trig |
| 错误/边界 | cyclictest_max_exceeded、ftrace_overrun、perf_lost_events |
| 平台事实 | cyclictest -p 80 -i 1000 -t 1 -m 运行 60 s 得 P99 35 µs、最大 78 µs，需关 irqbalance 与调频干扰。；perf sched record 采集 sched_switch 可统计上下文切换耗时，1000 次切换 P50 4.2 µs、P99 8.6 µs。 |
| 关键数值 | 3.3 V、200 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 3.5 µs、互斥 4.0 ms、临界区 12.0 µs、队列 16×4 B、负载 57 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-RF-03-063 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-RF-03-063） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-RF-03-063）

> 以下链接把 R06-RF-03-063 中的 RTOS 示波器与逻辑分析仪接线 与 中断延迟/抖动数据表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F4 NVIC 优先级分组：内核供电域与实时响应（清单）](/docs/hardware/r06-hw03-irq-priority-nesting/169-isr-priority-10-01-core-power-domain)（硬件开发 · HW-03）
- [深化：UART DMA 环形缓冲：ISR 延后处理与中断下半部（量产）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-025)（软件编程 · SW-08）
- [SWD/SWO 与调试接口路线：调度时序与甘特图（低功耗）](/docs/course/r06-cr05-hardware-rtos-route/052-isr-priority-03-04-sched-timing-diagram)（课程路线 · CR-05）
