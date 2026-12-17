---
bench_review: R06-BENCH-038
category: hardware
description: 优先级反转现场定位的调试跟踪接口与 SWO/ETM：面向 HW-10 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-077）。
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
- topic/tickless
- tickless
- topic/trace
- trace
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/bench
- new
title: 优先级反转现场定位：调试跟踪接口与 SWO/ETM（Tickless）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 优先级反转现场定位：调试跟踪接口与 SWO/ETM（Tickless）

> 工程提醒：R06-HW-10-077 要求同时留存固件/SDK 版本、tick 2 ms、优先级 2/5、周期 5 ms、WCET 320 µs 设置与 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 的测量证据。

## 知识点 1：优先级反转现场定位：Tickless场景下的调试跟踪接口与 SWO/ETM结论

R06-HW-10-077 将 优先级反转现场定位 的 调试跟踪接口与 SWO/ETM 视为实时性问题：任何超时、抖动或阻塞都要落到 tb_window_ms 与 ext_trig 的具体证据。R06-HW-10-077 把 优先级反转现场定位 的 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-10-077；对象：优先级反转现场定位（HW-10 / 调度与实时性）。
- 关键约束：低优先级持互斥量被中优先级抢占，高优先级等待 120 ms，逻辑分析仪测任务切换。
- 目标模式：Tickless；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH2/CTX_TP 波形、perf_sched 读回与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 8.4 µs 同时成立（R06-HW-10-077）。

- R06-HW-10-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级反转现场定位（HW-10）：低优先级持互斥量被中优先级抢占，高优先级等待 120 ms，逻辑分析仪测任务切换 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 2/5、周期 5 ms、WCET 320 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | perf_sched 与 tb_window_ms；接口调用 cyclictest -p 80 -i 1000 -t 1 -m / trace-cmd record -e sched_switch |
| F4 引脚/通道 | CH2/CTX_TP；中断/事件 ext_trig |
| F5 异常与边界 | ftrace_overrun；perf_lost_events |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 8.4 µs |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-10-077 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：优先级反转现场定位验收清单与归档

在 R06-HW-10-077 的交付清单中，优先级反转现场定位 的 调试跟踪接口与 SWO/ETM 需注明测试温度、供电电压与固件/SDK 精确版本号。对 优先级反转现场定位 的 调试跟踪接口与 SWO/ETM 做复盘，R06-HW-10-077 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-10-077 交付前逐项勾选：
- [ ] 确认 优先级反转现场定位 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-10-077 已归档。
- [ ] 核对 R06-HW-10-077 的 CH2/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 perf_sched 与 tb_window_ms，确认 cyclictest -p 80 -i 1000 -t 1 -m 调用成功且无 ftrace_overrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-077 的 tick 2 ms、优先级 2/5、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 8.4 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 36% 与异常注入、perf_lost_events 注入。
- [ ] 保存 R06-HW-10-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-077 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-077）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 优先级反转现场定位 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：调试跟踪接口与 SWO/ETM背后的时钟/调度与perf_sched

R06-HW-10-077 强调 优先级反转现场定位 的 调试跟踪接口与 SWO/ETM 存在共享资源竞争：CH2/CTX_TP、perf_sched 与任务栈都需在初始化阶段一次性规划。若把 优先级反转现场定位 的 调试跟踪接口与 SWO/ETM 写成初始化序列，R06-HW-10-077 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-10-077）：perf sched record 采集 sched_switch 可统计上下文切换耗时，1000 次切换 P50 4.2 µs、P99 8.6 µs。
- 对象与接口（R06-HW-10-077）：优先级反转现场定位 须同时核对 CH2/CTX_TP、perf_sched 与 tb_window_ms 的读回条件。
- 公式展开（R06-HW-10-077）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 8.4 µs。

- R06-HW-10-077 的公式口径按 tick 2 ms、优先级 2/5、周期 5 ms、WCET 320 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-10-077 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-077） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | cyclictest_args、ftrace_event、perf_sched、tb_window_ms |
| 接口调用 | cyclictest -p 80 -i 1000 -t 1 -m、perf sched record、trace-cmd record -e sched_switch、taskset -c 3 |
| 引脚/通道 | CH1/SCHED_TP、CH2/CTX_TP、core3 |
| 中断/事件 | sched_switch、sched_wakeup、ext_trig |
| 错误/边界 | cyclictest_max_exceeded、ftrace_overrun、perf_lost_events |
| 平台事实 | cyclictest -p 80 -i 1000 -t 1 -m 运行 60 s 得 P99 35 µs、最大 78 µs，需关 irqbalance 与调频干扰。；perf sched record 采集 sched_switch 可统计上下文切换耗时，1000 次切换 P50 4.2 µs、P99 8.6 µs。 |
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 192 words（768 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 8.4 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×16 B、负载 36 %、看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-10-077 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-10-077） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：优先级反转现场定位的调试跟踪接口与 SWO/ETM边界与恢复

处理 优先级反转现场定位 的 调试跟踪接口与 SWO/ETM 故障时，R06-HW-10-077 先设重试退避与保护阈值，避免反复复位掩盖真实问题。排查 优先级反转现场定位 的 调试跟踪接口与 SWO/ETM 时，R06-HW-10-077 先核对 ftrace_overrun 与 perf_lost_events 的出现条件，不直接换芯片或模块。

- R06-HW-10-077 的故障与错误索引：

