---
category: hardware
description: 优先级反转现场定位的中断控制器与中断优先级：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-028）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-10
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/mutex
- mutex
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/bench
- new
title: 优先级反转现场定位：中断控制器与中断优先级（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 优先级反转现场定位：中断控制器与中断优先级（对照）

> 工程提醒：R06-HW-10-028 要求同时留存固件/SDK 版本、tick 4 ms、优先级 20/31、周期 50 ms、WCET 250 µs 设置与 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 的测量证据。

## 知识点 1：R06-HW-10-028：优先级反转现场定位与中断控制器与中断优先级的边界

把 优先级反转现场定位 用于 对照 场景前，R06-HW-10-028 先界定边界：tick 4 ms、优先级 20/31、周期 50 ms、WCET 250 µs，且 低优先级持互斥量被中优先级抢占，高优先级等待 120 ms，逻辑分析仪测任务切换。R06-HW-10-028 把 优先级反转现场定位 的 中断控制器与中断优先级 拆成时钟、CH2/CTX_TP 电平、ftrace_event 状态与 sched_wakeup 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-10-028；对象：优先级反转现场定位（HW-10 / 调度与实时性）。
- 关键约束：低优先级持互斥量被中优先级抢占，高优先级等待 120 ms，逻辑分析仪测任务切换。
- 目标模式：对照；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH2/CTX_TP 波形、ftrace_event 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 5.6 µs 同时成立（R06-HW-10-028）。

- R06-HW-10-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级反转现场定位（HW-10）：低优先级持互斥量被中优先级抢占，高优先级等待 120 ms，逻辑分析仪测任务切换 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 20/31、周期 50 ms、WCET 250 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | ftrace_event 与 tb_window_ms；接口调用 cyclictest -p 80 -i 1000 -t 1 -m / perf sched record |
| F4 引脚/通道 | CH2/CTX_TP；中断/事件 sched_wakeup |
| F5 异常与边界 | perf_lost_events；cyclictest_max_exceeded |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 5.6 µs |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-10-028 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：优先级反转现场定位的中断控制器与中断优先级

在 R06-HW-10-028 的 sign-off 清单里，任何未解释的 cyclictest_max_exceeded 日志、未关闭的警告或临时跳线都不得进入下一阶段。维护窗口内复核 优先级反转现场定位 的 中断控制器与中断优先级，R06-HW-10-028 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-10-028 交付前逐项勾选：
- [ ] 确认 优先级反转现场定位 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-10-028 已归档。
- [ ] 核对 R06-HW-10-028 的 CH2/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ftrace_event 与 tb_window_ms，确认 cyclictest -p 80 -i 1000 -t 1 -m 调用成功且无 perf_lost_events。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-028 的 tick 4 ms、优先级 20/31、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 5.6 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 36% 与异常注入、cyclictest_max_exceeded 注入。
- [ ] 保存 R06-HW-10-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-028）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 优先级反转现场定位 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：优先级反转现场定位的perf_lost_events

若 优先级反转现场定位 的 中断控制器与中断优先级 只在高负载失败，R06-HW-10-028 对比空载与满载下的 ftrace_event 读回、周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 5.6 µs 与日志差异。如果 优先级反转现场定位 在低功耗唤醒后失效，R06-HW-10-028 检查 ftrace_event 是否掉电复位、时钟是否稳定与 CH2/CTX_TP 电平。

- R06-HW-10-028 的故障与错误索引：

| 症状/错误线索（R06-HW-10-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH2/CTX_TP 复用、时钟未起、ftrace_event 未使能 | 读回 ftrace_event 与 tb_window_ms，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| perf_lost_events | 优先级/栈/超时配置或远端错误 | 查 sched_wakeup 计数、CH2/CTX_TP 波形与 cyclictest -p 80 -i 1000 -t 1 -m 返回值 | 修正配置、栈大小或超时 |
| cyclictest_max_exceeded | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 20/31、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-028 的边界测试覆盖 tick 4 ms、优先级 20/31、周期 50 ms、WCET 250 µs 与 perf_lost_events / cyclictest_max_exceeded，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-028）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 perf_lost_events 与 cyclictest_max_exceeded；修复前后写回复盘表。

## 知识点 4：优先级反转现场定位接线、配置与代码

为复现 R06-HW-10-028，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tb_window_ms 状态变化。对 优先级反转现场定位 的 中断控制器与中断优先级，R06-HW-10-028 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-10-028）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-10-028 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH2/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ftrace_event、tb_window_ms，调用 cyclictest -p 80 -i 1000 -t 1 -m 并立即读回。
4. 以 tick 4 ms、优先级 20/31、周期 50 ms、WCET 250 µs 条件触发测试，保存 CH2/CTX_TP 波形或日志与 perf sched record 输出，按 R06-HW-10-028 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 5.6 µs。
5. 注入 perf_lost_events 对应异常，确认 sched_wakeup 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-028）。

