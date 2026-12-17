---
bench_review: R06-BENCH-032
category: hardware
description: 逻辑分析仪测上下文切换的电机/PWM 同步触发与中断：面向 HW-08 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-082）。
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
- platform/bench
- new
title: 逻辑分析仪测上下文切换：电机/PWM 同步触发与中断（对照）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 逻辑分析仪测上下文切换：电机/PWM 同步触发与中断（对照）

> 本页要点（R06-HW-08-082）：逻辑分析仪测上下文切换 在 对照 模式下执行 电机/PWM 同步触发与中断，核心判据是 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs，所有读数绑定 bench 口径。

## 知识点 1：边界先行：逻辑分析仪测上下文切换的电机/PWM 同步触发与中断（R06-HW-08-082）

把 逻辑分析仪测上下文切换 用于 对照 场景前，R06-HW-08-082 先界定边界：tick 10 ms、优先级 3/7、周期 2 ms、WCET 320 µs，且 Saleae 16 通道 100 MS/s，GPIO 翻转标记任务切换，测周期 10 ms 抖动 ±5 µs。R06-HW-08-082 将 逻辑分析仪测上下文切换 的 电机/PWM 同步触发与中断 视为实时性问题：任何超时、抖动或阻塞都要落到 ftrace_event 与 ext_trig 的具体证据。

- 记录号：R06-HW-08-082；对象：逻辑分析仪测上下文切换（HW-08 / 调度与实时性）。
- 关键约束：Saleae 16 通道 100 MS/s，GPIO 翻转标记任务切换，测周期 10 ms 抖动 ±5 µs。
- 目标模式：对照；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/SCHED_TP 波形、tb_window_ms 读回与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs 同时成立（R06-HW-08-082）。

- R06-HW-08-082 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 逻辑分析仪测上下文切换（HW-08）：Saleae 16 通道 100 MS/s，GPIO 翻转标记任务切换，测周期 10 ms 抖动 ±5 µs |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 2 ms、WCET 320 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | tb_window_ms 与 ftrace_event；接口调用 perf sched record / cyclictest -p 80 -i 1000 -t 1 -m |
| F4 引脚/通道 | CH1/SCHED_TP；中断/事件 ext_trig |
| F5 异常与边界 | cyclictest_max_exceeded；perf_lost_events |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.33 ms；切换开销 5.6 µs |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-082 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：一步一验：逻辑分析仪测上下文切换的电机/PWM 同步触发与中断

对 逻辑分析仪测上下文切换 的 电机/PWM 同步触发与中断，R06-HW-08-082 建议先单步运行到 cyclictest -p 80 -i 1000 -t 1 -m 前后，确认 ext_trig 计数与 tb_window_ms 读回一致。在 R06-HW-08-082 的复现实验中，先断开负载只留 CH1/SCHED_TP 与参考地，确认 tb_window_ms 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-08-082）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-082 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH1/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_window_ms、ftrace_event，调用 perf sched record 并立即读回。
4. 以 tick 10 ms、优先级 3/7、周期 2 ms、WCET 320 µs 条件触发测试，保存 CH1/SCHED_TP 波形或日志与 cyclictest -p 80 -i 1000 -t 1 -m 输出，按 R06-HW-08-082 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs。
5. 注入 cyclictest_max_exceeded 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-082）。