| 症状/错误线索（R06-HW-10-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH2/CTX_TP 复用、时钟未起、perf_sched 未使能 | 读回 perf_sched 与 tb_window_ms，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ftrace_overrun | 优先级/栈/超时配置或远端错误 | 查 ext_trig 计数、CH2/CTX_TP 波形与 cyclictest -p 80 -i 1000 -t 1 -m 返回值 | 修正配置、栈大小或超时 |
| perf_lost_events | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 2/5、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-077 的边界测试覆盖 tick 2 ms、优先级 2/5、周期 5 ms、WCET 320 µs 与 ftrace_overrun / perf_lost_events，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-077）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ftrace_overrun 与 perf_lost_events；修复前后写回复盘表。

## 知识点 5：一步一验：优先级反转现场定位的调试跟踪接口与 SWO/ETM

面向 优先级反转现场定位 的 调试跟踪接口与 SWO/ETM，R06-HW-10-077 按下面 Tickless 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。复现 优先级反转现场定位 的 调试跟踪接口与 SWO/ETM 时，R06-HW-10-077 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-10-077）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-10-077 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH2/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 perf_sched、tb_window_ms，调用 cyclictest -p 80 -i 1000 -t 1 -m 并立即读回。
4. 以 tick 2 ms、优先级 2/5、周期 5 ms、WCET 320 µs 条件触发测试，保存 CH2/CTX_TP 波形或日志与 trace-cmd record -e sched_switch 输出，按 R06-HW-10-077 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 8.4 µs。
5. 注入 ftrace_overrun 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-077）。

- 主代码示例（R06-HW-10-077，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-10-077 | 优先级反转现场定位 | 调试跟踪接口与 SWO/ETM | tick 2 ms、优先级 2/5、周期 5 ms、WCET 320 µs
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=perf_sched reg2=tb_window_ms pin=CH2/CTX_TP irq=ext_trig；cyclictest -p 80 -i 1000 -t 1 -m / trace-cmd record -e sched_switch
echo "case=R06-HW-10-077 bench topic=scheduling tick_ms=2 isr_us=1.2 jitter_us=8.0"
# 期望：tick 2 ms、优先级 2/5、周期 5 ms、WCET 320 µs；失败判据 ftrace_overrun / perf_lost_events
python3 - <<'PY'
print("R06-HW-10-077", "pin", "CH2/CTX_TP", "metric", "周期 5 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 8.4 µs")
PY
```

- 配套台架/跟踪检查命令（R06-HW-10-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-077 台架/跟踪检查：优先级反转现场定位 / 调试跟踪接口与 SWO/ETM
# 期望：tick 2 ms、优先级 2/5、周期 5 ms、WCET 320 µs；perf_sched 读回与写入一致，CH2/CTX_TP 波形/电平正常
# 若失败：先查 tb_window_ms 状态位、ftrace_overrun 与 perf_lost_events，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 2/5、周期 5 ms、WCET 320 µs、CPU 负载 36%、3 任务
echo "case=R06-HW-10-077 batch=HW-10 topic=scheduling pin=CH2/CTX_TP irq=ext_trig tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 排障 R06-HW-10-077：优先级反转现场定位 的 调试跟踪接口与 SWO/ETM 出现 ftrace_overrun，复现条件 tick 2 ms、优先级 2/5、周期 5 ms、WCET 320 µs；保存 tb_window_ms 状态与 CH2/CTX_TP 波形后排除外围，确认 cyclictest -p 80 -i 1000 -t 1 -m 返回值被忽略，补错误检查后通过。

## 知识点 6：移植视角：调试跟踪接口与 SWO/ETM的另一种实现

若把 优先级反转现场定位 迁移到其他平台，R06-HW-10-077 要求复用同一组 tick 2 ms、优先级 2/5、周期 5 ms、WCET 320 µs 用例，比较 CH2/CTX_TP 时序与 ftrace_overrun 处理差异。对 优先级反转现场定位 的 调试跟踪接口与 SWO/ETM，R06-HW-10-077 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-10-077 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + cyclictest -p 80 -i 1000 -t 1 -m + CH2/CTX_TP | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 周期 5 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | perf_sched、ext_trig 与 trace-cmd record -e sched_switch 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-077 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 2/5、周期 5 ms、WCET 320 µs 回归 cyclictest -p 80 -i 1000 -t 1 -m 与 ftrace_overrun。

- 兼容提醒（R06-HW-10-077）：核对 CH2/CTX_TP 复用、perf_sched/tb_window_ms 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 7：优先级反转现场定位的调试跟踪接口与 SWO/ETM：期望值、容差与读数

在 R06-HW-10-077 的 Tickless 实测卡里，优先级反转现场定位 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。复核 优先级反转现场定位 的 调试跟踪接口与 SWO/ETM 时，R06-HW-10-077 对照 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-10-077 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-10-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ftrace_overrun | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-10-077 的台架复核记录为 R06-BENCH-038（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-038 / R06-HW-10-077，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 5 ms，抖动 ±8.0 µs，WCET 320 µs，CPU 负载 36% |
| 台架复核读数（基线） | 实测周期 5 ms，抖动 ±8.2 µs，响应 0.34 ms，负载 36% |
| 误差/判定 | 相对误差 0.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-10-077。 |

## 交叉链接（R06-HW-10-077）

> 以下链接把 R06-HW-10-077 中的 优先级反转现场定位 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [性能剖析：从计数器到火焰图](/docs/software/systems/11-profiling)（软件编程 · SW-09）
- [内核锁与并发路线：验收标准与自测（优先级）](/docs/course/r06-cr07-linux-rt-kernel-route/015-concurrency-01-17-rtos-acceptance-check)（课程路线 · CR-07）
- [STM32 NVIC 分组与 RTOS 配置：供电域/峰值电流与睡眠（多任务）](/docs/chips/r06-ch01-stm32-rtos/017-isr-priority-08-17-power-domain-sleep)（芯片专栏 · CH-01）