- 主代码示例（R06-HW-10-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-10-028 | 优先级反转现场定位 | 中断控制器与中断优先级 | tick 4 ms、优先级 20/31、周期 50 ms、WCET 250 µs
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=ftrace_event reg2=tb_window_ms pin=CH2/CTX_TP irq=sched_wakeup；cyclictest -p 80 -i 1000 -t 1 -m / perf sched record
echo "case=R06-HW-10-028 bench topic=scheduling tick_ms=4 isr_us=5.2 jitter_us=5.0"
# 期望：tick 4 ms、优先级 20/31、周期 50 ms、WCET 250 µs；失败判据 perf_lost_events / cyclictest_max_exceeded
python3 - <<'PY'
print("R06-HW-10-028", "pin", "CH2/CTX_TP", "metric", "周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 5.6 µs")
PY
```

- 配套台架/跟踪检查命令（R06-HW-10-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-028 台架/跟踪检查：优先级反转现场定位 / 中断控制器与中断优先级
# 期望：tick 4 ms、优先级 20/31、周期 50 ms、WCET 250 µs；ftrace_event 读回与写入一致，CH2/CTX_TP 波形/电平正常
# 若失败：先查 tb_window_ms 状态位、perf_lost_events 与 cyclictest_max_exceeded，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 20/31、周期 50 ms、WCET 250 µs、CPU 负载 36%、3 任务
echo "case=R06-HW-10-028 batch=HW-10 topic=scheduling pin=CH2/CTX_TP irq=sched_wakeup tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 复盘 R06-HW-10-028：优先级反转现场定位 在 tick 4 ms、优先级 20/31、周期 50 ms、WCET 250 µs 下偶发失败，错误 perf_lost_events；日志对齐定位到 tb_window_ms 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：对照与取舍：优先级反转现场定位的中断控制器与中断优先级

在 R06-HW-10-028 的兼容矩阵中，优先级反转现场定位 的寄存器位域、sched_wakeup 语义与 perf sched record 返回码是迁移最易错的三处。若将 优先级反转现场定位 用于量产，R06-HW-10-028 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-10-028 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + cyclictest -p 80 -i 1000 -t 1 -m + CH2/CTX_TP | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ftrace_event、sched_wakeup 与 perf sched record 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-028 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 20/31、周期 50 ms、WCET 250 µs 回归 cyclictest -p 80 -i 1000 -t 1 -m 与 perf_lost_events。

- 兼容提醒（R06-HW-10-028）：核对 CH2/CTX_TP 复用、ftrace_event/tb_window_ms 位域与 sched_wakeup 语义，升级后按同一组用例重跑。

## 知识点 6：优先级反转现场定位原理与中断控制器与中断优先级机制

从误差预算看，R06-HW-10-028 将 优先级反转现场定位 的 中断控制器与中断优先级 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-HW-10-028 用公式把 优先级反转现场定位 的 中断控制器与中断优先级 落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 5.6 µs。

- 平台事实（R06-HW-10-028）：perf sched record 采集 sched_switch 可统计上下文切换耗时，1000 次切换 P50 4.2 µs、P99 8.6 µs。
- 对象与接口（R06-HW-10-028）：优先级反转现场定位 须同时核对 CH2/CTX_TP、ftrace_event 与 tb_window_ms 的读回条件。
- 公式展开（R06-HW-10-028）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 5.6 µs。

- R06-HW-10-028 的公式口径按 tick 4 ms、优先级 20/31、周期 50 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-10-028 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-028） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | cyclictest_args、ftrace_event、perf_sched、tb_window_ms |
| 接口调用 | cyclictest -p 80 -i 1000 -t 1 -m、perf sched record、trace-cmd record -e sched_switch、taskset -c 3 |
| 引脚/通道 | CH1/SCHED_TP、CH2/CTX_TP、core3 |
| 中断/事件 | sched_switch、sched_wakeup、ext_trig |
| 错误/边界 | cyclictest_max_exceeded、ftrace_overrun、perf_lost_events |
| 平台事实 | cyclictest -p 80 -i 1000 -t 1 -m 运行 60 s 得 P99 35 µs、最大 78 µs，需关 irqbalance 与调频干扰。；perf sched record 采集 sched_switch 可统计上下文切换耗时，1000 次切换 P50 4.2 µs、P99 8.6 µs。 |
| 关键数值 | 3.3 V、24 MHz、tick 250 Hz（4000 µs）、优先级 20/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×32 B、负载 36 %、看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-10-028 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-10-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 20/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：优先级反转现场定位的中断控制器与中断优先级实测与复核（R06-HW-10-028）

为了让第二个人复现 R06-HW-10-028，每次调整只改一个变量，并保存调整前后 CH2/CTX_TP 波形、ftrace_event 读回与日志。检查 优先级反转现场定位 的 中断控制器与中断优先级 时，R06-HW-10-028 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-10-028 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-10-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | perf_lost_events | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-10-028 的数值口径为 datasheet，在 tick 4 ms、优先级 20/31、周期 50 ms、WCET 250 µs 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH2/CTX_TP 与 tb_window_ms。

## 交叉链接（R06-HW-10-028）

> 以下链接把 R06-HW-10-028 中的 优先级反转现场定位 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [静态分配与堆分配：竞态检测与临界区（验收）](/docs/software/r06-sw05-memory-stack/133-rtos-kernel-01-15-race-critical-section)（软件编程 · SW-05）
- [并发同步面试题集：工具链与跟踪环境（验收）](/docs/course/r06-cr10-rtos-interview-map/002-concurrency-02-07-rtos-toolchain-trace)（课程路线 · CR-10）
- [STM32G4 实时控制中断：优先级分组与抢占位（负载）](/docs/chips/r06-ch01-stm32-rtos/036-isr-priority-04-03-priority-bits-config)（芯片专栏 · CH-01）
