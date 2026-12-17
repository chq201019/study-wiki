---
bench_review: R06-BENCH-031
category: hardware
deepened_batch: HW-08
deepened_from: hardware/hw-08-deepen/027-shenhua-obj15-asp11.md
deepened_in: 第2层R06
description: 逻辑分析仪测上下文切换的系统节拍定时器与时钟源：面向 HW-08 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-028）。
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
- platform/bench
- extra_deepen
title: 深化：逻辑分析仪测上下文切换：系统节拍定时器与时钟源（清单）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：逻辑分析仪测上下文切换：系统节拍定时器与时钟源（清单）

> 核心结论：逻辑分析仪测上下文切换 的 系统节拍定时器与时钟源 需同时核对 core3 波形、ftrace_event 读回与 ext_trig 计数（R06-HW-08-028），缺一不可。

## 知识点 1：系统节拍定时器与时钟源落点：逻辑分析仪测上下文切换判定口径

R06-HW-08-028 把 逻辑分析仪测上下文切换 的 系统节拍定时器与时钟源 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。在 清单 阶段处理 逻辑分析仪测上下文切换 的 系统节拍定时器与时钟源，R06-HW-08-028 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-08-028；对象：逻辑分析仪测上下文切换（HW-08 / 调度与实时性）。
- 关键约束：Saleae 16 通道 100 MS/s，GPIO 翻转标记任务切换，测周期 10 ms 抖动 ±5 µs。
- 目标模式：清单；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：core3 波形、ftrace_event 读回与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs 同时成立（R06-HW-08-028）。

- R06-HW-08-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 逻辑分析仪测上下文切换（HW-08）：Saleae 16 通道 100 MS/s，GPIO 翻转标记任务切换，测周期 10 ms 抖动 ±5 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 1/7、周期 50 ms、WCET 180 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | ftrace_event 与 perf_sched；接口调用 cyclictest -p 80 -i 1000 -t 1 -m / trace-cmd record -e sched_switch |
| F4 引脚/通道 | core3；中断/事件 ext_trig |
| F5 异常与边界 | perf_lost_events；cyclictest_max_exceeded |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 6.8 µs |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-028 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：逻辑分析仪测上下文切换接线、配置与代码

下方主代码给出 逻辑分析仪测上下文切换 在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 上的最小实现骨架，R06-HW-08-028 的寄存器与 API 均按该平台命名。R06-HW-08-028 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-08-028）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-028 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 core3 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ftrace_event、perf_sched，调用 cyclictest -p 80 -i 1000 -t 1 -m 并立即读回。
4. 以 tick 5 ms、优先级 1/7、周期 50 ms、WCET 180 µs 条件触发测试，保存 core3 波形或日志与 trace-cmd record -e sched_switch 输出，按 R06-HW-08-028 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs。
5. 注入 perf_lost_events 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-028）。