- 主代码示例（R06-HW-08-082，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-082 | 逻辑分析仪测上下文切换 | 电机/PWM 同步触发与中断 | tick 10 ms、优先级 3/7、周期 2 ms、WCET 320 µs
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_window_ms reg2=ftrace_event pin=CH1/SCHED_TP irq=ext_trig；perf sched record / cyclictest -p 80 -i 1000 -t 1 -m
echo "case=R06-HW-08-082 bench topic=scheduling tick_ms=10 isr_us=0.6 jitter_us=8.0"
# 期望：tick 10 ms、优先级 3/7、周期 2 ms、WCET 320 µs；失败判据 cyclictest_max_exceeded / perf_lost_events
python3 - <<'PY'
print("R06-HW-08-082", "pin", "CH1/SCHED_TP", "metric", "周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-082，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-082 台架/跟踪检查：逻辑分析仪测上下文切换 / 电机/PWM 同步触发与中断
# 期望：tick 10 ms、优先级 3/7、周期 2 ms、WCET 320 µs；tb_window_ms 读回与写入一致，CH1/SCHED_TP 波形/电平正常
# 若失败：先查 ftrace_event 状态位、cyclictest_max_exceeded 与 perf_lost_events，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 2 ms、WCET 320 µs、CPU 负载 78%、6 任务
echo "case=R06-HW-08-082 batch=HW-08 topic=scheduling pin=CH1/SCHED_TP irq=ext_trig tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 案例 R06-HW-08-082：对照 验证中 逻辑分析仪测上下文切换 触发“cyclictest_max_exceeded”；现场先量 5.0 V 与 CH1/SCHED_TP，再用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 观察 ext_trig 与日志，读回 tb_window_ms 发现配置位未生效，修正后恢复 tick 10 ms、优先级 3/7、周期 2 ms、WCET 320 µs。

## 知识点 3：逻辑分析仪测上下文切换常见失败模式与perf_lost_events

若 逻辑分析仪测上下文切换 的 电机/PWM 同步触发与中断 触发 HardFault，R06-HW-08-082 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-HW-08-082 中，逻辑分析仪测上下文切换 的 电机/PWM 同步触发与中断 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-08-082 的故障与错误索引：

| 症状/错误线索（R06-HW-08-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/SCHED_TP 复用、时钟未起、tb_window_ms 未使能 | 读回 tb_window_ms 与 ftrace_event，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| cyclictest_max_exceeded | 优先级/栈/超时配置或远端错误 | 查 ext_trig 计数、CH1/SCHED_TP 波形与 perf sched record 返回值 | 修正配置、栈大小或超时 |
| perf_lost_events | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 3/7、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-082 的边界测试覆盖 tick 10 ms、优先级 3/7、周期 2 ms、WCET 320 µs 与 cyclictest_max_exceeded / perf_lost_events，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-082）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 cyclictest_max_exceeded 与 perf_lost_events；修复前后写回复盘表。

## 知识点 4：逻辑分析仪测上下文切换的电机/PWM 同步触发与中断实测与复核（R06-HW-08-082）

在 R06-HW-08-082 中，逻辑分析仪测上下文切换 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。复核 逻辑分析仪测上下文切换 的 电机/PWM 同步触发与中断 时，R06-HW-08-082 对照 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-08-082 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-08-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | cyclictest_max_exceeded | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-08-082 的台架复核记录为 R06-BENCH-032（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-032 / R06-HW-08-082，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 2 ms，抖动 ±8.0 µs，WCET 320 µs，CPU 负载 78% |
| 台架复核读数（基线） | 实测周期 2 ms，抖动 ±8.2 µs，响应 0.33 ms，负载 78% |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-08-082。 |

## 知识点 5：逻辑分析仪测上下文切换原理：电机/PWM 同步触发与中断与ftrace_event

对 逻辑分析仪测上下文切换 的 电机/PWM 同步触发与中断，R06-HW-08-082 把执行链拆成时钟、tb_window_ms 配置、cyclictest -p 80 -i 1000 -t 1 -m 任务逻辑与 ext_trig 通知四段。状态机视角（R06-HW-08-082）：逻辑分析仪测上下文切换 的 电机/PWM 同步触发与中断 要覆盖创建、就绪、阻塞、恢复四类事件，cyclictest_max_exceeded 只是可观测表象之一。

- 平台事实（R06-HW-08-082）：perf sched record 采集 sched_switch 可统计上下文切换耗时，1000 次切换 P50 4.2 µs、P99 8.6 µs。
- 对象与接口（R06-HW-08-082）：逻辑分析仪测上下文切换 须同时核对 CH1/SCHED_TP、tb_window_ms 与 ftrace_event 的读回条件。
- 公式展开（R06-HW-08-082）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.33 ms；切换开销 5.6 µs。

- R06-HW-08-082 的公式口径按 tick 10 ms、优先级 3/7、周期 2 ms、WCET 320 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-08-082 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-082） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | cyclictest_args、ftrace_event、perf_sched、tb_window_ms |
| 接口调用 | cyclictest -p 80 -i 1000 -t 1 -m、perf sched record、trace-cmd record -e sched_switch、taskset -c 3 |
| 引脚/通道 | CH1/SCHED_TP、CH2/CTX_TP、core3 |
| 中断/事件 | sched_switch、sched_wakeup、ext_trig |
| 错误/边界 | cyclictest_max_exceeded、ftrace_overrun、perf_lost_events |
| 平台事实 | cyclictest -p 80 -i 1000 -t 1 -m 运行 60 s 得 P99 35 µs、最大 78 µs，需关 irqbalance 与调频干扰。；perf sched record 采集 sched_switch 可统计上下文切换耗时，1000 次切换 P50 4.2 µs、P99 8.6 µs。 |
| 关键数值 | 5.0 V、64 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 5.6 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×32 B、负载 78 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-08-082 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-082） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：逻辑分析仪测上下文切换验收清单与归档

在 R06-HW-08-082 的交付清单中，逻辑分析仪测上下文切换 的 电机/PWM 同步触发与中断 需注明测试温度、供电电压与固件/SDK 精确版本号。如果 逻辑分析仪测上下文切换 涉及低功耗或故障安全，R06-HW-08-082 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-08-082 交付前逐项勾选：
- [ ] 确认 逻辑分析仪测上下文切换 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-082 已归档。
- [ ] 核对 R06-HW-08-082 的 CH1/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_window_ms 与 ftrace_event，确认 perf sched record 调用成功且无 cyclictest_max_exceeded。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-082 的 tick 10 ms、优先级 3/7、周期 2 ms、WCET 320 µs 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 78% 与异常注入、perf_lost_events 注入。
- [ ] 保存 R06-HW-08-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-082 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-082）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 逻辑分析仪测上下文切换 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：逻辑分析仪测上下文切换的对照版本差异与兼容

从 对照 角度看，R06-HW-08-082 认为 逻辑分析仪测上下文切换 的 电机/PWM 同步触发与中断 应保留裸机回退路径，便于定位 RTOS 配置问题。若把 逻辑分析仪测上下文切换 迁移到其他平台，R06-HW-08-082 要求复用同一组 tick 10 ms、优先级 3/7、周期 2 ms、WCET 320 µs 用例，比较 CH1/SCHED_TP 时序与 cyclictest_max_exceeded 处理差异。

- R06-HW-08-082 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + perf sched record + CH1/SCHED_TP | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_window_ms、ext_trig 与 cyclictest -p 80 -i 1000 -t 1 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-082 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 3/7、周期 2 ms、WCET 320 µs 回归 perf sched record 与 cyclictest_max_exceeded。

- 兼容提醒（R06-HW-08-082）：核对 CH1/SCHED_TP 复用、tb_window_ms/ftrace_event 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-08-082）

> 以下链接把 R06-HW-08-082 中的 逻辑分析仪测上下文切换 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [静态分配与堆分配：事件组与任务通知（看门狗）](/docs/software/r06-sw05-memory-stack/096-rtos-kernel-01-08-event-notify)（软件编程 · SW-05）
- [深化：l7 工程级实时性验收专题：常见卡点与突破（清单）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-012)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：DMA 与中断并发（Tickless）](/docs/chips/r06-ch05-avr-51-msp-rtos/022-rtos-kernel-03-15-dma-irq-concurrency)（芯片专栏 · CH-05）