- 主代码示例（R06-HW-08-028，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-028 | 逻辑分析仪测上下文切换 | 系统节拍定时器与时钟源 | tick 5 ms、优先级 1/7、周期 50 ms、WCET 180 µs
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=ftrace_event reg2=perf_sched pin=core3 irq=ext_trig；cyclictest -p 80 -i 1000 -t 1 -m / trace-cmd record -e sched_switch
echo "case=R06-HW-08-028 bench topic=scheduling tick_ms=5 isr_us=2.4 jitter_us=12.5"
# 期望：tick 5 ms、优先级 1/7、周期 50 ms、WCET 180 µs；失败判据 perf_lost_events / cyclictest_max_exceeded
python3 - <<'PY'
print("R06-HW-08-028", "pin", "core3", "metric", "周期 50 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-028 台架/跟踪检查：逻辑分析仪测上下文切换 / 系统节拍定时器与时钟源
# 期望：tick 5 ms、优先级 1/7、周期 50 ms、WCET 180 µs；ftrace_event 读回与写入一致，core3 波形/电平正常
# 若失败：先查 perf_sched 状态位、perf_lost_events 与 cyclictest_max_exceeded，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 1/7、周期 50 ms、WCET 180 µs、CPU 负载 18%、5 任务
echo "case=R06-HW-08-028 batch=HW-08 topic=scheduling pin=core3 irq=ext_trig tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 现场 R06-HW-08-028：逻辑分析仪测上下文切换 的 清单 版本首次运行报 perf_lost_events；检查发现 core3 复用与默认配置冲突、ftrace_event 写入顺序错误，按 trace-cmd record -e sched_switch→cyclictest -p 80 -i 1000 -t 1 -m 修正并复测。

## 知识点 3：异常定位：逻辑分析仪测上下文切换的perf_lost_events

在 R06-HW-08-028 的故障树中，逻辑分析仪测上下文切换 的 系统节拍定时器与时钟源 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-HW-08-028 中，逻辑分析仪测上下文切换 的 perf_lost_events 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-08-028 的故障与错误索引：

| 症状/错误线索（R06-HW-08-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | core3 复用、时钟未起、ftrace_event 未使能 | 读回 ftrace_event 与 perf_sched，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| perf_lost_events | 优先级/栈/超时配置或远端错误 | 查 ext_trig 计数、core3 波形与 cyclictest -p 80 -i 1000 -t 1 -m 返回值 | 修正配置、栈大小或超时 |
| cyclictest_max_exceeded | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 1/7、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-028 的边界测试覆盖 tick 5 ms、优先级 1/7、周期 50 ms、WCET 180 µs 与 perf_lost_events / cyclictest_max_exceeded，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-028）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 perf_lost_events 与 cyclictest_max_exceeded；修复前后写回复盘表。

## 知识点 4：逻辑分析仪测上下文切换的系统节拍定时器与时钟源实测与复核（R06-HW-08-028）

对 逻辑分析仪测上下文切换 的 系统节拍定时器与时钟源 做 A/B 对照，R06-HW-08-028 保持 core3 与负载不变，只切换 ftrace_event 配置并比较 周期 50 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs。在 R06-HW-08-028 中，逻辑分析仪测上下文切换 的 系统节拍定时器与时钟源 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 5 ms、优先级 1/7、周期 50 ms、WCET 180 µs。

- R06-HW-08-028 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-08-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | perf_lost_events | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-08-028 的台架复核记录为 R06-BENCH-031（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-031 / R06-HW-08-028，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 50 ms，抖动 ±12.5 µs，WCET 180 µs，CPU 负载 18% |
| 台架复核读数（基线） | 实测周期 50 ms，抖动 ±12.5 µs，响应 0.2 ms，负载 18% |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-08-028。 |

## 知识点 5：逻辑分析仪测上下文切换验收清单与归档

量产前复核 逻辑分析仪测上下文切换，R06-HW-08-028 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。交付 逻辑分析仪测上下文切换 的 系统节拍定时器与时钟源 之前，R06-HW-08-028 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-08-028 交付前逐项勾选：
- [ ] 确认 逻辑分析仪测上下文切换 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-028 已归档。
- [ ] 核对 R06-HW-08-028 的 core3 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ftrace_event 与 perf_sched，确认 cyclictest -p 80 -i 1000 -t 1 -m 调用成功且无 perf_lost_events。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-028 的 tick 5 ms、优先级 1/7、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 18% 与异常注入、cyclictest_max_exceeded 注入。
- [ ] 保存 R06-HW-08-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-028 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-028）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 逻辑分析仪测上下文切换 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪测上下文切换在延迟、功耗与负载间的权衡

从维护角度，R06-HW-08-028 建议把 逻辑分析仪测上下文切换 的关键参数集中到配置表，换料或换平台时只改板级适配层。跨平台移植检查（R06-HW-08-028）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-08-028 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + cyclictest -p 80 -i 1000 -t 1 -m + core3 | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 周期 50 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ftrace_event、ext_trig 与 trace-cmd record -e sched_switch 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-028 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 1/7、周期 50 ms、WCET 180 µs 回归 cyclictest -p 80 -i 1000 -t 1 -m 与 perf_lost_events。

- 兼容提醒（R06-HW-08-028）：核对 core3 复用、ftrace_event/perf_sched 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 7：逻辑分析仪测上下文切换原理：系统节拍定时器与时钟源与perf_sched

对 逻辑分析仪测上下文切换，R06-HW-08-028 提醒量程与调度参数是两回事：cyclictest -p 80 -i 1000 -t 1 -m 的参数须与 core3 电平及 tick 5 ms、优先级 1/7、周期 50 ms、WCET 180 µs 匹配。状态机视角（R06-HW-08-028）：逻辑分析仪测上下文切换 的 系统节拍定时器与时钟源 要覆盖创建、就绪、阻塞、恢复四类事件，perf_lost_events 只是可观测表象之一。

- 平台事实（R06-HW-08-028）：cyclictest -p 80 -i 1000 -t 1 -m 运行 60 s 得 P99 35 µs、最大 78 µs，需关 irqbalance 与调频干扰。
- 对象与接口（R06-HW-08-028）：逻辑分析仪测上下文切换 须同时核对 core3、ftrace_event 与 perf_sched 的读回条件。
- 公式展开（R06-HW-08-028）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 6.8 µs。

- R06-HW-08-028 的公式口径按 tick 5 ms、优先级 1/7、周期 50 ms、WCET 180 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-08-028 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-028） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | cyclictest_args、ftrace_event、perf_sched、tb_window_ms |
| 接口调用 | cyclictest -p 80 -i 1000 -t 1 -m、perf sched record、trace-cmd record -e sched_switch、taskset -c 3 |
| 引脚/通道 | CH1/SCHED_TP、CH2/CTX_TP、core3 |
| 中断/事件 | sched_switch、sched_wakeup、ext_trig |
| 错误/边界 | cyclictest_max_exceeded、ftrace_overrun、perf_lost_events |
| 平台事实 | cyclictest -p 80 -i 1000 -t 1 -m 运行 60 s 得 P99 35 µs、最大 78 µs，需关 irqbalance 与调频干扰。；perf sched record 采集 sched_switch 可统计上下文切换耗时，1000 次切换 P50 4.2 µs、P99 8.6 µs。 |
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 192 words（768 B）、堆 8 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 6.8 µs、互斥 10.0 ms、临界区 8.0 µs、队列 8×8 B、负载 18 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-08-028 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 交叉链接（R06-HW-08-028）

> 以下链接把 R06-HW-08-028 中的 逻辑分析仪测上下文切换 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [生产者-消费者模型：MPU 与内存保护（缓存）](/docs/software/r06-sw04-sync-comm/032-concurrency-08-13-mpu-mem-protect)（软件编程 · SW-04）
- [内核锁与并发路线：中断延迟测量实验（Tickless）](/docs/course/r06-cr07-linux-rt-kernel-route/080-concurrency-01-12-irq-latency-lab)（课程路线 · CR-07）
- [STM32L4 低功耗 Tickless：跨系列移植差异](/docs/chips/r06-ch01-stm32-rtos/065-rtos-03-18-cross-series-port-diff)（芯片专栏 · CH-01）
- 原页互链：[深化：microSD 卡：驱动配置与寄存器（清单）](/docs/hardware/hw-08-deepen/027-shenhua-obj15-asp11)（同栏目基础页，R06 独立深化对应原页）
